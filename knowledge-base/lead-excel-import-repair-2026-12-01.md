# Prospect workbook import repair

1 December 2026. User-reported failure and verified application repair.

## Evidence and root causes

The user supplied a screenshot of the India worksheet preview showing 11 rows,
zero ready, and “Choose a valid priority” for each lead. The local original
Kretiv White-Label Agency Prospects.xlsx uses “1. Prioritize”, “2. Qualify” and
“3. Watch”; dashboard 29 accepted only High, Medium and Low. A second defect
affected the same workbook: its data starts at B5. Converting the sheet into
arrays omitted the empty leading column, but hyperlink lookup still used column
A as the origin, losing the actual LinkedIn/website targets. The preview also
contained garbled separator characters from an earlier source encoding edit.

The earlier P17 checks passed synthetic workbooks but did not cover this real
workbook's ranked priorities and B5 layout. This limits the previous general
compatibility claim. The user asked to resolve the application problem; this
does not authorize importing the workbook's leads without review.

## Repair

Dashboard 30 maps 1. Prioritize to High, 2. Qualify to Medium, and 3. Watch to
Low. It reads an explicit A1-origin range so blank leading rows and columns do
not misalign cells. Embedded person/company/social links are retained; source
and evidence cells retain their descriptive text plus public hyperlink URLs.
The column review explains the priority mapping. Preview separators use plain
text. Existing validation, row approval, duplicate checks, atomic save and
private sync behavior remain in place.

## Verified outcome

Locally parsed all six worksheets of the existing original workbook: India 11,
Dubai 7, UK 6, USA 6, Australia 4 and Europe 4. All 38 rows were valid in an empty
isolated workspace, and all 235 mapped public hyperlinks were preserved. The
workbook SHA-256 remained unchanged. No leads were saved to production. A real
workspace may skip duplicates based on its current data.

All 33 repository checks passed, including a regression using blank leading rows
and columns, all three ranked priorities and embedded source/profile hyperlinks.
Browser upload/preview, selection, persistence, duplicate validation, rollback,
template and narrow/wide layout checks passed with synthetic records. Signature,
hash and rejection checks passed. Both main Cloudflare builds succeeded, and
the shipping Android downloader fetched and verified live dashboard 30.

The PC code patch was installed with a code backup and unchanged workspace and
saved-credential hashes. Native APK v3.2/build 23 is unchanged. The physical
phone import was not inspected. Close the import dialog, save unfinished work,
refresh web/PC and select the same workbook again. On Android apply dashboard
30, reopen and select it again. Importing remains the user's reviewed action.

Private locators, excluded from the knowledge bundle:

- Original workbook: `C:/Users/karti/OneDrive/Documents/ChatGPT/Kretiv Backend/outputs/01a23032-7df9-70e0-996b-7f5ebcaf6e18/Kretiv White-Label Agency Prospects.xlsx`
- Screenshot: `C:/Users/karti/AppData/Local/Temp/codex-clipboard-97fec0bd-3c82-48cb-b95f-f1b11b9c1252.png`
- Verification/receipt: `C:/Users/karti/Documents/Codex/2026-11-28/referenced-chatgpt-conversation-this-is-an/outputs/KRETIV_EXCEL_IMPORT_REPAIR_RECEIPT_2026-12-01.json`

No outreach, credentials, agency offer, rate or commercial term changed.
