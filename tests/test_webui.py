import json
import os
import sys
import tempfile
import threading
import unittest
import unittest.mock
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from ai_wallet_guard import cli, updates, webui
from ai_wallet_guard.app_html import UI

LANGS = ["zh-CN", "en", "ja", "ko", "es", "fr", "de", "pt", "ru", "ar"]


class TestPage(unittest.TestCase):
    def test_ten_langs_same_keys(self):
        self.assertEqual(sorted(UI), sorted(LANGS))
        base = set(UI["zh-CN"])
        for lang in LANGS:
            self.assertEqual(set(UI[lang]), base, lang)
            for key, text in UI[lang].items():
                self.assertTrue(text.strip(), f"{lang}:{key}")

    def test_clean_minimal_no_flashy(self):
        html = webui.render_html()
        for token in ("prefers-color-scheme", "#f5f5f7", "nav_overview",
                      "/api/state", "/api/add", "/api/budget", "/api/init",
                      "/api/check-update"):
            self.assertIn(token, html)
        for banned in ("linear-gradient", "backdrop-filter", "App Store",
                       "苹果商店"):
            self.assertNotIn(banned, html)

    def test_icon_embedded(self):
        self.assertIn("#1da856", webui.render_html())


class TestLedgerApi(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = os.path.join(self.tmp.name, "ledger.json")

    def tearDown(self):
        self.tmp.cleanup()

    def test_no_ledger_then_init(self):
        data = webui.state_payload("zh-CN", db_path=self.db)
        self.assertFalse(data["exists"])
        self.assertEqual(data["entries_total"], 0)
        webui.init_ledger(self.db)
        data = webui.state_payload("zh-CN", db_path=self.db)
        self.assertTrue(data["exists"])

    def test_add_and_report(self):
        entry = webui.add_entry(
            {"tool": "cursor", "model": "claude-sonnet",
             "in_tokens": 120000, "out_tokens": 30000}, db_path=self.db)
        self.assertGreater(entry["cost"], 0)
        data = webui.state_payload("en", db_path=self.db)
        self.assertEqual(data["month"]["count"], 1)
        self.assertEqual(data["month"]["by_tool"][0][0], "cursor")
        self.assertEqual(data["recent"][0]["tool"], "cursor")
        self.assertIn("saved", data["savings"])

    def test_add_unknown_model_and_bad_input(self):
        with self.assertRaises(ValueError):
            webui.add_entry({"tool": "x", "model": "no-such-model"},
                            db_path=self.db)
        entry = webui.add_entry(
            {"tool": "x", "model": "no-such-model", "cost": 3.5},
            db_path=self.db)
        self.assertEqual(entry["cost"], 3.5)
        with self.assertRaises(ValueError):
            webui.add_entry({"tool": "", "model": "local"}, db_path=self.db)
        with self.assertRaises(ValueError):
            webui.add_entry({"tool": "x", "model": "local", "cost": -1},
                            db_path=self.db)

    def test_budget_save_and_check(self):
        webui.add_entry({"tool": "chat", "model": "deepseek-chat",
                         "cost": 50}, db_path=self.db)
        webui.save_budget({"daily": 10, "monthly": 300}, db_path=self.db)
        data = webui.state_payload("zh-CN", db_path=self.db)
        levels = {c["scope"]: c["level"] for c in data["checks"]}
        self.assertEqual(levels.get("daily"), "over")
        self.assertEqual(levels.get("monthly"), "ok")
        webui.save_budget({"daily": None, "monthly": None}, db_path=self.db)
        data = webui.state_payload("zh-CN", db_path=self.db)
        self.assertEqual(data["checks"], [])

    def test_corrupt_ledger_reported_not_raised(self):
        with open(self.db, "w", encoding="utf-8") as f:
            f.write("{not json")
        data = webui.state_payload("zh-CN", db_path=self.db)
        self.assertTrue(data["error"])
        self.assertEqual(data["entries_total"], 0)

    def test_server_roundtrip(self):
        srv = webui.make_server(db_path=self.db)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            base = f"http://127.0.0.1:{srv.server_address[1]}"
            with urllib.request.urlopen(base + "/", timeout=10) as r:
                self.assertEqual(r.status, 200)
            with urllib.request.urlopen(base + "/api/state?lang=ar",
                                        timeout=10) as r:
                data = json.loads(r.read().decode("utf-8"))
            self.assertEqual(data["lang"], "ar")
            self.assertFalse(data["exists"])
            body = json.dumps({}).encode()
            req = urllib.request.Request(
                base + "/api/init", data=body,
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=10) as r:
                data = json.loads(r.read().decode("utf-8"))
            self.assertTrue(data["exists"])
        finally:
            srv.shutdown()
            srv.server_close()


class TestUpdates(unittest.TestCase):
    def test_version_compare(self):
        self.assertTrue(updates.is_newer("v9.9.9", "0.2.0"))
        self.assertFalse(updates.is_newer("0.2.0", "0.2.0"))

    def test_pick_asset(self):
        assets = [
            {"name": "ai-wallet-guard-windows.exe",
             "browser_download_url": "https://x/win.exe"},
            {"name": "ai-wallet-guard-macos.zip",
             "browser_download_url": "https://x/mac.zip"},
            {"name": "ai-wallet-guard-linux",
             "browser_download_url": "https://x/linux"},
        ]
        self.assertTrue(updates.pick_asset(assets, "Windows")["url"]
                        .endswith("win.exe"))
        self.assertTrue(updates.pick_asset(assets, "Darwin")["url"]
                        .endswith("mac.zip"))
        self.assertTrue(updates.pick_asset(assets, "Linux")["url"]
                        .endswith("linux"))

    def test_check_offline_never_raises(self):
        with unittest.mock.patch.object(
                updates.urllib.request, "urlopen",
                side_effect=OSError("offline")):
            info = updates.check_software_update()
        self.assertFalse(info["update"])
        self.assertIn("offline", info["error"])

    def test_cli_update_mocked(self):
        fake = {"current": "0.2.0", "latest": "0.2.0", "update": False,
                "url": updates.RELEASES_PAGE, "asset": None, "error": ""}
        with unittest.mock.patch.object(
                cli.updates, "check_software_update", return_value=fake):
            self.assertEqual(cli.main(["update"]), 0)


if __name__ == "__main__":
    unittest.main()
