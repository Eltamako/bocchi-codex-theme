# 2.16.2 · 托盘退出后启动 / Tray exit and startup

## 中文

2.16.2 改进了从桌面快捷方式启动主题的流程。托盘退出后，如果 Codex 窗口已经关闭、后台还在收尾，启动器最多等待 30 秒。后台退出后会在同一次点击中继续启动。普通窗口仍打开时，启动器会提示先保存工作并退出。

- 保留六款孤独摇滚壁纸、STARRY、Chat／Work、多窗口及 Work 首页修复。
- 重新核对首次启动、重复双击、中文路径、图片预览、输入框、上下边缘及快捷方式。自动化覆盖后台在第 22 秒退出的情况。

适配 **Codex 26.1120.50957**、Windows x64 安装包 **26.1120.6357.0**，启动器 **1.3.2**。

下载 **Bocchi-Codex-Theme-2.16.2-windows-x64.zip**，解压到新目录，运行 **01-安装.cmd** 或 **Install.cmd**，然后用桌面的 **Bocchi Codex Theme** 启动。

## English

2.16.2 improves desktop shortcut startup. After you exit from the system tray, the launcher can wait up to 30 seconds for a verified, windowless Codex process to finish closing. The same shortcut click continues once the process exits. If a regular Codex window remains open, the launcher asks you to save work and exit it.

- Includes all six Bocchi wallpapers, the STARRY picker, Chat and Work, task windows, and the Work home fix.
- Regression checks cover first launch, repeat clicks, Unicode shortcut paths, image previews, composer layout, and window seams. A test covers the background process exiting at 22 seconds.

Supported build **Codex 26.1120.50957**, Windows x64 package **26.1120.6357.0**, launcher **1.3.2**.

Download **Bocchi-Codex-Theme-2.16.2-windows-x64.zip**, extract it into a new folder, run **Install.cmd**, and open **Bocchi Codex Theme** from the desktop.
