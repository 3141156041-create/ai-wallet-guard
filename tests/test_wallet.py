import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from ai_wallet_guard.core import Ledger
from ai_wallet_guard.i18n import LANGS, STRINGS, normalize_lang, t
from ai_wallet_guard.cli import main


class WalletTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = os.path.join(self.tmp.name, "ledger.json")
        self.led = Ledger(self.db)

    def tearDown(self):
        self.tmp.cleanup()

    def test_cost_pricing(self):
        # 1M in + 1M out on gpt-4o-mini = $0.75 * 7.2 = ¥5.4
        self.assertAlmostEqual(self.led.cost_cny("gpt-4o-mini", 1_000_000, 1_000_000), 5.4)
        self.assertEqual(self.led.cost_cny("local", 10**7, 10**7), 0.0)
        self.assertIsNone(self.led.cost_cny("no-such-model", 1, 1))

    def test_add_and_totals(self):
        self.led.add("cursor", "claude-sonnet", 100000, 10000, day="2026-12-31")
        self.led.add("chat", "deepseek-chat", cost=3.5, day="2026-12-31")
        self.led.add("chat", "deepseek-chat", cost=1.0, day="2026-11-01")
        day = self.led.totals("2026-12-31")
        self.assertEqual(day["count"], 2)
        self.assertAlmostEqual(day["by_tool"]["chat"], 3.5)
        self.assertAlmostEqual(self.led.totals("2026-12")["total"], day["total"])
        # persistence
        self.assertEqual(len(Ledger(self.db).data["entries"]), 3)

    def test_unknown_model_rejected(self):
        self.assertIsNone(self.led.add("x", "mystery", 100, 100))

    def test_budget_alert_levels(self):
        self.led.set_budget(daily=10, monthly=100, tool="cursor", tool_monthly=5)
        self.led.add("cursor", "gpt-4o", cost=4.5)  # today, tool 90% warn
        levels = {scope: level for level, scope, *_ in self.led.check()}
        self.assertEqual(levels["tool:cursor"], "warn")
        self.assertEqual(levels["daily"], "ok")
        self.led.add("cursor", "gpt-4o", cost=6.0)  # daily 10.5 over
        levels = {scope: level for level, scope, *_ in self.led.check()}
        self.assertEqual(levels["daily"], "over")
        self.assertEqual(levels["tool:cursor"], "over")

    def test_savings_and_unused_subs(self):
        self.led.add("chat", "deepseek-chat", 1_000_000, 1_000_000)
        self.led.add_sub("unused-pro", 145, used_days=0)
        self.led.add_sub("used-pro", 145, used_days=12)
        s = self.led.savings()
        self.assertGreater(s["saved"], 0)
        self.assertEqual(s["premium"], "claude-opus")
        self.assertEqual([x["name"] for x in s["unused_subs"]], ["unused-pro"])
        self.assertEqual(s["unused_cost"], 145)

    def test_custom_price_and_rate(self):
        self.led.data["prices"]["my-model"] = [1.0, 2.0]
        self.led.data["rate"] = 7.0
        self.assertAlmostEqual(self.led.cost_cny("my-model", 1_000_000, 0), 7.0)

    def test_i18n_all_langs(self):
        self.assertEqual(len(LANGS), 10)
        for key, table in STRINGS.items():
            for lang in LANGS:
                self.assertIn(lang, table, f"{key} missing {lang}")
        self.assertEqual(normalize_lang("en_US.UTF-8"), "en")
        self.assertEqual(normalize_lang("jp"), "ja")
        self.assertIn("80", t("en", "warn_near", pct=80))

    def test_cli_flow(self):
        self.assertEqual(main(["--db", self.db, "budget", "--daily", "100"]), 0)
        self.assertEqual(main(["--db", self.db, "add", "--tool", "cursor",
                               "--model", "gpt-4o-mini", "--in", "10000", "--out", "2000"]), 0)
        self.assertEqual(main(["--lang", "ja", "--db", self.db, "report"]), 0)
        self.assertEqual(main(["--db", self.db, "add", "--tool", "x", "--model", "nope"]), 1)
        # overspend exit code 2
        main(["--db", self.db, "add", "--tool", "x", "--model", "gpt-4o", "--cost", "200"])
        self.assertEqual(main(["--db", self.db, "check"]), 2)


if __name__ == "__main__":
    unittest.main()
