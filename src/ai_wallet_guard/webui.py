# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-5abd1eda-f8445c21
"""Clean minimal desktop window: local AI wallet guard.

Zero dependencies. Serves the single-file page on 127.0.0.1 and opens it
like a native app (pywebview if installed, else Edge/Chrome ``--app``
window, else default browser). The ledger is the same local JSON file
the CLI uses; opening the window auto-loads it (and guides creation when
missing). The only network use is the optional update check. The page
pings the local server; when the window closes the pings stop and this
process exits, so a windowed exe never lingers invisibly.
"""
import json
import os
import shutil
import subprocess
import sys
import threading
import time
import urllib.parse
import urllib.request
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from . import __version__, updates
from .app_html import HTML, UI
from .core import Ledger, default_db_path
from .i18n import detect_lang

TITLE = "AI Wallet Guard"
PROFILE_DIR = "ai-wallet-guard"
# Flat version of assets/icon.svg (same glyph, solid colour for the window).
_ICON_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">'
    '<rect width="1024" height="1024" rx="232" fill="#1da856"/>'
    '<g stroke="#fff" stroke-width="54" stroke-linecap="round" '
    'stroke-linejoin="round"><rect x="252" y="342" width="520" '
    'height="340" rx="64" fill="none"/><path d="M284 452 H740" '
    'stroke-width="48"/><circle cx="648" cy="576" r="52" fill="none" '
    'stroke-width="44"/><circle cx="648" cy="576" r="26" fill="#fff" '
    'stroke="none"/></g></svg>'
)
_LOCK = threading.Lock()


def window_lang(lang):
    """Window language code (zh-CN/en/...) with a safe fallback."""
    if lang in UI:
        return lang
    if str(lang or "").lower().startswith("zh"):
        return "zh-CN"
    base = str(lang or "").split("-")[0].lower()
    return base if base in UI else "zh-CN"


def detect_window_lang():
    return window_lang(detect_lang())


def render_html(lang="zh-CN"):
    ui = json.dumps(UI, ensure_ascii=False).replace("</", "<\\/")
    return (HTML.replace("__UI_JSON__", ui)
                .replace("__ICON_SVG__", _ICON_SVG)
                .replace("__ICON_URI__",
                         urllib.parse.quote(_ICON_SVG, safe=""))
                .replace("__LS_KEY__", "wallet-guard-lang")
                .replace("__DEFAULT_LANG__", window_lang(lang)))


def _sorted_items(d):
    return [[k, round(v, 4)] for k, v in
            sorted(d.items(), key=lambda kv: -kv[1])]


def state_payload(lang="zh-CN", db_path=None):
    """Auto-load the local ledger; never raises for a missing file.
    A corrupt ledger is reported in ``error`` instead of crashing."""
    lang = window_lang(lang)
    path = db_path or default_db_path()
    exists = os.path.exists(path)
    error = ""
    try:
        led = Ledger(path)
    except Exception as exc:
        led = Ledger.__new__(Ledger)
        led.path = path
        led.data = {"entries": [], "budgets": {"daily": None,
                    "monthly": None, "tools": {}}, "subs": [],
                    "prices": {}, "rate": 7.2}
        error = str(exc)
    today = date.today().isoformat()
    month = today[:7]
    m = led.totals(month)
    t = led.totals(today)
    savings = led.savings(month)
    return {
        "lang": lang, "version": __version__, "exists": exists,
        "path": path, "error": error,
        "entries_total": len(led.data.get("entries", [])),
        "today": {"total": t["total"], "count": t["count"]},
        "month": {"total": m["total"], "count": m["count"],
                  "by_tool": _sorted_items(m["by_tool"]),
                  "by_model": _sorted_items(m["by_model"])},
        "budgets": led.data.get("budgets", {}),
        "checks": [{"level": level, "scope": scope, "spent": spent,
                    "limit": limit, "pct": pct}
                   for level, scope, spent, limit, pct in led.check()],
        "savings": savings,
        "recent": list(reversed(led.data.get("entries", [])[-10:])),
        "models": sorted(led.prices()),
    }


def init_ledger(db_path=None):
    """Create the ledger file with defaults if it does not exist."""
    path = db_path or default_db_path()
    with _LOCK:
        led = Ledger(path)
        if not os.path.exists(path):
            led.save()
    return path


