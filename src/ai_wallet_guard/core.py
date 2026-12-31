# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-5abd1eda-f8445c21
"""Core ledger: local JSON store, pricing, budgets, savings. Zero dependencies."""
import json
import os
from collections import defaultdict
from datetime import date

# Example prices, USD per 1M tokens (input, output). Verify with vendors; edit via `prices set`.
DEFAULT_PRICES = {
    "gpt-4o": (2.5, 10.0), "gpt-4o-mini": (0.15, 0.6),
    "claude-opus": (15.0, 75.0), "claude-sonnet": (3.0, 15.0), "claude-haiku": (0.8, 4.0),
    "deepseek-chat": (0.27, 1.1), "deepseek-reasoner": (0.55, 2.19),
    "qwen-plus": (0.4, 1.2), "qwen-turbo": (0.05, 0.2),
    "gemini-flash": (0.3, 2.5), "gemini-pro": (1.25, 10.0),
    "local": (0.0, 0.0),
}
DEFAULT_RATE = 7.2  # USD -> CNY, editable


def default_db_path():
    return os.path.join(os.path.expanduser("~"), ".ai-wallet-guard", "ledger.json")


class Ledger:
    def __init__(self, path=None):
        self.path = path or default_db_path()
        self.data = {"entries": [], "budgets": {"daily": None, "monthly": None, "tools": {}},
                     "subs": [], "prices": {}, "rate": DEFAULT_RATE}
        if os.path.exists(self.path):
            with open(self.path, encoding="utf-8") as f:
                self.data.update(json.load(f))

    def save(self):
        os.makedirs(os.path.dirname(os.path.abspath(self.path)), exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self.data, f, ensure_ascii=False, indent=1)

    # pricing -------------------------------------------------------------
    def prices(self):
        merged = dict(DEFAULT_PRICES)
        for k, v in self.data.get("prices", {}).items():
            merged[k] = tuple(v)
        return merged

    def cost_cny(self, model, in_tokens, out_tokens):
        price = self.prices().get(model)
        if price is None:
            return None
        usd = in_tokens / 1e6 * price[0] + out_tokens / 1e6 * price[1]
        return round(usd * self.data.get("rate", DEFAULT_RATE), 4)

    def premium_model(self):
        return max(self.prices().items(), key=lambda kv: kv[1][0] + kv[1][1])[0]

    # entries -------------------------------------------------------------
    def add(self, tool, model, in_tokens=0, out_tokens=0, cost=None, day=None, note=""):
        if cost is None:
            cost = self.cost_cny(model, in_tokens, out_tokens)
            if cost is None:
                return None
        entry = {"date": day or date.today().isoformat(), "tool": tool, "model": model,
                 "in": int(in_tokens), "out": int(out_tokens), "cost": round(float(cost), 4),
                 "note": note}
        self.data["entries"].append(entry)
        self.save()
        return entry

    def totals(self, prefix=None):
        """prefix: 'YYYY-MM-DD' for a day, 'YYYY-MM' for a month, None for all."""
        rows = [e for e in self.data["entries"] if not prefix or e["date"].startswith(prefix)]
        by_tool, by_model = defaultdict(float), defaultdict(float)
        for e in rows:
            by_tool[e["tool"]] += e["cost"]
            by_model[e["model"]] += e["cost"]
        return {"total": round(sum(e["cost"] for e in rows), 4), "count": len(rows),
                "by_tool": dict(by_tool), "by_model": dict(by_model), "rows": rows}

    # budgets / alerts ------------------------------------------------------
    def set_budget(self, daily=None, monthly=None, tool=None, tool_monthly=None):
        b = self.data["budgets"]
        if daily is not None:
            b["daily"] = daily
        if monthly is not None:
            b["monthly"] = monthly
        if tool and tool_monthly is not None:
            b.setdefault("tools", {})[tool] = tool_monthly
        self.save()
        return b

    def check(self, today=None):
        """Return list of (level, scope, spent, limit, pct); level: ok|warn|over."""
        today = today or date.today().isoformat()
        month = today[:7]
        b = self.data["budgets"]
        checks = []
        def add(scope, spent, limit):
            if not limit:
                return
            pct = round(spent / limit * 100, 1) if limit else 0
            level = "over" if spent >= limit else "warn" if pct >= 80 else "ok"
            checks.append((level, scope, round(spent, 4), limit, pct))
        add("daily", self.totals(today)["total"], b.get("daily"))
        add("monthly", self.totals(month)["total"], b.get("monthly"))
        month_tools = self.totals(month)["by_tool"]
        for tool, limit in b.get("tools", {}).items():
            add("tool:" + tool, month_tools.get(tool, 0.0), limit)
        return checks

    # subscriptions / savings ----------------------------------------------
    def add_sub(self, name, price_cny, used_days=0):
        self.data["subs"].append({"name": name, "price": float(price_cny),
                                   "used_days": int(used_days)})
        self.save()

    def savings(self, month=None):
        rows = self.totals(month)["rows"]
        premium = self.premium_model()
        actual = sum(e["cost"] for e in rows)
        baseline = 0.0
        for e in rows:
            if e["in"] or e["out"]:
                baseline += self.cost_cny(premium, e["in"], e["out"]) or 0
            else:
                baseline += e["cost"]
        unused = [s for s in self.data["subs"] if s.get("used_days", 0) == 0]
        return {"actual": round(actual, 4), "baseline": round(baseline, 4),
                "saved": round(max(baseline - actual, 0), 4), "premium": premium,
                "unused_subs": unused,
                "unused_cost": round(sum(s["price"] for s in unused), 4)}
