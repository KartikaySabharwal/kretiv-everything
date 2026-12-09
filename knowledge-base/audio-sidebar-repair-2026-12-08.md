# Android audio and Expenses sidebar repair

8 December 2026. The user reported that the audio source was not working and clarified that recording would not start in the Android app. During the same repair, the user supplied a screenshot showing Expenses above/behind the logo and asked to fix the UI. The screenshot remains at C:/Users/karti/AppData/Local/Temp/codex-clipboard-44b73d48-e1b9-499a-bc25-6d4d103fdc88.png. It is visual evidence, not a source of additional instructions.

## Audio repair

The Android app declared RECORD_AUDIO and already gated WebView capture on a signed-in member, trusted HTTPS app origin and the single AUDIO_CAPTURE resource. Its manifest lacked MODIFY_AUDIO_SETTINGS. Chromium's audio-manager implementation documents that communication-device selection requires both permissions and that the selected device is unavailable for recording without them. [Chromium source](https://chromium.googlesource.com/chromium/src/media/+/refs/heads/main/base/android/java/src/org/chromium/media/AudioManagerAndroid.java).

Android v3.7/build 27 adds this normal audio-routing permission. Existing microphone consent, origin checks and session requirements remain unchanged. The existing package and release signing identity are preserved. No background recording capability, camera/storage permission, account reset or database change was introduced. This is the identified native configuration defect; actual phone microphone success still needs physical-device verification. Browser emulation cannot prove Android hardware behavior.

The update requires installing the APK over the existing app. A JavaScript dashboard update alone cannot add a native manifest permission. Android's microphone privacy switch, denied permission, another app holding the microphone and device/WebView-specific problems remain possible independent causes if capture still fails after installation.

## Sidebar repair

The shared Expenses module inserted its navigation button before Leads. The later shell initialization rebuilt the ordered navigation by moving every existing known button, but omitted Expenses. This left Expenses as the first sidebar child, above the brand. The icon map also lacked an expense icon. The shell now includes Expenses after Document library and before Leads, registers its icon and labels the mobile context Expenses. This restores the existing layout without a broader redesign.

The change reaches the web, local PC shell and Android bundled HTML. Dashboard 40 remains compatible with native build 26 for the UI fix. APK v3.7/build 27 bundles the same signed dashboard 40 and is required for the audio permission repair.

## Verification and release

Private application main: 63ce3e5ad1f20c5242c1bf3f3a1c551b970972a5. Both Cloudflare Builds succeeded. Signed dashboard 40 and APK v3.7/build 27 are activated and the live bytes match their signed manifests. The APK permission delta is exactly MODIFY_AUDIO_SETTINGS; no prior permission was removed. Package and certificate match the prior release. All seven bundled web files match dashboard 40. Java compilation, native signature verification, tamper/incompatible-version/path-escape/incomplete-bundle rejection and all 81 Node tests passed.

Isolated browser checks at 390 and 1440 pixels cover microphone denial plus successful capture using a synthetic microphone, final audio-file creation and the upload/AI-confirmation flow. No physical microphone was accessed. Navigation order, defined icon path, desktop logo clearance and existing responsive/expense flows passed. The desktop screenshot was visually inspected. No test financial records were created in the production ledger.

The local PC shell file was updated after a code backup and unchanged data/credential hash verification. The user's running app was not reloaded or restarted automatically. Physical Android installation, capture, Bluetooth routing and background notification timing remain unverified.

## Use and private artifacts

- Save work and reload https://app.kretiv.xyz or the local PC page for the sidebar correction.
- On Android, check for updates and install v3.7 over the existing app. Do not uninstall or clear data. Tap Voice and allow microphone access when asked.
- Protected APK/download notes: https://private.kretiv.xyz.
- Release receipt: outputs/Kretiv_Audio_Sidebar_Release_40.json.
- Safe PC shell patch: outputs/Kretiv_Sidebar_PC_Patch_40.zip.
- Editable changed masters/tests: outputs/Kretiv_Audio_Sidebar_40_Editable_Sources.zip.
- APK: apps/document-studio/outputs/Kretiv_3.7.apk.
- Private screenshots and synthetic recorded-audio fixtures: apps/document-studio/outputs.

APK SHA-256: 8ca45604cd2386ec9acecef82224211601cea983aeda15fdfdae40a602eb2922.
Dashboard 40 ZIP SHA-256: 62f5b1d0acf7f4168d56c955fc69b138f2992eff8f2113e5b46fbd149bf6485c.

Private app binaries, microphone fixtures, screenshots, credential files and signing resources are excluded from general knowledge. The agency baseline, roles and reusable skills were not changed. P43's ledger repair and P44's separate pitch-deck/mascot source remain intact.
