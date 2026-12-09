# Android notification sound repair

9 December 2026. P52 records the user's report that Ishita's Android v3.8 receives team notifications without the supplied Kiyo sound. The user confirmed notification permission, sound mode, nonzero notification volume, Do Not Disturb off and the Kiyo alert 1-5 category. This is separate from the earlier missing-notification report. The user subsequently confirmed receipt; physical speaker output has not been observed by the agent.

## Investigation and repair

Read-only backend checks found a registered Ishita phone and accepted Firebase sends, with an older device receipt. These show registration/FCM acceptance and one display acknowledgement, not guaranteed sound. No real teammate alert was sent as a test. All five bundled WAVs contain audible PCM audio and their bytes are unchanged. Existing channels used android.resource sound links. Android's NotificationChannel documentation discourages these for persistent sounds because resource identifiers can change; channel sound settings are immutable after creation. This is an identified reliability defect, not a hardware reproduction of Ishita's exact failure.

Android v3.9/build 29 supplies stable content links through a read-only provider exposing exactly five fixed, public WAVs. It cannot expose records, documents, credentials or arbitrary paths. Fresh Kiyo categories replace the app's resource links, preserving old muted/custom-tone choices and category importance. A monotonic timer avoids incorrect quiet grouping after wall-clock changes. The original signing identity and all five sound payloads are retained; there are no new Android permissions. Saved app login, records, reminder schedules and API connections are unchanged.

Dashboard 47 adds Notification sounds near the top of Android Settings & backup: configuration status, Test notification sound and Open sound settings. The test posts a local notification on that phone only. It does not send a team message or claim that sound was heard. Android v3.8 receives an APK-upgrade prompt instead; a dashboard-only update cannot repair native channels. Browser/PC users get no Android-only controls. System mute, volume, DND and custom notification choices continue to apply.

## Checks and delivery

The release build, 106 service/release tests, Java URI/read-only/monotonic-clock checks, signed bundle and APK verification passed. Isolated browser tests cover 390/1440 widths, permission/mute/volume/file states, old-native fallback, no team sends and no overflow. Mobile menu scrolling still passes at 320x480, 360x640, 390x850 and 700x360. The panel was visually reviewed. The packaged APK contains the exact signed dashboard 47 and five original WAV payloads. Eight protected PC data/credential hashes matched after a versioned code backup/install.

Private main 9615e52833241836203f6c3367c74b6e2d9b1b62, both Cloudflare deployments, exact private web code, signed dashboard 47 and native v3.9/build 29 manifests/archives are verified live. Unauthorized update access remains refused. Detailed verification is in the private release receipt. Physical installation, real speaker playback and closed-app sound remain user-device checks. Install v3.9 over the existing app, keep storage, open once and use More > Settings & backup > Notification sounds > Test notification sound.

## Sources and artifacts

Native masters: apps/document-studio/work/android-updatable/src/xyz/kretiv/studio/SoundAlerts.java, NotificationSoundProvider.java, KiyoSoundContract.java and MainActivity.java. Shared UI: notification-sounds-ui.js. Tests: update-feed/TestKiyoSounds.java and test_notification_sounds_browser.cjs. Private APK: apps/document-studio/outputs/Kretiv_3.9.apk. Patch/source archives and release receipt: outputs/Kretiv_Notification_Sound_PC_Patch_47.zip, Kretiv_Notification_Sound_Editable_Sources_47.zip and Kretiv_Notification_Sound_Release_47.json. Private diagnostic: outputs/Kretiv_Ishita_Notification_Diagnostics.json. These payloads, private records, credentials and screenshots are excluded from this source-only knowledge bundle.

Official reference: https://developer.android.com/reference/android/app/NotificationChannel#setSound(android.net.Uri,%20android.media.AudioAttributes)

P50's separate alert-history cleanup remains unexecuted. No agency baseline, role, commercial policy or reusable skill changed.
