# Windows theme validation

## 2.22.1

- Reproduced the previous failure with PowerShell 5.1 and 7 on 26.1215.40051 / 26.1215.4371.0. Checked the corrected main app selection and installation.
- Fixtures cover entry order, missing and duplicate IDs, the standalone helper and a shared desktop host. Cold start, live Skydive coexistence and phone handoff remain unverified.

## 2.22.0

- Checked Codex 26.1215.22330, Windows x64 package 26.1215.2850.0, native control positions, project frames, Chat, Work, sidebar, header and preview structure.
- Browser tests resize the header controls and composer toolbar independently at a fixed window size. They check STARRY clearance and transcript clipping, along with project switching, image previews and cleanup on pause.
- Installation and startup logic were checked in isolated copies. Native cold start and phone handoff remain unverified.

## 2.21.0

- Checked Codex 26.1212.21740, Windows x64 package 26.1212.2500.0, native controls, project frame, composer and preview structure.
- Browser fixtures cover the updated sidebar toggle, Work request cards, corner radius, footer gradient and cleanup on pause. Existing tests cover project switching and multiple windows.
- Installation and startup logic were checked in isolated copies. Native cold start and phone handoff remain unverified.

## 2.20.0

- Verified Codex 26.1209.41427 and Windows x64 package 26.1209.5187.0. Inspected shared project frames, transcripts, composer, preview, toolbar and edge paint.
- Browser fixtures check that switching cached project conversations retains the wallpaper and moves the reading area and input styling to the visible conversation.
- Checked native controls in a standard window and tested installer and startup logic in isolated copies. Cold start, the original project and phone handoff still need live testing.

## 2.19.0

- Inspected the Codex 26.1209.22210 UI archive and Windows x64 package 26.1209.2770.0. Measured toolbar buttons and the composer in the running Work window.
- Browser fixtures cover the mode switch, adjacent controls, rich-text input, tab placement and nested footer. Installer and launcher checks use isolated copies.
- Replayed the local project structure with the side pane open and closed. All 76 browser fixtures passed. The wallpaper and STARRY loaded in an existing Work window.
- The original project, cold start, attachment submission, sidebar performance and phone handoff remain separate live checks.

## 2.18.1

- Inspected the Work composer in the affected local window. Regression fixtures reproduce the original startup failure and cover the conversation, project home, and an unrelated rich-text field.
- Verified loading in the same native Work window through the existing theme process. Cold start and phone handoff are separate scenarios.

## 2.18.0

- Verified installed Codex 26.1201.41126 and Windows x64 package 26.1201.5006.0. Inspected the active page, home mode switch, Work transcript and footer, image preview, and top paint in the client archives.
- Passed 64 page fixtures covering all six wallpapers, Chat and Work, corner radii, seams, image previews, resizing and cleanup.
- The extracted Windows ZIP passed preflight, an isolated installation, 61 Node tests, and ten regression suites each under Windows PowerShell 5.1 and PowerShell 7.
- Native cold start, live window performance, and phone task handoff still need live checks. Download-origin marks were simulated in a test copy.

## 2.17.0

- Verified the installed Codex 26.1123.101703 and Windows x64 package 26.1123.13983.0. Inspected the page, composer, edge-paint and preview contracts in the separate `webview.asar`.
- Passed 62 page fixtures covering the native titlebar switch, Work footer, six wallpapers, Chat and Work, image previews, resizing and cleanup.
- The final ZIP passed installation checks, an isolated installation, 61 runtime tests and ten suites each under Windows PowerShell 5.1 and PowerShell 7.
- Native cold start, live window performance and phone task handoff remain separate checks.

## 2.16.2

- Windows x64 with the installed Codex 26.1120.50957 / package 26.1120.6357.0.
- Ten suites ran under each of Windows PowerShell 5.1 and PowerShell 7. Added cases for a 22-second exit, a reopened window, and a process that exits during its final inspection.
- The unpacked Windows ZIP passed installation and 61 runtime regressions. The source ZIP passed 60 page fixtures covering the six wallpapers, Chat and Work, seams, and image previews.
- Native desktop cold start, mobile task handoff, and live window performance require native acceptance.

## 2.16.1

- The maintainer confirmed Work home in the running desktop client with the renderer fix. A Work conversation also reported a ready wallpaper and picker.
- All 60 public page fixtures passed, including Work home, project home, task composer remounts, Chat/Work mode switching, image previews, and edge seams.
- The final ZIP passed 61 runtime regressions, the installation self-check, and an isolated installation. A fresh desktop shortcut cold start remains a separate check.

