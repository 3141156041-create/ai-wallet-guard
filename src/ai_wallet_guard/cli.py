# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-5abd1eda-f8445c21
"""CLI: ai-wallet-guard [--lang zh] [--db path] <add|budget|check|report|list|sub|prices|demo>"""
import argparse
import os
import sys
from datetime import date

from . import __version__, updates
from .core import Ledger
from .i18n import LANGS, detect_lang, t


def _money(v):
    return f"¥{v:,.2f}"


def build_parser(lang):
    p = argparse.ArgumentParser(prog="ai-wallet-guard", description=t(lang, "app_desc"))
    p.add_argument("--lang", choices=LANGS, default=None)
    p.add_argument("--version", action="version",
                   version=f"%(prog)s {__version__}")
    p.add_argument("--db", default=None, help="ledger JSON path")
    sub = p.add_subparsers(dest="cmd")

    a = sub.add_parser("add")
    a.add_argument("--tool", required=True)
    a.add_argument("--model", required=True)
    a.add_argument("--in", dest="in_tokens", type=int, default=0)
    a.add_argument("--out", dest="out_tokens", type=int, default=0)
    a.add_argument("--cost", type=float, default=None, help="CNY, overrides token pricing")
    a.add_argument("--date", default=None)
    a.add_argument("--note", default="")

    b = sub.add_parser("budget")
    b.add_argument("--daily", type=float, default=None)
    b.add_argument("--monthly", type=float, default=None)
    b.add_argument("--tool", default=None)
    b.add_argument("--tool-monthly", type=float, default=None)

    sub.add_parser("check")

    r = sub.add_parser("report")
    r.add_argument("--month", default=None, help="YYYY-MM, default current month")

    li = sub.add_parser("list")
    li.add_argument("--limit", type=int, default=20)

    s = sub.add_parser("sub")
    s.add_argument("action", choices=["add", "list"])
    s.add_argument("--name", default=None)
    s.add_argument("--price", type=float, default=None, help="CNY per month")
    s.add_argument("--used-days", type=int, default=0)

    pr = sub.add_parser("prices")
    pr.add_argument("action", choices=["list", "set"])
    pr.add_argument("--model", default=None)
    pr.add_argument("--in", dest="in_price", type=float, default=None)
    pr.add_argument("--out", dest="out_price", type=float, default=None)
    pr.add_argument("--rate", type=float, default=None, help="USD->CNY rate")

    sub.add_parser("demo")

    u = sub.add_parser("update")
    u.add_argument("--download", action="store_true",
                   help="download the new version into Downloads")
    return p


def _print_check(led, lang):
    checks = led.check()
    if not checks:
        print(t(lang, "no_budget"))
        return 0
    worst = 0
    for level, scope, spent, limit, pct in checks:
        label = {"daily": t(lang, "daily"), "monthly": t(lang, "monthly")}.get(scope, scope)
        print(f"{label}: {_money(spent)} / {_money(limit)} ({pct}%)")
        if level == "over":
            print("  ⛔ " + t(lang, "over_budget"))
            worst = max(worst, 2)
        elif level == "warn":
            print("  ⚠️ " + t(lang, "warn_near", pct=pct))
            worst = max(worst, 1)
    if worst == 0:
        print("✅ " + t(lang, "all_ok"))
    return worst


def _report(led, lang, month):
    month = month or date.today().isoformat()[:7]
    today = date.today().isoformat()
    print(f"== {t(lang, 'today')} {today}: {_money(led.totals(today)['total'])}")
    m = led.totals(month)
    print(f"== {t(lang, 'this_month')} {month}: {_money(m['total'])} ({m['count']})")
    if not m["rows"]:
        print(t(lang, "no_data"))
        return 0
    print(f"-- {t(lang, 'by_tool')}")
    for k, v in sorted(m["by_tool"].items(), key=lambda kv: -kv[1]):
        print(f"   {k}: {_money(v)}")
    print(f"-- {t(lang, 'by_model')}")
    for k, v in sorted(m["by_model"].items(), key=lambda kv: -kv[1]):
        print(f"   {k}: {_money(v)}")
    s = led.savings(month)
    print(f"== {t(lang, 'savings')}")
    print(f"   {t(lang, 'saved_vs_premium')} ({s['premium']}): {_money(s['saved'])}")
    if s["unused_subs"]:
        names = ", ".join(x["name"] for x in s["unused_subs"])
        print(f"   {t(lang, 'unused_sub')}: {names} ({_money(s['unused_cost'])}/mo)")
    print("   " + t(lang, "tip_cheap"))
    return _print_check(led, lang)


