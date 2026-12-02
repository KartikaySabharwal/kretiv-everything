# Company contacts and team call workflow

2 December 2026. Confirmed application request, implementation and scoped verification.

## Request and source boundaries

The user asked to remove repeated company cards caused by different people or
phone numbers, while retaining each person's name, role, number and email under
company details. The subsequent request asked for an understandable team workflow:
who was called, who made contact, what happened, what to do next and who to call
next. An existing HR contact was supplied as a real example. The owner inventory
was read as 64 contacts across 58 companies before this release. Earlier P20
recorded 62 contacts across 58 companies at its own observation time.

The user's existing explicit request to push Leads changes to the main web and
Android application remains the publication authorization. These operational
changes do not establish new agency terms or outreach permission. No prospect
was contacted, no call was backfilled and no identity, caller or time was guessed.

## Company and contact behavior

One card is displayed per normalized company name: surrounding/repeated spaces
and letter case are ignored. Similar but different company names are not merged.
Underlying IDs and individual records remain intact. No database migration or
contact deletion was used to remove the repeated cards. Company details includes
all its people with personal contact details, history and per-person controls.
The displayed-contact selector identifies the person affected by top actions.
Adding a contact starts a blank person with company details prefilled. Removing
a contact remains recoverable and leaves other people at that company intact.

Filters first match people, then show matching companies once. Company details
still includes the other people. Counts distinguish companies from contacts.
Blank company-level country/industry/location display and filter values can use
existing metadata from another contact at the same company without rewriting
the original records. Existing nonblank values are retained. This is not new
research or a claim that all contact data was verified.

## Call log and next step

Log call / update records the contacted person, named teammate, actual activity
time, outcome, conversation notes and reviewed stage. A connected outcome suggests
Contacted. The next step has an action, responsible teammate, instructions and an
optional day-only or exact-time follow-up. Old activities remain unattributed
where the original record did not name a caller. Set next step changes the handoff
without creating a call. Call opens the dialer and does not claim a call occurred.

Each person shows their last logged call and next step. Calls to make includes
legacy To call contacts after no answer. Follow-ups includes undated legacy
follow-up stages. Explicit next actions take precedence over a legacy retry stage.
Already called and Responsible teammate provide team handoff views. Caller and
next-step fields use the existing encrypted private sync collections and stable
contact IDs. The three current teammates are choices, not inferred assignments.

## Verification and publication

All 43 service checks passed, including named call and offline next-step ownership
round-trips between two synthetic devices. Browser checks cover per-person editing,
history, dialer routing, recoverable removal, company matching, country/industry
combinations, adding a person, call outcomes and assignee changes, no invented
calls, invalid input rejection, reload and narrow/wide layouts. The prior 62-row
country/industry reconstruction, pipeline and actual XLSX/XLS import regressions
passed. Hosted fixtures at 390 and 1440 pixels passed login persistence, files,
AI text attachment, quotation PDF and cross-tab protection checks.

The PC installer kept an old-code backup and verified unchanged data and saved
credential hashes. Dashboard 33 was signed using the original Android signer,
published through private GitHub main and both existing Cloudflare builds, then
activated at the code-only feed. The shipping Android downloader verified the
live signature, checksum and allowed files. Native v3.2/build 23 is unchanged.
The deployment receipt records exact commit, build IDs and signed bundle hash.

Physical phone behavior remains unverified. A signed-in live main-workspace UI
inspection was unavailable without a usable member session. Local browser checks,
owner inventory observations, build success and live signed-byte verification are
separate evidence. Save work and refresh web/PC; use Check for dashboard updates
and apply/reopen on Android. Do not uninstall or clear storage.

Private artifacts stay outside the general knowledge bundle and source control:

- `C:/Users/karti/Documents/Codex/2026-11-28/referenced-chatgpt-conversation-this-is-an/outputs/Kretiv_Leads_Contacts_Update_33.zip`
- `C:/Users/karti/Documents/Codex/2026-11-28/referenced-chatgpt-conversation-this-is-an/outputs/Kretiv_Desktop_Update_33.zip`
- `C:/Users/karti/Documents/Codex/2026-11-28/referenced-chatgpt-conversation-this-is-an/outputs/KRETIV_COMPANY_CALL_RECEIPT_2026-12-02.json`

No reusable commercial rule, API secret, signing asset or private contact payload
was added to agency guidance. No recurring monitoring was configured.
