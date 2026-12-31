# AI钱包管家 ai-wallet-guard

> 🖥️ **图形窗口版**：下载 Releases 的 `ai-wallet-guard-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

[中文](README.md) | [English](README.en.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md) | [Português](README.pt.md) | [Русский](README.ru.md) | [العربية](README.ar.md)

## 📥 下载直接使用 / Download & run

- **免安装版**：到本仓库 **Releases** 下载 `ai-wallet-guard-windows.exe`（Windows）/ `ai-wallet-guard-macos` / `ai-wallet-guard-linux`，双击即用，无需 Python。
- **源码一键启动**（需 Python 3.10+）：Windows 双击 `start-windows.bat`，macOS 双击 `start-mac.command`，Linux 运行 `./start-linux.sh`。
- 打包与发布说明见 [PACKAGING.md](PACKAGING.md)。


**装在电脑上的 AI 账单守门员**：本地记录各 AI 工具（Cursor / Claude / ChatGPT / DeepSeek / 本地模型…）的用量与花费，设预算上限，超支提醒，月底出省钱报告。数据只存本机一个 JSON 文件，不上传、不联网、零依赖。

## 为什么需要它
AI 越用越贵、账单不可控：订阅叠订阅、API 按量扣费、Agent 循环一夜烧光额度。你不知道哪次调用花了多少钱，也不知道哪个订阅整月没打开过。钱包管家把账记清楚，超了提前喊，省了多少一目了然。

## 功能
- **记账**：按工具/模型记 token 用量，内置价目表自动算钱（人民币估算），也可直接记金额
- **预算**：每日/每月/单工具月预算上限，80% 警告、超支报警（退出码 1/2，可接脚本熔断）
- **省钱报告**：相比全程用最贵模型省了多少、闲置订阅清单、便宜/本地模型小提示
- **价目可改**：内置为示例价（美元/百万 token），`prices set` 按厂商官网核对后修改，汇率可调
- **10 大语言**：中文 English 日本語 한국어 Español Français Deutsch Português Русский العربية，`--lang` 切换

## 快速开始
```bash
pip install .            # 或直接 PYTHONPATH=src python3 -m ai_wallet_guard.cli
ai-wallet-guard budget --daily 20 --monthly 300
ai-wallet-guard add --tool cursor --model claude-sonnet --in 120000 --out 30000
ai-wallet-guard add --tool chat --model deepseek-chat --cost 3.5
ai-wallet-guard sub add --name ChatGPT-Plus --price 145 --used-days 0
ai-wallet-guard check    # 超支检查
ai-wallet-guard report   # 本月报告 + 省钱报告
ai-wallet-guard demo     # 示例数据跑一遍（写进默认账本）
ai-wallet-guard --lang en report
```

## 窗口版与在线更新（v0.2.0）

双击下载的程序（或无参数运行）打开简约窗口，**自动加载本机账本**（没有账本时引导一键创建）：概览页今日/本月花费、按工具/模型、本月省钱报告与最近记录一目了然，**一键看本月报告 / 一键预算检查**、**快速记一笔**、**保存预算**都在窗口里完成；账本损坏会在窗口明示。数据只存本机。窗口会查 GitHub Releases 有无新版并可一键下载（离线不影响记账），侧边栏也可手动检查。命令行对应：`ai-wallet-guard update [--download]` 检查/下载新版，`--tk` 打开经典窗口，`--self-test` 无界面冒烟测试（用临时账本，不碰真实账本）。10 大语言含阿拉伯语（RTL），深色模式自动适配。

## 说明
- 账本默认 `~/.ai-wallet-guard/ledger.json`，`--db` 可指定路径
- 内置价目是示例估算，请以各厂商官网为准；本地模型记为 `local`（¥0）
- 只管你自己的 Key 与订阅，不做共享额度/拼车

## 路线图
本地网关自动记账（改 Base URL 即接入）、异常循环熔断、智能路由降级到便宜/本地模型、图形面板。

MIT License

## Copyright & License

Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create). Licensed under the MIT License (see
`LICENSE`); copyright notice and watermark (`MUSE-WM-5abd1eda-f8445c21`) must be retained.
Name/icon are not licensed under MIT. See `NOTICE.md`; verify integrity
with `python pack_entry.py --verify-integrity`.
