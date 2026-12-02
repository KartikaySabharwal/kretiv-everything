# Lead exports and preview links, dashboard 35

2 December 2026. User-requested app features continuing the authorized main web
and Android workflow. Stored prospect records and commercial rules are unchanged.

## All-lead export

Leads has an Export button with Excel (.xlsx) and CSV choices. Each saved contact
is a row, including every stage and page regardless of filters. Deleted/trash
contacts are excluded. The 29 research/import columns are joined by IDs, team
assignment, next action/note, follow-up/meeting times, timestamps and original
country text. Excel stores raw text cells and includes a Field guide. CSV uses
UTF-8/BOM and quotes commas, quotes and multiline values. CSV prefixes formula-like
and zero-leading numeric text with an apostrophe; this includes plus-prefixed
phone numbers. Excel retains exact raw text. ISO-labelled dates retain their
saved representation. Export is local and does not upload or change records.

## Preview Website and LinkedIn buttons

Valid saved Website and LinkedIn links appear beside Call, Log call / update and
Edit / schedule on the collapsed card. Agency LinkedIn is preferred; a personal
profile is labelled Contact LinkedIn. Missing links are omitted. Shared company
links work when switching contacts. The existing native browser bridge or a
separate noopener/noreferrer browser tab opens the validated link. No call, stage
change or record write is invented by link opening.

## Checks and delivery

54 repository checks passed. Browser tests exported 403 synthetic contacts with
filters/pagination active and verified every editable field, text phones and
leading zeros, formula-like notes, dates, Unicode/CSV escaping, empty/error states,
native bridge and real browser downloads, and no record writes. Preview checks
covered website-only, LinkedIn-only, both, personal fallback, inherited company
links, unsafe URL rejection and browser/native routing. Contact grouping/history,
filter and Excel import regressions passed. Layout checks covered 320, 390 and
1440 pixels. The PC patch verified unchanged data and saved credentials.

Dashboard 35 uses the existing v3.2/build 23 APK. The first export-only commit was
4b08a25; preview links were added before activation, so the combined final archive
is the only activated dashboard 35. Final live checks are in the release receipt.
Physical phone save-picker/browser behavior and signed-in live UI inspection are
unverified; local fixtures and live signed-byte checks are separate evidence.

- Update notes: outputs/Kretiv_Dashboard_35_Update.txt
- Safe PC patch: outputs/Kretiv_Lead_Export_Update_35.zip
- Editable modules/tests: outputs/Kretiv_Lead_35_Editable_Sources.zip
- App source/build workspace: apps/document-studio/work/
- Main app: https://app.kretiv.xyz
- Owner downloads: https://private.kretiv.xyz

Final main commit 7adf2dba617a48d15e58fa0a1c05ec38bf28050d completed both Cloudflare builds. Dashboard 35 live manifest/ZIP matched the local signed bundle. The actual shipping Android downloader passed HTTPS, certificate/signature, checksum and file-allowlist checks. Receipt: outputs/Kretiv_Dashboard_35_Release_Receipt.json.
