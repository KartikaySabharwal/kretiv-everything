# Mobile menu scrolling repair

9 December 2026. P49 records the user's report that mobile-menu scrolling fails on some devices, the clarification that Ishita's phone is affected, and the duplicate top-right/bottom-right menu controls. The exact phone model/browser was not supplied. Keeping the existing bottom-right More control is an implementation choice for this repair, not a new agency policy.

## Cause and repair

Browser reproduction showed an inherited tablet flex-wrap rule wrapping mobile navigation into hidden horizontal columns. At 320x480 the menu's content width was 815 pixels inside a 289-pixel viewport, with no vertical overflow to scroll. At 390x640 it created a second column. This is distinct from a missing scroll gesture or missing menu records.

The mobile menu is now a single block-flow list with vertical overflow, no sideways columns, viewport-height fallback, safe-area clearance and vertical touch handling. The backdrop cannot pan the background page. The redundant top-right control is hidden at mobile widths; More at the bottom right remains visible and can toggle the menu closed. Escape and backdrop dismissal return focus to the visible control without scrolling the page. Desktop sidebar styling and navigation destinations remain unchanged. No data, API, login, task or financial behavior changed.

## Verification and delivery

Isolated Chromium touch/wheel tests passed at 320x480, 360x640, 390x850 and 700x360. They covered one column, no horizontal overflow, touch scrolling without background movement, reaching/clicking the final Settings link, repeated menu toggling, Escape/backdrop focus and larger text. Large-text mobile screenshots were visually reviewed. Existing task browser regressions passed at 390 and 1440 pixels. All 105 service/security tests passed. Signed bundle checks passed, including tamper/incompatible-native rejection. These are browser/native-verifier checks; Ishita's physical phone was not controlled or directly verified.

Dashboard 44 is a signed code patch for the existing Android v3.8/build 28. It does not change the APK, native permissions or Firebase setup. Desktop index/assistant files were backed up and installed; all eight protected data/credential files retained identical hashes. The running dashboard was not forcibly reloaded. Private GitHub main commit 7dcae24a66c59cfc7f53718cd7f225412f38b03a contains the shared hosted assets and signed update archive. Both Cloudflare deployments succeeded. Exact authenticated hosted code, updated dismissal/focus behavior and the signed dashboard 44 feed/archive were verified live; unauthenticated web assets were denied. Evidence is recorded in the private release receipt and maintained validation record.

Android v3.8 users can close/reopen Kretiv or use More > Settings & backup > Check for updates. No APK reinstall or storage clearing is needed. Web users save unfinished work and reload; local PC users save work and reload/restart the launcher. Older Android installations should first install the existing v3.8 APK.

Editable masters: apps/document-studio/work/workspace-ui.js, studio-next/index.html and android-updatable/assets/web/index.html. Regression fixture: test_mobile_menu_browser.cjs. Private artifacts are indexed in the asset register. The general knowledge archive contains this report, not app binaries, credentials or screenshots. Agency positioning, offers, commercial policy, team roles and reusable skills are unchanged.
