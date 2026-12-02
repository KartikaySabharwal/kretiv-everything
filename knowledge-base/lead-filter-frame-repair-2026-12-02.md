# Lead filter, imported country and fixed-frame repair

2 December 2026. User-reported operational failure and verified repair.

## Request and evidence

The user reported India showing approximately 14 leads while newly imported
agencies were absent, asked for marketing agencies and media production houses
to be separated, queried repeated company names, and requested the outline frame
and Kretiv logo remain in place while page content scrolls. The user agreed to
keep different contacts at one company and show company/contact counts together.
No automatic contact deletion or merge was requested or performed.

The live owner inventory contained 62 contacts across 58 companies. Imported
locations such as Mumbai, New Delhi / Mumbai / Bengaluru and Sydney, NSW had no
explicit country. The filter only inferred countries from recognized country
tokens in location text. P19 filled industries but did not fix this separate
country gap. Treat its completed industry checks as scoped, not proof of complete
filter correctness. The shell also grew with the entire page instead of keeping
the main content in its own scroll area.

## Data repair and classification

Mapped countries for the 37 imported records from their original country/market
worksheet and exact business-location text. Europe was resolved into Netherlands,
France or Germany from the recorded locations, not treated as a country. Added
dated country-classification evidence with source URLs. Exact city strings were
retained; these country groupings do not claim a newly verified office address.

The protected owner route applies optional country corrections with the same
identity/revision checks, five-record batches and encrypted prior-object backups.
All 37 corrected records were re-read with matching countries and one revision
increment. Their prior notes and exact locations were preserved; the other 25
records stayed unchanged. No outreach or pipeline action was performed.

Expected whole-list country counts after read-back: India 25, United Arab
Emirates 11, United Kingdom 10, United States 8, Australia 4, Netherlands 2,
France 1 and Germany 1. Counts refer to separate lead/contact records, not just
unique company names. An active pipeline or additional filter narrows them.

Marketing & advertising aliases now display and filter as Marketing agency;
Media production aliases display and filter separately as Media production
house. Custom sectors remain available. Bizvideo was reclassified to the
production-house group from its official production/service listing, with a new
note retaining the previous classification history. The resulting primary CRM
groups include 35 marketing agency contacts and 11 production-house contacts.
This is a practical classification inferred from business services, not a claim
that hybrid companies offer only one service or have certified industry codes.

## Application behavior

Country and industry combine with the existing pipeline/response filters. Search
includes canonical industry and country labels. Results show matching leads and
unique companies, and identify a restricted pipeline view. There are still 62
contacts and 58 companies. Duplicate-looking cards for distinct people remain.

Excel import offers a reviewed country default for rows missing their country.
Recognized worksheet names prefill it, including India, Dubai, UK, USA and
Australia. Existing worksheet country cells take precedence. Unrecognized
worksheet names remain blank rather than guessing from arbitrary city text.
Exact location and row-selection/validation/duplicate safeguards remain intact.

On desktop, the rounded frame and logo remain in place. Main content has its own
scroll area; navigation to a new page starts at the top. Sidebar navigation can
scroll independently on shorter screens. On mobile, the sticky header and normal
page scroll remain. Existing AI chat message scroll/composer/approval behavior
was tested after the frame change.

## Verification, publication and limits

All 39 repository checks passed, including country evidence, unchanged exact
locations/pipeline fields, explicit country read by a second device, industry
aliases, missing values, country defaults and original import safeguards. Browser
tests reconstructed all 62 current contacts locally and verified every country
count, 35 marketing/11 production groups, filter combinations, and unchanged
record bytes. The existing pipeline, country, industry, Excel and owner form
checks passed. AI batch approval and seven wheel-scroll layout checks passed.

Local visual/wheel tests at 1440 and 900 pixels verified the fixed desktop frame,
stable logo, moving main content and top-on-navigation behavior. Layout tests at
390 and 320 pixels verified sticky mobile navigation and normal page scroll.
These are local browser checks, not a physical Android inspection. A live main
workspace UI comparison lacked a usable member session; owner saved-record
read-back, successful builds and signed feed bytes were verified separately.

Dashboard 32 is on private main and both existing Cloudflare builds succeeded.
The shipping Android downloader fetched and verified live release 32. Native
v3.2/build 23 is unchanged. The PC patch retained a previous-code backup and
unchanged data/saved-credential hashes. Save work and refresh web/PC; Android
users should check dashboard updates, reopen and allow normal private sync.

Private artifacts, excluded from source control and this knowledge bundle:

- `C:/Users/karti/Documents/Codex/2026-11-28/referenced-chatgpt-conversation-this-is-an/outputs/Kretiv_Lead_Filter_Corrections_2026-12-02.json`
- `C:/Users/karti/Documents/Codex/2026-11-28/referenced-chatgpt-conversation-this-is-an/outputs/KRETIV_FILTER_FRAME_REPAIR_RECEIPT_2026-12-02.json`

No agency offer, price, contract, account access or recurring automation changed.
