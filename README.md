# 孤独摇滚 · Bocchi the Rock! Codex Theme

**简体中文 · [English](README.en.md)**

把结束乐队的小小夜场，留在每天聊天和工作的窗口里。这个《孤独摇滚》／波奇 Codex 桌面动漫主题，为 Windows 上的 Chat 与 Work 带来六款壁纸、STARRY 切换菜单和角色贴纸，也为正文留出安静的阅读空间。

A fan-made **Bocchi the Rock! anime theme for OpenAI Codex Desktop on Windows**: six wallpapers, a STARRY picker and comfortable Chat / Work reading. [Read the English guide →](README.en.md)

**[下载 Windows x64 完整包](https://github.com/Eltamako/bocchi-codex-theme/releases/download/v2.22.1/Bocchi-Codex-Theme-2.22.1-windows-x64.zip)** · [2.22.1 发行说明](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.22.1) · [安装指南](docs/使用说明.md) · [升级与恢复](docs/恢复与回退.md)

2.22.1 修复了 Windows 同时注册 ChatGPT 和 Skydive 后主题无法启动的问题。桌面快捷方式仍然打开 ChatGPT 主窗口，无需卸载 Skydive。

**适配版本** · Codex **26.1215.40051**／Windows 安装包 **26.1215.4371.0**。Codex 26.1215.22330 可继续使用 [2.22.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.22.0)。Codex 26.1212.21740 可继续使用 [2.21.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.21.0)。Codex 26.1209.41427 可继续使用 [2.20.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.20.0)。Codex 26.1209.22210 可继续使用 [2.19.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.19.0)。Codex 26.1201.41126 可继续使用 [2.18.1](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.18.1)。Codex 26.1123.101703 可继续使用 [2.17.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.17.0)。使用 Codex 26.1023.51421 的朋友，请下载 [2.8.1](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.8.1)。

本次延续 2.9.0 的启动修复、六款画面和操作方式。更新时的常见问题及对应检查整理在[更新回归清单](docs/更新回归清单.md)。Codex 26.1120.50957 请使用 [2.16.2](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.16.2)。Codex 26.1117.41037 请使用 [2.15.1](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.15.1)。Codex 26.1117.31558 请继续使用 [2.14.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.14.0)。Codex 26.1111.71704 请继续使用 [2.13.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.13.0)。Codex 26.1111.21308 请继续使用 [2.12.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.12.0)。Codex 26.1103.60933 请继续使用 [2.11.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.11.0)。Codex 26.1103.31037 请继续使用 [2.10.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.10.0)。客户端 26.1029.61003 请继续使用 [2.9.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.9.0)。

## 先看看实机效果

![孤独摇滚 Codex 桌面主题实机：冬装四人壁纸与 Work 首页](docs/screenshots/v2.4-live-work-home-winter.png)

*冬日候场 · Work 首页 / Winter Lights · Work home。*

![波奇 Codex 壁纸实机：漂浮乐器与 Work 对话阅读区](docs/screenshots/v2.4-live-work-floating-bocchi.png)

*波奇失重 · Work 对话 / Bocchi in Orbit · Work conversation。两张实机图均摄于 2.4 中文界面，已获授权公开。*

## 三步开始

1. 将 **Bocchi-Codex-Theme-2.22.1-windows-x64.zip** 完整解压到自己可写、准备长期保留的文件夹。
2. 双击 **01-安装.cmd** 或 **Install.cmd**。检查通过后，桌面会出现 **Bocchi Codex Theme**。
3. 先保存草稿、等正在处理的工作结束，再从托盘选择 Exit 退出普通 Codex，再双击桌面入口或 **02-启动主题.cmd / Start.cmd**。完成登录、进入 Chat 或 Work，主题会自动使用深色显示；点右上角 **STARRY** 挑选壁纸。

运行环境已经包含在完整包里，无需另装 Node.js。首次使用主题专用窗口可能需要登录自己的账号。请保留解压目录；通常无需管理员权限，也不会添加开机启动。

第一次使用时，完成登录并进入 Chat 或 Work，壁纸会自动出现。暂停主题后，窗口会恢复原外观；不会覆盖长期外观偏好。

GitHub 的 **Source code** 和发行页的 **source.zip** 用于查看源码与开发，不是完整安装包。详细步骤见 [使用说明](docs/使用说明.md)。

## 2.8.1 · 桌面启动与首页布局

- 修复启动和控制文件更新时的短暂读取竞态，减少偶发启动失败；主题 2.8.1，加载器 1.3.1。
- 再次打开桌面入口会唤回已验证的主题窗口；最小化时先恢复窗口，不重复启动客户端。
- 检测到另一份独立 Codex 主实例时，会等待退出并提示。主题内“在新窗口中打开”继续可用。
- 调整 Codex 首页纸箱波奇的位置，避开工具栏；偏低的标题、贴纸和输入区域一起适度上移，小窗口自动缩减位移。保留原生 Codex 图标。
- 打开或关闭项目、环境等原生菜单时，首页内容保持原位；贴纸在菜单打开时暂时隐藏，关闭后恢复。
- 六款壁纸、配色、取景、操作入口与客户端适配范围不变。手机任务占用仍需修复后的多窗口实测确认，详见 [验证记录](docs/验证记录.md)。

## 2.8.0 历史更新 — 新版客户端适配

- 对应 Codex 26.1023.51421／Windows 安装包 26.1023.6621.0，该版本加载器为 1.3.0。
- 保留 2.7.0 的六款画面、多窗口、动态 Chat、输入框防漏、图片预览、双语菜单和安装保护。
- 恢复首页标题、模式切换和纸箱波奇贴纸的对齐，清除输入框旁的底栏黑块，并修正 Chat 表格偏右；壁纸配色、取景和渐变保持不变。Mac 运行时继续独立开发。
- 检查范围和实机待办见 [验证记录](docs/验证记录.md)；旧客户端请使用 2.7.0。

## 2.7.0 · 新版 Windows 适配

- 本地任务选择“在新窗口中打开”后，也会自动加载壁纸。每个窗口可以保留自己的选择，新窗口沿用最近一次成功保存的壁纸；暂停和恢复作用于全部主题窗口。

- 适配 Codex 26.1021.31345／安装包 26.1021.3705.0，主题 2.7.0，加载器 1.3.0。
- 更新 Chat 正文识别，保留六款壁纸、已确认的画面与原有交互保护。
- 修复英文代码页下桌面快捷方式中文路径损坏；使用 Unicode 读写并核对原始参数。
- 客户端查询、安装清单、架构与版本问题分别提示，保留原界面和诊断代码。
- 安装器核对发行清单后，仅处理清单内脚本的下载标记；不更改系统执行策略。Windows 包不包含实验性 macOS 功能。

## 2.6.2 · 加载恢复与安装归属修复

- 合并 r3：渲染安装按代际取消，过时任务不能覆盖新实例；requestAnimationFrame 等待有界，改善最小化后恢复。
- 加载器区分暂时连接故障与身份/配置错误；连续暂时故障最多恢复 60 秒，退避期间每 250 毫秒响应暂停或停止。
- 校验安装记录归属，拒绝复制目录携带的外部状态路径；加强配置校验及进程身份保护。
- 加入安装、连接恢复和进程身份行为回归；六款壁纸、素材及客户端适配范围保持不变。
- 主题 2.6.2，加载器 1.2.2；Windows x64，Codex 26.1016.51333／安装包 26.1016.6573.0。
- 实机重复启动与真实断连恢复尚未验证；详见验证记录。

## 2.6.1 · 桌面入口与图片预览修复

- 升级时识别旧的“Codex · 孤独摇滚”桌面入口，核对启动命令及主题安装记录后备份，再迁移为 Bocchi Codex Theme，避免退出后误启旧版。不会改动同名但无法确认归属的快捷方式。
- 修复 Chat 打开图片时替换输入框导致壁纸被移除的问题，保留打开和关闭动画中的完整场景。
- 补齐收起侧边栏后独立标题区域的左上圆角。
- 桌面入口使用本机已验证 Codex 安装中的原应用图标，并保存本地副本，不再显示 PowerShell 图标；图标不随发行包分发。
- 保持六款壁纸、配色、渐变、人物取景和两张实机展示图；STARRY 不增加光晕。
- 适配范围不变：Windows x64，Codex 26.1016.51333／安装包 26.1016.6573.0。主题 2.6.1，加载器 1.2.1。版本不匹配保护保留。

## 新版 Codex 适配

适配新版 Codex 的页面布局，合并侧栏与标签面板切换的流畅度优化，并提供更具体的加载诊断。六款壁纸与已确认画面效果保持不变。旧版 Codex 26.1013.40934 请继续使用 [2.5.1](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.5.1)。[完整更新记录](CHANGELOG.md)

## 2.5 带来了什么

- 中文和英文共用同一个安装包；安装提示、STARRY 菜单和错误说明都有对应语言。
- 波奇单人款恢复暗灰紫底色，整体小幅下移，主图和环境一起对齐。
- 自动使用深色显示，暂停时恢复；首次登录或页面未就绪也有下一步说明。
- 保留六款壁纸选择记忆、正文阅读遮罩、输入框防漏与侧栏切换修复。

## 语言与日常入口

默认自动选择语言：安装工具跟随 Windows，STARRY 菜单优先跟随客户端。想手动选择时，打开 **06-语言设置.cmd / Language.cmd**，选择自动、简体中文或 English。这里只改变主题自己的文字，不会修改系统或官方客户端语言。

| 想做的事 | 中文入口 | English entry |
| --- | --- | --- |
| 安装、建立桌面入口 | 01-安装.cmd | Install.cmd |
| 打开主题窗口 | 02-启动主题.cmd | Start.cmd |
| 暂停主题，保留当前窗口 | 03-暂停主题.cmd | Pause.cmd |
| 恢复主题 | 04-恢复主题.cmd | Resume.cmd |
| 回到普通客户端 | 05-恢复原界面.cmd | Restore.cmd |
| 调整主题语言 | 06-语言设置.cmd | Language.cmd |

## 六款壁纸

| 下北泽夜场 / Shimokitazawa Nights | 四色肖像 / Four Colors, Four Portraits |
| --- | --- |
| ![下北泽夜场壁纸原图](theme/wallpapers/night-stage/main.png) | ![结束乐队四色肖像壁纸原图](theme/wallpapers/color-portraits/main.png) |
| **后台合影 / After the Show · Backstage** | **波奇失重 / Bocchi in Orbit** |
| ![后台合影壁纸原图](theme/wallpapers/backstage/main.png) | ![波奇与漂浮乐器壁纸原图](theme/wallpapers/floating-bocchi/main.png) |
| **冬日候场 / Winter Lights** | **随身节拍 / Headphone Harmony** |
| ![冬装四人壁纸原图](theme/wallpapers/winter-night/main.png) | ![耳机四人壁纸原图](theme/wallpapers/headphone-evening/main.png) |

上面是原图；实际界面会按窗口尺寸、Chat／Work 模式和面板空间调整取景及阅读遮罩。

## 升级、兼容与反馈

升级时请把新版本解压到新文件夹，旧目录先保留。可以迁移壁纸选择，语言在新版里重新选择即可；不要复制旧的运行状态或整个登录目录。[升级与回退步骤](docs/恢复与回退.md)

本版使用 Windows PowerShell 5.1 与包内 Node.js v24.19.0。它通过本机调试连接加载主题，不修改官方安装包、系统代理或普通客户端外观配置。客户端更新后需要重新验证适配，改版本号本身不能完成适配。[加载方式](docs/加载方式与目录.md) · [验证范围](docs/验证记录.md)

遇到问题，欢迎在 [Issues](https://github.com/Eltamako/bocchi-codex-theme/issues) 留下主题版本、客户端版本、复现步骤和去掉个人内容的截图。无需上传整个本地数据目录。

## 许可与致谢

程序代码使用 [MIT 许可](LICENSE)，感谢 [Codex Dynamic Skin](https://github.com/CCDawn/Codex-Dynamic-Skin) 的基础工作。[第三方说明](THIRD_PARTY_NOTICES.md)

壁纸、贴纸及角色视觉素材不包含在代码 MIT 授权内；来源和授权记录的现有边界见 [素材说明](ASSETS.md)。本项目是非官方同人定制，与 OpenAI 及《孤独摇滚》官方没有隶属关系。

原始参考图片来源：X《孤独摇滚！》动画官方账号 [@BTR_anime](https://x.com/BTR_anime)（素材提供者说明）。壁纸包含 AI 扩图与后续修整，相关图片及角色版权归各自权利人所有。

[更新记录](CHANGELOG.md) · [版本选择](docs/版本选择.md) · [开发与打包](docs/开发与打包.md)


2.6.2 启动提醒：从托盘选择 Exit 后，可直接打开主题入口；启动器会等候退出完成。重复点击会等待已在进行的操作。新版请解压到独立文件夹，保留旧版用于回退。

感谢 greppro 对 Mac 适配、平台打包边界和测试的投入，详见[协作致谢](THIRD_PARTY_NOTICES.md#协作致谢--contributor-thanks)。Mac 支持继续在独立实验分支推进。