## 2.16.0

- Windows x64, Codex 26.1120.50957 / package 26.1120.6357.0, loader 1.3.1.
- Checked the installed build’s main area, Chat reader, Work footer, native top fade and image viewer.
- Page fixtures cover all six wallpapers, header and footer seams, composer growth, image previews and restoration. Startup regression tests cover delayed page readiness, tray exit and repeat clicks. The final ZIP also passed its installation check and an isolated installation.
- The completed checks cover the package, browser fixtures and isolated installation. A native cold start remains a separate check.

## 2.15.1

- Same Windows x64 compatibility: Codex 26.1117.41037 / package 26.1117.4957.0, loader 1.3.1.
- The maintainer confirmed the corrected appearance in the running 2.15.0 hotfix. Native theme status confirmed that the main header fade and both docked-footer pseudo-element backgrounds were handled without restarting the client.
- All 60 public-theme fixtures (including baseline comparisons) passed, covering the six wallpapers, Chat/Work, image previews, composer growth, edge seams, unrelated panels, and restoration.
- The final 2.15.1 ZIP passed 61 unpacked-package checks, installation CheckOnly, and an isolated fresh installation. Native hot-reload acceptance is distinct from a new desktop cold start.

## 2.15.0

- Windows x64, Codex 26.1117.41037 / package 26.1117.4957.0, loader 1.3.1.
- The 34 current page markers, eight structural relationships, and the checked native styles remain compatible. The 2.14.0 sticky header, rounded corners, and restoration are retained.
- All 51 public-theme browser fixtures passed, covering the six wallpapers, Chat and Work, image previews, home layout, and the composer.
- Ten suites passed under each of Windows PowerShell 5.1 and 7, including tray-exit recovery, delayed first-page readiness, repeated clicks, shortcuts and simulated download markers.
- The unpacked candidate passed 61 Node.js checks, the installation check, and an isolated fresh installation. The local upgrade preserved the desktop entry and wallpaper selection.
- A native desktop cold start has not yet been verified. Automated regression tests cover the specific delayed first-page, repeated-click, and tray-exit scenarios.

## 2.14.0

- Windows x64, Codex 26.1117.31558 / package 26.1117.3838.0, loader 1.3.1.
- The new build retains 33 relevant page markers and 7 structural relationships. Eight relevant native style groups remain unchanged. The old top fade was replaced by sticky-header paint; its adapted background, native corners and restoration are covered by the new fixture.
- All 51 public-theme browser fixtures passed, covering the six wallpapers, Chat and Work, image previews, home layout, and the composer.
- Ten suites passed under each of Windows PowerShell 5.1 and 7, including tray-exit recovery, delayed first-page readiness, repeated clicks, shortcuts and simulated download markers.
- The unpacked candidate passed 61 Node.js checks, the installation check, and an isolated fresh installation. The local upgrade preserved the desktop entry and wallpaper selection.
- A native desktop cold start has not yet been verified. Automated regression tests cover the specific delayed first-page, repeated-click, and tray-exit scenarios.

## 2.13.0

- Windows x64, Codex 26.1111.71704 / package 26.1111.9664.0, loader 1.3.1.
- The new build retains 34 relevant page markers and 7 structural relationships. All nine relevant native style groups match the previous build.
- All 50 public-theme browser fixtures passed, covering the six wallpapers, Chat and Work, image previews, home layout, and the composer.
- Ten suites passed under each of Windows PowerShell 5.1 and 7, including tray-exit recovery, delayed first-page readiness, repeated clicks, shortcuts and simulated download markers.
- The unpacked candidate passed 61 Node.js checks, the installation check, and an isolated fresh installation. The local upgrade preserved the desktop entry and wallpaper selection.
- The maintainer confirmed that the theme works in local use. Automated regression tests cover the specific delayed first-page, repeated-click, and tray-exit scenarios.

## 2.12.0

- Windows x64, Codex 26.1111.21308 / package 26.1111.2228.0, loader 1.3.1.
- The new build retains 34 relevant page markers and 7 structural relationships. The browser fixtures cover the updated window corners and composer styling.
- All 50 public-theme browser fixtures passed, covering the six wallpapers, Chat and Work, image previews, home layout, and the composer.
- Ten suites passed under each of Windows PowerShell 5.1 and 7, including tray-exit recovery, delayed first-page readiness, repeated clicks, shortcuts and simulated download markers.
- The unpacked candidate passed all 61 Node.js checks and the read-only installation check. The local upgrade preserved the existing shortcut and wallpaper selection.
- Cold-start coverage comes from automated tests. Native wallpaper loading from the desktop shortcut has not been recorded for this build.

