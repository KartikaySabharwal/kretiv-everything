# Excel lead import

1 December 2026. Confirmed feature request and verified implementation outcome.

The user requested an option to upload Excel workbooks using the detailed lead
columns they had previously supplied. This continues the existing Leads work and
main web/Android publication authorization. It does not authorize importing an
unreviewed private prospect workbook or contacting any lead.

## Behavior

Leads has Import Excel. The user chooses an .xlsx or .xls workbook and worksheet.
The importer recognizes the supplied Agency, Priority, City / market, Agency
scale, Business phone, Phone source, Business email, Founder / decision-maker,
Role, Person LinkedIn, Person social, Website, Agency LinkedIn, Agency social,
Production signal, Public evidence, WL01 pitch angle, Signal source, Contact
source, Role source and Verification notes columns. Industry, Country / market,
Stage, Response and Notes are optional additions. Common header aliases and
spacing/punctuation differences are normalized; an unlabeled index is ignored.
Matched and ignored named columns can be reviewed. A blank Excel template is
downloadable in the same dialog, using the existing native/web download helper.

The preview shows row numbers, details, validation errors and duplicate flags.
Select all valid leads or choose individual rows. Duplicate company/contact
identities, email addresses or person LinkedIn URLs in current leads or the file
are skipped. Existing leads are never overwritten. New rows are revalidated and
checked against current leads at save time, then saved in one existing atomic
workspace commit. The existing activity history and private sync path are used.
Invalid input or a failed workspace save does not leave a partial import.

The workbook is read on the device, not sent to an AI provider or stored as an
uploaded library file. Only approved lead records are saved and normally synced.
Limits are 5 MB, 2,000 leads and 100 columns per worksheet, up to 30 worksheets,
with headers in the first 20 rows. Formula cells must be replaced with values.
Phone numbers should be stored as Excel text to preserve leading zeros/country
codes. The device file picker uses Excel MIME types supported by the existing
Android ACTION_OPEN_DOCUMENT implementation. No new native permission or APK
build is required. SheetJS CE 0.20.3 is bundled locally, with its Apache-2.0
license; no runtime CDN dependency is added.

## Publication and verification

The PC code patch was installed with a previous-code backup and unchanged
workspace/credential hashes. Main web and private downloads were published from
the tested private GitHub commit. Dashboard 29 is active on the signed mobile
code feed and requires the existing native v3.2/build 23. The receipt below records
the final commit, both successful Cloudflare builds and signed manifest hash.

All 32 repository checks passed. Browser checks used actual synthetic XLSX and
XLS uploads, worksheet selection, offset header rows, all column mappings,
formatted phones, template download, selection, duplicate/invalid rows, safe
rendering, reload persistence, stale-duplicate recheck and atomic save rollback.
Country and pipeline regression checks passed. Narrow/wide layouts at 320, 390,
768 and 1440 pixels passed; the narrow preview uses stacked rows. Signature,
checksum, tamper/version/path/allowlist rejection checks passed. The shipping
Android downloader fetched and verified live release 29 over HTTPS.

The physical phone import flow was not inspected. A direct authenticated main
web asset comparison was unavailable because no usable local member session
was available; successful main builds and exact signed feed bytes were checked.
No production lead workbook was imported and the 25 existing live leads were not
changed. No outreach, credentials, commercial terms or reusable agency offer
changed. Save unfinished work and refresh web/PC; on phone check dashboard
updates, apply and reopen. Do not uninstall or clear saved app data.

Private output locators:

- `C:/Users/karti/Documents/Codex/2026-11-28/referenced-chatgpt-conversation-this-is-an/outputs/Kretiv_Desktop_Update_29.zip`
- `C:/Users/karti/Documents/Codex/2026-11-28/referenced-chatgpt-conversation-this-is-an/outputs/KRETIV_EXCEL_IMPORT_RECEIPT_2026-12-01.json`

The application package remains outside the general knowledge bundle.
