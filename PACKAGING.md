# 打包说明 / Packaging — ai-wallet-guard（AI钱包管家）

## 普通用户：直接下载使用（推荐）
1. 打开本仓库右侧 **Releases**，下载对应系统的文件：
   - Windows：`ai-wallet-guard-windows.exe`，双击运行（命令行工具会打开窗口显示用法；带参数时在终端运行 `ai-wallet-guard-windows.exe --help`）
   - macOS：`ai-wallet-guard-macos`，首次打开若提示未验证开发者，右键 → 打开
   - Linux：`ai-wallet-guard-linux`，先 `chmod +x ai-wallet-guard-linux` 再运行
2. 无需安装 Python，无需联网（工具本身零依赖、本地运行）。

> 若 Releases 暂无文件，说明维护者还没打 tag 发布；可用下面的源码一键启动，或等自动打包完成。

## 源码一键启动（已装 Python 3.10+）
- Windows：双击 `start-windows.bat`（可把要处理的文件拖到它上面）
- macOS：双击 `start-mac.command`
- Linux：`./start-linux.sh`
- 命令行：`PYTHONPATH=src python -m ai_wallet_guard --help`

## 维护者：自动打包发布
推一个版本 tag 即自动打包三系统并发布到 Releases：
```bash
git tag v0.2.0 && git push origin v0.2.0
```
GitHub Actions（`.github/workflows/build-release.yml`）会在 Windows/macOS/Linux 上用 PyInstaller 打单文件，
产物 `ai-wallet-guard-windows.exe` / `ai-wallet-guard-macos` / `ai-wallet-guard-linux` 自动上传到该 tag 的 Release。
也可手动触发：仓库 Actions 页 → Build downloadable binaries → Run workflow（只产 artifact，不发 Release）。

## 本地手动打包
```bash
pip install pyinstaller
pyinstaller --onefile --name ai-wallet-guard --paths src pack_entry.py
# 产物在 dist/ 下
```

## 图形窗口

- 双击程序（无参数）打开简约窗口（白底、浅灰侧边栏、胶囊按钮，深色模式自动适配，10 大语言含阿拉伯语 RTL）：自动加载本机账本（无账本引导一键创建），一键看本月报告/预算检查、快速记一笔、保存预算；账本只存本机。窗口由本机服务 + 应用模式窗口呈现，无可用浏览器时兜底系统默认浏览器，关窗即退出；Windows 打包带 `--windowed --icon assets/icon.ico`，无黑框。
- 在线更新：窗口自动查 GitHub Releases（`3141156041-create/ai-wallet-guard`），有新版横幅提示并可一键下载对应系统包到「下载」文件夹；侧边栏可手动检查，离线不影响使用。命令行 `update [--download]` 同理。
- `--tk` 打开经典 tkinter 窗口；`--self-test` 无界面冒烟测试（打包流水线自动跑，防闪退）。
- 带参数运行（如 `ai-wallet-guard-windows.exe --help`）仍走原命令行，输出显示在控制台。
- 源码：双击 `start-windows.bat` / `start-mac.command` 或 `./start-linux.sh` 打开窗口；加参数则走命令行（`PYTHONPATH=src python -m ai_wallet_guard --help`）。