## 2.11.0

- Windows x64, Codex 26.1103.60933 / package 26.1103.7773.0, loader 1.3.1.
- The new build retains 34 relevant page markers and 7 structural relationships. All 9 relevant native style groups match.
- All 50 public-theme browser fixtures passed, covering the six wallpapers, Chat and Work, image previews, home layout, and the composer.
- Ten suites passed under each of Windows PowerShell 5.1 and 7, including tray-exit recovery, delayed first-page readiness, repeated clicks, shortcuts and simulated download markers.
- The first desktop shortcut launch succeeded and loaded Winter Lights in Work. All 61 Node.js regressions and a fresh installation passed from the unpacked candidate.
- Native checks covered one Windows window on first launch. The full two-window lifecycle, mobile, the real browser download chain, and native Mac scenarios were not retested.

## Historical results for 2.10.0

Target: Codex 26.1103.31037 / package 26.1103.3517.0, Windows x64; theme 2.10.0, loader 1.3.1.

### Current checks

- Official bundle: 34 page/style markers and 7 structural relationships inspected; 9 native style groups match the previous build.
- Simulated pages: 50 checks passed, covering six wallpapers, Chat/Work, image previews, footer, tables, home layout and menu restoration.
- Windows PowerShell 5.1/7: 10 suites passed on each; RemoteSigned is process-scoped for tests only.
- Startup, identity and multiwindow runtime files retain their previous hashes. The renderer only changes its exact version gate; artwork and rendering algorithms are unchanged.
- The Windows PowerShell 5.1 desktop launch recorded success. Winter Lights, the reading area and composer loaded in the new client, and the user confirmed successful startup.
- All 61 Node regressions passed from the unpacked candidate ZIP, with no skips; installation CheckOnly passed. Windows package checks passed, including rejection of 12 mixed-platform manifests. The formal package only updates documentation, the CI name and adapter release status; runtime behavior matches the accepted candidate.
- A full two-window lifecycle, mobile end-to-end behavior and a real browser download chain have not been rechecked on this new client. No native Mac acceptance was performed.

## Historical evidence: 2.9.0 and earlier

[简体中文](../验证记录.md)

Windows x64, Codex 26.1029.61003 / package 26.1029.7803.0, loader 1.3.1.

- On Windows, the first desktop shortcut launch after a tray exit loaded Winter Lights in Work. The shortcut also brought an existing themed window back into view.
- All 61 Node regressions passed from the unpacked package. Simulated pages covered the six wallpapers, Chat and Work, image previews and the composer footer. Startup tests covered a disappearing process and a delayed first page.

## Earlier results · 2.8.1

Target: Windows x64, Codex **26.1023.51421 / package 26.1023.6621.0**, theme **2.8.1**, loader **1.3.1**. Updated October 30, 2026.

## Automated checks for this update

- **60/60 Node regressions passed with no skips**, rerun from the final release working copy, including the junction test. Coverage includes briefly missing startup/control files, Windows delete-pending errors, bounded retries, and immediate rejection of malformed data or other errors. Identity, port and installation ownership checks remain in place.
- Windows PowerShell **5.1 and 7** each passed **36 startup**, **31 duplicate-start** and **9 instance-guard** cases. Coverage includes verified-window reuse, minimized-window restoration, no extra launch after a denied focus request, reopened-window identity/readiness checks, queued-start activation and rejection of another independent main instance. Minimized-window checks use mocked handles rather than live minimized windows.
- **48/48 renderer simulations passed**. The Codex home box sticker now anchors to `ctx.composerColumn.top`, allowing room for the toolbar while preserving the native Codex icon. Coverage includes global/project home, toolbar growth and pause cleanup. New fixtures reproduced hidden or obstructed stickers with the previous positioning code.
- Low home layouts move up by at most **96 CSS pixels**, reduced to fit available space. Centered homes and conversations stay put. Four viewport cases check spacing, repeated-refresh stability and restoration before conversation clipping is measured.
- Opening and closing native menus in the same viewport leaves the heading, composer and toolbar coordinates unchanged. Stickers hide temporarily and return as before, with unchanged artwork bounds. This latest fix passed simulations; native home visual acceptance remains pending.
- Artwork, CSS, colors and character framing are unchanged. Runtime-file hashes link unchanged files to earlier evidence. Source tests do not replace final-ZIP manifest, extraction and installation checks; artifact identities and package checks are recorded separately.

