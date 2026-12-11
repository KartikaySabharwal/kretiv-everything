# Shared browser pilot

On 10 December 2026, the user approved building the proposed remote browser workflow after ruling out the WhatsApp API for this use. The desired result is one shared official WhatsApp Web session and separate persistent LinkedIn sessions for Kartikay, Vishal and Ishita, opened from the signed-in Kretiv dashboard or Android shortcut. LinkedIn's personal-account sharing rules still apply. No individual authorized a new login or shared a session during this work.

The pilot uses separate LinuxServer Chromium profiles, a Cloudflare Tunnel entry point and a signed Kretiv launch form. One operator holds each browser. The shared WhatsApp ACL includes all four named Kretiv members. LinkedIn pilots default to owner-only until profile owners explicitly authorize access on the host. The host strips app cookies before proxying the streaming service. The Android shortcut opens the system browser and may require an initial Kretiv login there.

Local checks passed for signed ticket expiry, replay rejection, authentic browser navigation and origin handling, profile access, WebSocket exchange, controller conflicts/release, fixture typing and layouts at 320, 390 and 1440 CSS pixels. The 106 app checks and four mobile menu checks passed. Tests used synthetic identities and a mock streaming endpoint. Linux image execution, live account pairing and sign-in, mobile data, real file transfers and restart persistence require the target VM. No hosting was purchased, no production files were published and no real accounts were connected. No account credentials or browser profiles are included in artifacts.

Private package: outputs/Kretiv_Shared_Browser_Pilot.zip. Editable pilot: apps/document-studio/work/shared-browser. App changes prepared in the existing private source checkout. The package README covers deployment and remaining acceptance checks.

## Private main publication

The user subsequently asked to push to main. The pilot and host source are published at [private commit e9b20ac](https://github.com/KartikaySabharwal/kretiv-private-downloads/commit/e9b20acbca980183c4fa64e47886a0682f2e033a). All 108 local repository and pilot checks passed. Both Cloudflare builds completed successfully. The authenticated workspace reports the pilot inactive, guests are redirected to sign-in, and the signed-in pilot route reports hosting unavailable. The shared browser host and live account checks remain pending. No Android release was requested.

## Visible setup status

After the user reported the missing entry, dashboard 48 made Shared browser visible in the web, PC and Android menu. The authenticated page shows Waiting for a browser host until the host is connected. Four mobile viewport tests, 108 regressions, preserved PC data hashes, both Cloudflare builds and exact signed dashboard 48 delivery passed. Native Android stays at v3.9. Private commit 18913300c8af95e19d9a201f695a92a03677e7a7. Actual host and account testing remain pending.