def _run_update(argv):
    """Check GitHub Releases for a newer version; --download fetches it."""
    import argparse as _ap
    parser = _ap.ArgumentParser(prog="ai-wallet-guard update",
                                description="Check for a newer version")
    parser.add_argument("--download", action="store_true",
                        help="download the new version into Downloads")
    parser.add_argument("--lang", default=None)
    args = parser.parse_args(argv)
    zh = str(args.lang or "").lower().startswith("zh")
    info = updates.check_software_update()
    if info["error"]:
        print(("检查更新失败（离线不影响使用）: " if zh else
               "Update check failed (offline is fine): ") + info["error"])
        return 1
    if not info["update"]:
        print((f"已是最新版 {info['current']}" if zh else
               f"Already up to date ({info['current']})"))
        return 0
    print((f"有新版 {info['latest']}（当前 {info['current']}）: {info['url']}"
           if zh else
           f"New version {info['latest']} (current {info['current']}): "
           f"{info['url']}"))
    if args.download:
        if not info["asset"]:
            print("no downloadable asset for this system")
            return 1
        path = updates.download_update(info["asset"])
        updates.open_path(os.path.dirname(path))
        print(("已下载到: " if zh else "Downloaded to: ") + path)
    return 0


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    # peek --lang for localized help
    lang = detect_lang(argv[argv.index("--lang") + 1] if "--lang" in argv[:-1] else None)
    args = build_parser(lang).parse_args(argv)
    lang = detect_lang(args.lang)
    if args.cmd == "update":
        return _run_update(
            (["--download"] if args.download else []) +
            (["--lang", lang] if lang else []))
    led = Ledger(args.db)

    if args.cmd == "add":
        e = led.add(args.tool, args.model, args.in_tokens, args.out_tokens,
                    args.cost, args.date, args.note)
        if e is None:
            print(t(lang, "unknown_model"))
            return 1
        print(f"{t(lang, 'recorded')}: {e['tool']} / {e['model']} "
              f"{t(lang, 'cost')} {_money(e['cost'])}")
        return _print_check(led, lang)
    if args.cmd == "budget":
        if any(v is not None for v in (args.daily, args.monthly, args.tool_monthly)):
            led.set_budget(args.daily, args.monthly, args.tool, args.tool_monthly)
        b = led.data["budgets"]
        print(f"{t(lang, 'budget')}: {t(lang, 'daily')}={b.get('daily')} "
              f"{t(lang, 'monthly')}={b.get('monthly')} tools={b.get('tools', {})}")
        return _print_check(led, lang)
    if args.cmd == "check":
        return _print_check(led, lang)
    if args.cmd == "report":
        return _report(led, lang, args.month)
    if args.cmd == "list":
        for e in led.data["entries"][-args.limit:]:
            print(f"{e['date']} {e['tool']} {e['model']} in={e['in']} out={e['out']} {_money(e['cost'])}")
        if not led.data["entries"]:
            print(t(lang, "no_data"))
        return 0
    if args.cmd == "sub":
        if args.action == "add":
            led.add_sub(args.name, args.price, args.used_days)
            print(f"{t(lang, 'recorded')}: {args.name} {_money(args.price)}/mo")
        else:
            for s in led.data["subs"]:
                print(f"{s['name']}: {_money(s['price'])}/mo used_days={s['used_days']}")
        return 0
    if args.cmd == "prices":
        if args.action == "set":
            if args.model:
                led.data["prices"][args.model] = [args.in_price, args.out_price]
            if args.rate:
                led.data["rate"] = args.rate
            led.save()
        print(t(lang, "prices_note"))
        for k, (i, o) in sorted(led.prices().items()):
            print(f"   {k}: in=${i}/1M out=${o}/1M")
        return 0
    if args.cmd == "demo":
        led.set_budget(daily=20, monthly=300)
        led.add("cursor", "claude-sonnet", 120000, 30000)
        led.add("chat", "deepseek-chat", 50000, 20000)
        led.add("local-llm", "local", 200000, 80000)
        led.add_sub("unused-ai-pro", 145, used_days=0)
        return _report(led, lang, None)
    build_parser(lang).print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