## Native checks for this update

Pause and Resume were exercised with two existing themed windows on the 2.8.1 installation. Both confirmed loading again without replacing the client or loader. Composer and artwork bounds in the current conversations, saved selection, language and desktop shortcut were retained. This is evidence for recovery within an existing session, not a fresh final-ZIP cold start or native acceptance of the latest home-menu fix.

## Mobile conflict and remaining native checks

A limited log review found two independent Desktop main instances running concurrently in the past, alongside an official active-writer conflict. That differs from multiple task windows within one client. The evidence does not establish that it explains every mobile conflict.

This update removes the exception that allowed a second independent client while a themed owner already existed. Windows within one main process remain supported. It does not edit official task locks or force any client to exit.

Not completed in this round: a fresh desktop cold start and minimized-window restoration from the final ZIP; mobile Remote access with multiple task windows in one main process; final native Codex home visuals; the complete real-browser-download-to-first-install path; a fresh English Windows environment; and native Mac acceptance. Whether all mobile conflicts are resolved still needs that targeted check. Remote CI must be verified against the release commit; local tests are not presented as remote CI results.

The historical 2.8.0 results below apply only as evidence for unchanged parts.

---

# Historical 2.8.0 validation

[简体中文](../验证记录.md)

Target: Windows x64, Codex **26.1023.51421 / package 26.1023.6621.0**, theme **2.8.0**, loader **1.3.0**. Updated October 29, 2026.

## Automated checks and independent review

- Registered metadata, the manifest, owl-app.ini and archived package.json agree. Work continues from the October 28 candidate with its home, footer and table fixes.
- Reviewed actual official structures for Chat, Work, home controls, DIL tables, image viewers, sidebars and window routes. Six shared CSS assets are identical. Native testing subsequently exposed a missed footer fade outside the composer host; its exact lookup scope has now been corrected.
- **52/52 Node regressions passed without skips**, including multiwindow recovery, independent heartbeats, shared selection transactions, dynamic Chat, asset fallback, identity and platform boundaries.
- **47/47 headless checks passed** for six wallpapers, Chat/Work, home alignment/stickers, table scrolling, reader clipping, preview portals, request/submission states, cleanup and baseline comparisons. Two added cases reproduce sibling footer paint, composer growth, unrelated gradients and native-style restoration. Home fixtures cover 800, 1280 and 1920 pixel widths.
- Five relevant suites passed under each of PowerShell 5.1 and 7: discovery, Unicode shortcuts, startup, readiness and duplicate starts. System execution policy was unchanged.

## Native Windows checks

- Installed through the original entry from the complete ZIP. The user exited via the tray and successfully opened the desktop shortcut; logs confirm PowerShell 5.1, the expected build and a verified themed process.
- Six Work wallpaper choices, persistence, bilingual menus, both sidebars, rounded clipping, no STARRY halo and reader clipping passed. Chat/Work home headings, mode controls and the box sticker aligned correctly.
- A new task window loaded its wallpaper and saved a choice; closing it left the main window healthy. Existing behavior is retained: windows render independently and share the last successfully saved preference.
- The real Chat generated-image viewer retained its backdrop through opening, reopening and dismissal; all 656 sampled frames kept it. Rapid consecutive close-button automation did not always dismiss the viewer; Escape closed it successfully. Viewer code was not changed on that basis.
- Work image attachments were checked in the side panel. Every kind of Work generated-image fullscreen preview was not repeated this time.
- The horizontal seam above the composer was reproduced and removed by handling the missed empty native paint node. Pause, resume and starting the already-running theme passed without replacing the browser or loader. The original wallpaper and conversation were restored.

## Changes and limits

Compared with the repaired October 28 candidate, the only shared-core change is the renderer footer-paint lookup. CSS, runtime, launch scripts, artwork, dimming strength and framing are unchanged. No public interfaces or configuration fields were added. Mac development remains separate and PR #2 was not modified.

Packages use the same source manifest, with CRC, path, platform-boundary and hash checks. Extracted-package regressions and installation checks are recorded against the final artifacts. Earlier packages and installations are retained.

No new test messages were sent, active tasks were not terminated, and crash-exit behavior was not retested. Every attachment/request-card combination was not repeated. Real browser downloads, a fresh English Windows system, native Mac acceptance and remote CI remain untested. Older native results are historical evidence only for unchanged files. The two approved public screenshots are unchanged.
