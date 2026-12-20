# Bocchi the Rock! · Codex Desktop Theme

**[简体中文](README.md) · English**

Bring a little of Kessoku Band’s backstage world into your everyday chats and work. This unofficial **Bocchi the Rock! anime theme for OpenAI Codex Desktop on Windows** includes six wallpapers, a STARRY wallpaper picker and character stickers, with space to keep your conversations readable.

**[Download the Windows x64 package](https://github.com/Eltamako/bocchi-codex-theme/releases/download/v2.22.1/Bocchi-Codex-Theme-2.22.1-windows-x64.zip)** · [2.22.1 release notes](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.22.1) · [Installation](docs/en/install.md) · [Upgrade and restore](docs/en/upgrade-restore.md)

Version 2.22.1 fixes startup when ChatGPT and Skydive share the same executable. The shortcut opens the main ChatGPT window. You can keep Skydive installed.

**Supported client** · Codex **26.1215.40051** / Windows package **26.1215.4371.0**. For Codex 26.1215.22330, use [2.22.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.22.0). For Codex 26.1212.21740, use [2.21.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.21.0). For Codex 26.1209.41427, use [2.20.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.20.0). For Codex 26.1209.22210, use [2.19.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.19.0). For Codex 26.1201.41126, use [2.18.1](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.18.1). For Codex 26.1123.101703, use [2.17.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.17.0). For Codex 26.1023.51421, use [2.8.1](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.8.1).

This build retains the 2.9.0 startup fixes and all six wallpapers. See the [update regression checklist](docs/en/update-regressions.md). Use [2.16.2](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.16.2) for Codex 26.1120.50957. Use [2.15.1](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.15.1) for Codex 26.1117.41037, [2.14.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.14.0) for Codex 26.1117.31558, [2.13.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.13.0) for Codex 26.1111.71704, [2.12.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.12.0) for Codex 26.1111.21308, [2.11.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.11.0) for Codex 26.1103.60933 or [2.10.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.10.0) for 26.1103.31037. Use [2.9.0](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.9.0) for Codex 26.1029.61003.

## See it in the app

![Bocchi the Rock Codex theme: Winter Lights wallpaper on the Work home page](docs/screenshots/v2.4-live-work-home-winter.png)

*Winter Lights · Work home.*

![Bocchi in Orbit Codex wallpaper: floating instruments beside a Work conversation](docs/screenshots/v2.4-live-work-floating-bocchi.png)

*Bocchi in Orbit · Work conversation. Both screenshots were captured in the 2.4 Chinese interface and are shared with permission.*

## Get started in three steps

1. Extract **Bocchi-Codex-Theme-2.22.1-windows-x64.zip** into a writable folder you will keep.
2. Run **Install.cmd**. Setup checks the files and creates a **Bocchi Codex Theme** desktop shortcut.
3. Save your drafts, let active work finish and choose Exit from the tray to close the ordinary Codex client. Open the desktop shortcut or **Start.cmd**, sign in if needed, and enter Chat or Work. Dark appearance is applied automatically while the theme is active. Choose a wallpaper from **STARRY** in the top-right corner.

The Windows package includes its runtime; you don’t need to install Node.js separately. First use of the dedicated theme window may ask you to sign in to your own account. Keep the extracted folder in place. Administrator access is normally unnecessary, and setup adds no startup task.

After first-time sign-in, enter Chat or Work and the wallpaper will load automatically. Pausing the theme restores the window’s original appearance without overwriting your saved preference.

Choose the Windows package for everyday use. **source.zip** and GitHub’s automatic **Source code** downloads are for development and do not include the runtime binary. [Full installation guide](docs/en/install.md)

## 2.8.1 · Desktop startup and home layout

- Handles brief read races while startup and control files are replaced, reducing intermittent launch failures. Theme 2.8.1; loader 1.3.1.
- Opening the shortcut again brings back the verified themed window, restoring it if minimized without launching another client.
- If another independent Codex main process is detected, the launcher waits for it to exit and explains what to do. **Open in new window** within the themed client remains supported.
- Keeps the box Bocchi sticker clear of the Codex home toolbar and gently raises low-positioned home content as a group, with a smaller lift when space is limited. The native Codex icon remains visible.
- Opening or closing native project and environment menus keeps the home layout steady. Decorative stickers hide while a menu is open and return when it closes.
- Artwork, colors, framing, entry points and supported client builds are unchanged. Mobile task conflicts still need a post-fix multiwindow check; see [validation](docs/en/validation.md).

## Historical 2.8.0 — Updated client compatibility

- Targets Codex 26.1023.51421 / Windows package 26.1023.6621.0; that release used loader 1.3.0.
- Keeps the six visuals, task multiwindow support, dynamic Chat readers, composer clipping, image previews, bilingual menus and installation guards from 2.7.0.
- Restores alignment of home greetings, mode controls and the box Bocchi sticker, clears the opaque footer beside the composer, and fixes right-shifted Chat tables. Wallpaper colors, framing and gradients remain unchanged. Mac runtime work remains separate.
- See [validation](docs/en/validation.md) for checks and native acceptance limits. Use 2.7.0 for the previous client.

## 2.7.0 · Updated Windows adapter

- Local tasks opened in a new window now load the theme automatically. Each window keeps its current choice; new windows use the last successfully saved wallpaper. Pause and Resume apply to all managed windows.

- Targets Codex 26.1021.31345 / package 26.1021.3705.0. Theme 2.7.0; loader 1.3.0.
- Updates Chat reader detection while preserving all six wallpapers and existing visual and lifecycle safeguards.
- Fixes corrupted Unicode shortcut arguments under an English ANSI code page; verifies saved links against the original values.
- Separates app discovery, manifest, architecture and version errors without changing the ordinary client.
- Setup verifies the release manifest before clearing download markers only from listed scripts. System execution policy is unchanged. Experimental macOS support is not included.

## 2.6.2 · Recovery and installation ownership fixes

- Includes r3 generation cancellation and bounded animation-frame waits; retired work cannot replace a successor installation.
- Distinguishes transient transport failures from identity/configuration errors. Continuous recovery is bounded to 60 seconds; Pause/Stop is checked every 250 ms during backoff.
- Rejects foreign state paths in copied installation records; strengthens configuration checks and process identity guards.
- Adds installation, recovery and process-identity regression coverage. Artwork and supported client versions are unchanged.
- Theme 2.6.2; loader 1.2.2. Windows x64, Codex 26.1016.51333 / package 26.1016.6573.0.
- Native repeated-start and real disconnect recovery remain unverified; see validation notes.

## 2.6.1 · Desktop shortcut and image-preview fixes

- Setup now verifies and backs up the legacy Chinese desktop shortcut, then replaces it with Bocchi Codex Theme. This prevents an old theme from launching after you exit. Unrecognized shortcuts with the same name are left untouched.
- Keeps the wallpaper when Chat replaces its composer for image editing, including opening and closing transitions.
- Rounds the separate page header when the sidebar is collapsed.
- Uses the original icon from the verified local Codex installation, with a local copy, instead of the PowerShell icon. The app icon is not redistributed in the release.
- Preserves all six wallpapers, colors, gradients, framing and the two original screenshots. The STARRY glow stays off.
- Compatibility is unchanged: Windows x64, Codex 26.1016.51333 / package 26.1016.6573.0. Theme 2.6.1; loader 1.2.1. Version checks remain enabled.

## Updated Codex support

Supports the new Codex page layout and includes sidebar/panel rendering improvements and clearer readiness diagnostics. Artwork and appearance remain unchanged. For Codex 26.1013.40934, use [2.5.1](https://github.com/Eltamako/bocchi-codex-theme/releases/tag/v2.5.1). [Full changelog](CHANGELOG.md)

## What’s new in 2.5

- Chinese and English share one package, with translated setup messages, STARRY menus and helpful error explanations.
- Bocchi in Orbit returns to its dark gray-purple base and sits slightly lower, with the artwork and environment aligned together.
- Dark appearance is applied automatically and restored when paused; sign-in and page-readiness delays get clearer guidance too.
- Wallpaper memory, reading overlays, message clipping above the composer and sidebar-transition fixes are retained.

## Choose your language

By default, the Windows tools follow the system language and STARRY follows the client’s page language where available. Run **Language.cmd** to choose Automatic, 简体中文 or English. This changes only the theme’s text, not Windows or the official client’s language.

| Action | English entry | Chinese entry |
| --- | --- | --- |
| Set up the theme and desktop shortcut | Install.cmd | 01-安装.cmd |
| Open the theme window | Start.cmd | 02-启动主题.cmd |
| Hide the theme without closing the window | Pause.cmd | 03-暂停主题.cmd |
| Bring the theme back | Resume.cmd | 04-恢复主题.cmd |
| Return to the ordinary client | Restore.cmd | 05-恢复原界面.cmd |
| Choose the theme language | Language.cmd | 06-语言设置.cmd |

## Six wallpapers

Shimokitazawa Nights · Four Colors, Four Portraits · After the Show · Backstage · Bocchi in Orbit · Winter Lights · Headphone Harmony.

[See all six original images](README.md#六款壁纸). In the app, framing and reading overlays adapt to your window size, Chat / Work mode and panel space. STARRY remembers your selection across modes and restarts.

## Updates, compatibility and feedback

Extract each new release into a separate folder and keep the old one for rollback. You can carry over the wallpaper choice and select your language again in the new version. Don’t copy old runtime state or the entire sign-in profile. [Upgrade and rollback guide](docs/en/upgrade-restore.md)

This release uses Windows PowerShell 5.1 and bundled Node.js v24.19.0. The loader uses a local-only debugging connection and a dedicated client profile. It does not patch the official application, change your system proxy or replace the ordinary client’s appearance settings. Client updates need a matching adapter. [How it works](docs/en/how-it-works.md) · [Validation and limits](docs/en/validation.md)

If something goes wrong, you’re welcome to [open an issue](https://github.com/Eltamako/bocchi-codex-theme/issues) in Chinese or English. The theme version, client version, steps to reproduce and a screenshot with personal details removed are helpful. Please don’t upload your whole local data folder.

## Credits and licensing

The program code uses the [MIT license](LICENSE). Thanks to [Codex Dynamic Skin](https://github.com/CCDawn/Codex-Dynamic-Skin) for the underlying Windows loading work. [Third-party details](docs/en/assets.md#third-party-code)

Artwork and character assets are **not** covered by the code’s MIT license. Please read the [artwork and permissions notes](docs/en/assets.md) before reusing them. This is an unofficial fan project, not affiliated with OpenAI or the official Bocchi the Rock! rights holders.

Original image references: the official Bocchi the Rock! anime account [@BTR_anime on X](https://x.com/BTR_anime), as identified by the reference provider. Wallpapers include AI expansion and later editing. Image and character rights remain with their respective holders.

[Changelog](CHANGELOG.md) · [Development and packaging](docs/en/development.md)


2.6.2 startup tip: after choosing Exit from the tray, open the theme shortcut directly. The launcher waits for exit to complete, and repeated clicks wait for the operation already in progress. Extract upgrades into a separate folder and keep the old package for rollback.

Thanks to greppro for the Mac adaptation, packaging boundaries and test work. See the [contributor notes](THIRD_PARTY_NOTICES.md). Mac support continues as a separate experimental effort.