def _num(value, name, integer=False):
    if value is None or value == "":
        return None
    try:
        num = int(value) if integer else float(value)
    except (TypeError, ValueError):
        raise ValueError(f"bad {name}")
    if num < 0:
        raise ValueError(f"bad {name}")
    return num


def add_entry(data, db_path=None):
    tool = str(data.get("tool") or "").strip()[:80]
    model = str(data.get("model") or "").strip()[:80]
    if not tool or not model:
        raise ValueError("tool and model are required")
    in_tokens = _num(data.get("in_tokens"), "in_tokens", integer=True) or 0
    out_tokens = _num(data.get("out_tokens"), "out_tokens", integer=True) or 0
    cost = _num(data.get("cost"), "cost")
    note = str(data.get("note") or "")[:200]
    with _LOCK:
        led = Ledger(db_path or default_db_path())
        entry = led.add(tool, model, in_tokens, out_tokens, cost,
                        note=note)
    if entry is None:
        raise ValueError("unknown_model")
    return entry


def save_budget(data, db_path=None):
    daily = _num(data.get("daily"), "daily")
    monthly = _num(data.get("monthly"), "monthly")
    with _LOCK:
        led = Ledger(db_path or default_db_path())
        budgets = led.data.setdefault(
            "budgets", {"daily": None, "monthly": None, "tools": {}})
        budgets["daily"] = daily
        budgets["monthly"] = monthly
        led.save()
    return budgets


