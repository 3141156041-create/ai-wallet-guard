# AI Wallet Guard ai-wallet-guard

> 🖥️ **图形窗口版**：下载 Releases 的 `ai-wallet-guard-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

[中文](README.md) | [English](README.en.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [العربية](README.ar.md)

Registre local d'usage et de coûts IA : budgets, alertes de dépassement (codes de sortie), économies et abonnements inutilisés. Données en JSON local, zéro dépendance.

## Usage
```bash
pip install .
ai-wallet-guard --lang fr budget --daily 20 --monthly 300
ai-wallet-guard --lang fr add --tool cursor --model claude-sonnet --in 120000 --out 30000
ai-wallet-guard --lang fr check
ai-wallet-guard --lang fr report
```

Full documentation: [README.md](README.md) (Chinese). Built-in prices are examples (USD per 1M tokens); verify with vendors and edit via `prices set`. MIT License.
