# AI Wallet Guard ai-wallet-guard

> 🖥️ **图形窗口版**：下载 Releases 的 `ai-wallet-guard-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

[中文](README.md) | [English](README.en.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [العربية](README.ar.md)

Local ledger for AI tool usage and cost: budgets, overspend alerts (exit codes for scripts), savings reports and unused-subscription detection. Data stays in one local JSON file; zero dependencies, no network.

## Usage
```bash
pip install .
ai-wallet-guard --lang en budget --daily 20 --monthly 300
ai-wallet-guard --lang en add --tool cursor --model claude-sonnet --in 120000 --out 30000
ai-wallet-guard --lang en check
ai-wallet-guard --lang en report
```

## Window app & updates (v0.2.0)

Double-clicking the downloaded binary (or running with no arguments) opens a clean minimal window that **auto-loads your local ledger** (and guides one-click creation when there is none): today/this-month spend, by-tool/by-model breakdowns, savings report and recent entries, plus **one-click monthly report / budget check**, **quick add**, and **save budget** — all in the window; a corrupt ledger is shown explicitly. Data stays on this computer. The window checks GitHub Releases for a newer version and can download it in one click (offline never blocks bookkeeping); the sidebar also has a manual check. CLI equivalents: `ai-wallet-guard update [--download]`, `--tk` for the classic window, `--self-test` for a headless smoke test (throwaway ledger). 10 UI languages including Arabic (RTL), dark mode follows the system.

Full documentation: [README.md](README.md) (Chinese). Built-in prices are examples (USD per 1M tokens); verify with vendors and edit via `prices set`. MIT License.
