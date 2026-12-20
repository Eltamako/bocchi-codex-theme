# 2.22.1 · Windows 启动修复 / Windows startup fix

## 中文

修复 Windows 同时注册 ChatGPT 和 Skydive 后，桌面主题快捷方式报 `CODEX_INSTALL_LAYOUT_CHANGED` 的问题。主题使用 ChatGPT 主入口，不启动或修改 Skydive。单独的 Skydive 助手不影响主题。若它启动的 ChatGPT 主程序仍在运行，启动器会说明原因并保留当前会话。

适配 **26.1215.40051**，Windows x64 安装包 **26.1215.4371.0**，启动器 **1.3.3**。旧客户端 26.1215.22330 请使用 [2.22.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.22.0)。

将 Windows 完整包解压到新文件夹，运行 **01-安装.cmd**。保存工作，从托盘退出原客户端，再打开桌面上的 **Bocchi Codex Theme**。

## English

Fixes `CODEX_INSTALL_LAYOUT_CHANGED` when Windows registers ChatGPT and Skydive under the same executable. The theme selects the main ChatGPT entry and leaves Skydive alone. The standalone companion does not block startup. If a ChatGPT host started by Skydive is still running, the launcher explains how to proceed without interrupting your work.

For **26.1215.40051**, Windows x64 package **26.1215.4371.0**, launcher **1.3.3**. For 26.1215.22330, use [2.22.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.22.0).

Extract the full Windows ZIP into a new folder and run **Install.cmd**. Save your work, exit the client from the system tray and open **Bocchi Codex Theme** from the desktop.
