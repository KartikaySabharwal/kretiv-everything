# Controlled lead filters and performance repair

2 December 2026. Current task implementation record. This is an app schema and
workflow decision, not a change to Kretiv offers, pricing or commercial terms.

The user asked to replace uncontrolled industry, position and agency-scale
filter values with fixed app-owned choices, add contact availability filters,
reduce lag with 400-plus prospects, classify existing records, supply a matching
AI research/import prompt, publish to main web and Android, and remove unused
application files. This task explicitly authorizes that publication.

## Current fields

The primary business categories are Agencies & studios, Food & beverage, Retail &
ecommerce, Real estate, Finance & investment, Health & fitness, Sports & recreation,
Technology & software, Education & training, Hospitality & travel, Professional
services, Manufacturing & industrial, Consumer products, Other and Unknown.
Marketing, branding/design and media/video production agencies share the first
category, reflecting this latest correction. Earlier reports describing separate
agency types remain historical. Original Industry descriptions stay in details.

Position groups have 18 fixed choices including Founder, Co-founder, CEO, COO,
CMO, CTO, CFO, CBO, Owner / partner, Director, HR, Marketing, Sales, Accounts,
Production, Operations, Other and Unknown. Combined titles can match multiple
groups. Exact published titles stay separate. Responsible team ownership is
unchanged. Employee bands are solo, 1-10, 11-50, 51-200, 201-500, 501-1,000,
1,001-5,000, 5,001+ and Unknown. Descriptions such as independent studio or
integrated agency are not guessed headcounts. Countries use fixed English
country/territory names with aliases, including UAE and Dubai to United Arab
Emirates. Exact location text stays separate. Phone and email availability
combine with the existing priority, stage, response, ownership and follow-up
filters. Call availability checks format, not carrier reachability or consent.

## Performance and imports

Shared per-render indexes replace repeated full-list activity/company scans.
Both list and board show 25 companies per page and all-match counts. Contact
research/history is rendered when opened. Search has a short debounce. A second
More filters wrapper was removed. Excel preview shows 50 rows per page, retains
whole-worksheet selection and uses indexed identity/contact duplicate checks.

The template retains the previous 26 fields and adds Category, Position groups
and Company size, with an Allowed values worksheet. Older workbooks still import.
Download research prompt next to Download Excel template produces the matching
29-column, source-based research instructions. It asks for plain text phone
cells, consistent company names, one person per row, evidence, honest unknowns
and no outreach or invented pipeline actions.

## Verified checks

The initial 51 repository checks passed after removal of five obsolete one-off
update files. A further concurrency check covers a retry in the middle of a
parallel cleanup batch, bringing the final repository suite to 52 checks.
Actual XLSX/XLS uploads, 403-row preview paging/selection, the template and prompt
downloads, contact grouping, per-person call/history/owner handoff, and combined
canonical filters passed. Local Edge layouts at 320, 390, 900 and 1440 pixels
showed no horizontal overflow. The rich 403-contact fixture rendered 25 company
cards with 1,025 lead DOM nodes; final measured first render was 77 ms and five
filter renders were approximately 1-4 ms. These are local synthetic figures,
not physical-phone measurements. Hosted fixtures at 390 and 1440 pixels passed
cloud bootstrap, remembered login, files, AI text attachment, original quotation
PDF and cross-tab protection. Offline Android bridge checks passed signed PDF,
backup and file export, quote preview and rotated PDF handling. AI batch approval
and real-wheel/keyboard chat scrolling checks passed without external actions.

The PC code-only installer backed up ai.js and verified unchanged data and saved
credential hashes. No app data, private user files, PDF dependencies or signing
keys were deleted. Completed contact/call one-off scripts and their encrypted
source payloads were removed from the active checkout; Git history retains prior
versions. The new backup job is removed from live invocation after verification.

## Publication and data cleanup

Dashboard 34 uses native v3.2/build 23, with no APK replacement required. Initial
private main commit 72fda1a20471928de1ab7d7a75038d3056decaa8 completed both
existing Cloudflare builds. The signed release was activated and the public
manifest/ZIP matched local bytes. The actual shipping downloader fetched release
34 over HTTPS and verified signature, checksum and the allowed file set using
this PC's normal system network settings. A direct Java network attempt had
previously timed out; no application networking code changed for that check.

Saved-lead cleanup and its final deployment receipt are recorded alongside this
report after all live records are read back. It uses encrypted R2 backups and
Supabase revision checks, preserving identities, contact values, exact locations,
notes, call history, stages, owners and follow-up schedules. The maintenance key
is outside the client sync namespace and excluded from the client index. Exact
private row payloads are not included in this knowledge bundle.

Physical phone receipt and a signed-in live workspace inspection are not verified.
Save work and refresh web/PC; on Android check for dashboard updates, apply 34
and reopen. Keep the installed APK and its private data.

## Locators

- App source/build workspace: `apps/document-studio/work/`.
- Research prompt: `outputs/Kretiv-Lead-Research-Prompt.txt`.
- Safe PC patch: `outputs/Kretiv_Lead_Filter_Update_34.zip`.
- Update instructions: `outputs/Kretiv_Dashboard_34_Update.txt`.
- Main app: https://app.kretiv.xyz
- Owner downloads and release notes: https://private.kretiv.xyz
- Code-only signed feed: https://assets.kretiv.xyz/studio-updates/latest.json


## Final saved-record read-back

All 403 active lead records were reviewed, updated and verified as canonical.
No category or country remains unknown in the current saved records. The source
research does not establish a listed position for 302 contacts (Unknown or Other)
or an employee-count band for 72 contacts; these are retained honestly rather
than inventing decision-maker titles or headcounts. Original titles and size
descriptions remain available. All other record collections retained their counts,
including 358 active call/activity records and two active documents. The encrypted
backup and concurrency checks were preserved. Receipt SHA-256:
`0074579e5027cf2d4989533d8086316c5c56a57d2386ff4ed7fd6b6440b652a5`.

The final 52-check repository suite passed. The completed updater has been
removed from the health route and moved to inactive maintenance source for
recovery reference. Final Cloudflare deployment checks are recorded in the
private release receipt. No further record rewrite is scheduled.

Final main commit `87002ea46a6810574808656eed94a4998262f763` completed both Cloudflare builds. Normal live health response restored with no maintenance payload. Dashboard 34 remains available at the verified signed feed.
