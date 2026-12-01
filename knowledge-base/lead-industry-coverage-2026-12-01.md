# Missing lead industries and filter coverage

1 December 2026. User-reported gap and verified internal repair.

The user reported missing industries in the lead filter and then delegated
classification decisions. The owner backend showed 62 current leads, of which
37 imported prospects had no industry. The original prospect workbook lacked
an Industry column. The dropdown correctly listed saved nonempty values but
could not expose categories that had never been assigned, and it lacked a way
to find unassigned records. This differs from the earlier 25-lead enrichment.

## Changes

Dashboard 31 adds Not set to Industry when records need classification, while
retaining all saved custom industries across pipeline views. Country, industry
and existing filters combine. Filtering does not rewrite records. Excel import
has an optional Industry for rows without one control. It fills blank industries
only; a worksheet's explicit industry wins. Blank remains unassigned unless the
user supplies a default. The importer does not guess a company's industry.

The existing owner maintenance route supports industry-only evidence updates
without changing exact locations or making new location claims. Plans may cover
a subset of current leads. Existing owner authentication, origin checks,
identity/revision checks, bounded batches and encrypted backups remain in place.
Only supplied researched fields, appended verification notes and timestamps
change. A concurrent lead edit is skipped for review.

## Classification and saved records

Reviewed official business homepages, service descriptions and the Content
Operators founder's site. Assigned a company's own business category rather
than its customers' sectors. These are practical CRM inferences, with dated
explanations and public URLs in the private lead records, not certified industry
registration codes. The original workbook research remains separate evidence.

Classified the 37 blank records: Marketing & advertising 25, Media production
10, Design & branding one, Events & experiential one. Left the earlier 25
classifications unchanged. The backend re-read confirmed all 62 current leads
now have an industry, spanning 12 categories. Newly changed records advanced
one revision, kept their exact locations and earlier notes, and received one
dated industry note. Previous classified records kept their revisions and notes.
No lead was created, deleted, contacted or moved to a different pipeline stage.

## Publication and checks

The existing PC code patch was installed with a code backup and unchanged data
and saved-credential hashes. Private main commit and both successful Cloudflare
builds are in the receipt. Dashboard 31 is active on the signed Android feed;
the actual shipping downloader fetched and verified it. Native v3.2/build 23 is
unchanged. All 35 repository checks passed, including industry-only updates,
source/date validation, stale revisions, field preservation and import defaults.
Browser checks passed for saved/custom/missing industries, country/stage
combinations, unchanged records and partial owner plans. Worker dry run and
signature/hash/rejection checks passed. Physical phone behavior is unverified.

Private locators, excluded from the knowledge bundle and Git:

- `C:/Users/karti/Documents/Codex/2026-11-28/referenced-chatgpt-conversation-this-is-an/outputs/Kretiv_Imported_Lead_Industry_Research_2026-12-01.json`
- `C:/Users/karti/Documents/Codex/2026-11-28/referenced-chatgpt-conversation-this-is-an/outputs/KRETIV_INDUSTRY_COVERAGE_RECEIPT_2026-12-01.json`

Refresh web/PC after saving work. On Android check dashboard updates, apply,
reopen and allow private sync. No agency offer, commercial term, credential or
outreach permission changed.