def make_server(port=0, lang="zh-CN", db_path=None):
    html = render_html(lang).encode("utf-8")

    class Handler(BaseHTTPRequestHandler):
        def _send(self, body, ctype="application/json", status=200):
            if isinstance(body, (dict, list)):
                body = json.dumps(body, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            parsed = urllib.parse.urlparse(self.path)
            qs = urllib.parse.parse_qs(parsed.query)
            self.server.last_ping = time.time()
            if parsed.path == "/__ping":
                return self._send(b"ok", "text/plain")
            if parsed.path in ("/", "/index.html"):
                return self._send(html, "text/html; charset=utf-8")
            if parsed.path == "/api/state":
                return self._send(state_payload(
                    (qs.get("lang") or ["zh-CN"])[0], db_path=db_path))
            return self._send({"error": "not found"}, status=404)

        def do_POST(self):
            parsed = urllib.parse.urlparse(self.path)
            self.server.last_ping = time.time()
            try:
                length = int(self.headers.get("Content-Length") or 0)
                data = json.loads(self.rfile.read(length) or b"{}")
            except Exception:
                return self._send({"error": "bad json"}, status=400)
            try:
                if parsed.path == "/api/init":
                    init_ledger(db_path)
                    return self._send(state_payload(
                        data.get("lang", "zh-CN"), db_path=db_path))
                if parsed.path == "/api/add":
                    entry = add_entry(data, db_path=db_path)
                    return self._send({
                        "entry": entry,
                        "state": state_payload(data.get("lang", "zh-CN"),
                                               db_path=db_path)})
                if parsed.path == "/api/budget":
                    save_budget(data, db_path=db_path)
                    return self._send(state_payload(
                        data.get("lang", "zh-CN"), db_path=db_path))
                if parsed.path == "/api/check-update":
                    return self._send(updates.check_software_update())
                if parsed.path == "/api/download-update":
                    info = updates.check_software_update()
                    if not info["asset"]:
                        return self._send({"error": "no asset"}, status=400)
                    path = updates.download_update(info["asset"])
                    updates.open_path(os.path.dirname(path))
                    return self._send({"ok": True, "path": path,
                                       "latest": info["latest"]})
            except ValueError as exc:
                return self._send({"error": str(exc)}, status=400)
            except Exception as exc:
                return self._send({"error": str(exc)}, status=500)
            return self._send({"error": "not found"}, status=404)

        def log_message(self, *args):
            pass

    srv = _Server(("127.0.0.1", port), Handler)
    srv.last_ping = time.time()
    return srv


class _Server(ThreadingHTTPServer):
    daemon_threads = True
    last_ping = 0.0


def _browser_candidates():
    names = []
    if sys.platform.startswith("win"):
        roots = [os.environ.get("ProgramFiles(x86)", ""),
                 os.environ.get("ProgramFiles", ""),
                 os.environ.get("LOCALAPPDATA", "")]
        for root in roots:
            if root:
                names += [os.path.join(root, r"Microsoft\Edge\Application\msedge.exe"),
                          os.path.join(root, r"Google\Chrome\Application\chrome.exe")]
        names += ["msedge", "chrome"]
    elif sys.platform == "darwin":
        names += ["/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
                  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                  "microsoft-edge", "google-chrome"]
    else:
        names += ["microsoft-edge", "google-chrome", "google-chrome-stable",
                  "chromium", "chromium-browser", "brave-browser"]
    found = []
    for n in names:
        path = n if os.path.isfile(n) else shutil.which(n)
        if path and path not in found:
            found.append(path)
    return found


def _open_app_window(url):
    for exe in _browser_candidates():
        profile = Path.home() / ".cache" / PROFILE_DIR / "browser-profile"
        try:
            profile.mkdir(parents=True, exist_ok=True)
            kwargs = {"stdout": subprocess.DEVNULL,
                      "stderr": subprocess.DEVNULL,
                      "stdin": subprocess.DEVNULL}
            if os.name == "nt":
                # windowed exe 无控制台句柄, 子进程继承会失败/闪黑框
                kwargs["creationflags"] = getattr(
                    subprocess, "CREATE_NO_WINDOW", 0)
            return subprocess.Popen(
                [exe, f"--app={url}", "--window-size=1180,800",
                 f"--user-data-dir={profile}", "--no-first-run",
                 "--disable-extensions"], **kwargs)
        except Exception:
            continue
    return None


def main(argv=None):
    lang = detect_window_lang()
    srv = make_server(lang=lang)
    url = f"http://127.0.0.1:{srv.server_address[1]}/"
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        try:
            import webview  # optional: true native window when available
            webview.create_window(TITLE, url, width=1180, height=800,
                                  min_size=(860, 560))
            webview.start()
            return 0
        except ImportError:
            pass
        proc = _open_app_window(url)
        if proc is None:
            # 没有 Edge/Chrome 时不要跳默认浏览器页签: 抛错让入口
            # 打开 Tk 原生窗口兜底 (pack_entry 已处理)。
            raise RuntimeError("no Edge/Chrome app-window browser found")
        # 等窗口心跳: 冷启动/杀毒扫描时浏览器可能 >20s 才打开页面,
        # 首个心跳前给 120s; Edge/Chrome 把 --app 转发给已运行的
        # 同 profile 进程时启动器会立刻退出, 不能据此关服务器,
        # 否则刚打开的窗口就断连。心跳停 20s 才判定窗口已关。
        started = time.time()
        first_ping = srv.last_ping
        proc_exited_at = None
        while True:
            time.sleep(1)
            now = time.time()
            seen_ping = srv.last_ping > first_ping
            if proc.poll() is not None and proc_exited_at is None:
                proc_exited_at = now
            if seen_ping and now - srv.last_ping > 20:
                break
            if not seen_ping and proc_exited_at is not None \
                    and now - proc_exited_at > 15:
                break
            if not seen_ping and now - started > 120:
                break
        return 0
    finally:
        srv.shutdown()
        srv.server_close()


def self_test():
    """Headless smoke test: page renders, state API answers; no GUI.
    Uses a throwaway ledger so the real one is never touched."""
    import tempfile
    html = render_html()
    for token in ("nav_overview", "report_btn", "/api/state", "/api/add",
                  "/api/budget", "/api/init", "/api/check-update",
                  "prefers-color-scheme", "#f5f5f7"):
        assert token in html, token
    with tempfile.TemporaryDirectory() as tmp:
        db = os.path.join(tmp, "ledger.json")
        srv = make_server(db_path=db)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            base = f"http://127.0.0.1:{srv.server_address[1]}"
            with urllib.request.urlopen(base + "/", timeout=10) as resp:
                assert resp.status == 200
                assert "AI Wallet Guard" in resp.read().decode("utf-8")
            with urllib.request.urlopen(base + "/api/state?lang=en",
                                        timeout=10) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            assert data["exists"] is False and data["month"]["total"] == 0
            body = json.dumps({"tool": "chat", "model": "deepseek-chat",
                               "in_tokens": 50000,
                               "out_tokens": 20000}).encode("utf-8")
            req = urllib.request.Request(
                base + "/api/add", data=body,
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                out = json.loads(resp.read().decode("utf-8"))
            assert out["entry"]["cost"] > 0
            assert out["state"]["exists"] is True
        finally:
            srv.shutdown()
            srv.server_close()
    print("self-test ok: wallet window page + state served")
    return 0


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        raise SystemExit(self_test())
    raise SystemExit(main())
