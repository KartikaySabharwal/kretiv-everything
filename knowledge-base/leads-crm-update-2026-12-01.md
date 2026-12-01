# Kretiv lead research and pipeline update

1 December 2026. Internal implementation report. Initial package state is preserved below; see the publication addendum for the verified release.

## Confirmed request

The user asked in the current Kretiv Backend chat to expand lead research and
contact details using the supplied blank table, filter by industry and location,
and move connected prospects into a separate view as stages change, with a
Trello-like PC workflow. The table contains headers only, so no leads were imported.

Fields: agency, priority, city / market, agency scale, business phone, phone
source, business email, founder / decision-maker, role, person LinkedIn, person
social, website, agency LinkedIn, agency social, production signal, public
evidence, WL01 pitch angle, signal source, contact source, role source and
verification notes. Industry was added as requested. Existing stage, response,
follow-up timing, meeting time and next-step notes remain available.

## Implemented behavior

One lead record has All leads, Prospects, Connected and Closed views. Prospects
contains New and To call; Connected contains Contacted, Follow-up, Meeting booked
and Quoted; Closed contains Won and Lost. This grouping is an implementation
choice, not a claim that every follow-up had a successful conversation. Response
is separately recorded and filterable. Stage changes move the same ID between
views; PC board grips support drag/drop and the visible selector supports phone
and keyboard use. Calls still require manual dialer action and outcome logging.

Search, Industry and City / market stay visible. Priority, Stage, Response,
Position, Agency scale and Follow-up filters sit under More filters. Research
and sources are editable and shown under contact details. Text search includes
these fields. Evidence and verification notes are user records, not automatic
verification or authority to contact a prospect. AI proposals accept the same
fields and retain the existing explicit approval flow.

## Local installation and packages

The shared module was rebuilt for PC, Android web assets and the hosted web
build. Only ai.js was replaced in the installed PC application, with code backup
and identical before/after hashes for data and saved credential files. Save
unfinished work and refresh the PC dashboard. No workspace was seeded or reset.

The source worktree is at
`C:/Users/karti/Documents/Codex/2026-11-28/referenced-chatgpt-conversation-this-is-an/work`.
The versioned code patch is
`outputs/Kretiv_Leads_Update_27.zip` beside that worktree, with installation
instructions, shared source, hosted review diff and signed dashboard 27 files.
`outputs/Kretiv_Desktop_Leads27.zip` is the full private desktop distribution.
The code patch contains no private template assets or live records; the full
desktop distribution retains the original private template family and must
remain in private storage. Both archives were checked for saved API keys and
signing/credential files. No credentials are copied into this knowledge base.

Dashboard 27 requires native build 23 (v3.2); no new APK or permission is needed.
The prepared private deployment checkout is `work/cloudflare-downloads` for
`KartikaySabharwal/kretiv-private-downloads`. This report does not record a push,
deployment or activation of the mobile code feed.

## Verified scope and gaps

- Existing lead browser regression passed: CRUD, dates, manual calls/outcomes,
  filters, deletion/restore, AI approval, input validation and seven widths.
- New pipeline browser checks passed: complete field round-trip, collapsed-form
  preservation, combined filters, research search, view movement, drag/drop,
  external-drop rejection, reload, legacy notes without revising the lead,
  AI proposals, unsafe-input rejection and board/list widths 320 through 1440.
- Hosted browser fixtures passed at 390/1440, including bootstrap, saved login,
  tasks, files, AI text attachments, original quote PDF and cross-tab protection.
- All 22 service tests passed, including two-device research/stage sync and
  deletion/restoration, encrypted storage, authentication and migration freeze.
- Production Android verifier accepted the signed dashboard 27 archive and
  rejected altered signatures, hashes, incompatible versions, extra paths and
  incomplete archives. Local screenshots were reviewed at phone/PC widths.

These are synthetic fixtures and local code-installation checks. Actual phone
behavior, live Supabase round-trip for these new fields and Cloudflare/GitHub
publication remain unverified. No outreach, emails or calls were sent. No offer,
price, billing period, client term or acceptance changed. Existing physical
Android/Play Protect uncertainty from the v3.2 report remains unresolved.

## Publication addendum

The user explicitly authorized pushing to the main web app and Android application
in the subsequent message. Published private main at
`e3e98ad641734eab879124c5477a095cdf7b8e9e`; remote main and clean checkout verified.
Cloudflare downloads build `910b037f-a24b-4068-8677-06c3f107d94c` succeeded, as did
the separate workspace build `ab14317a-4c1c-480a-ba5a-5ea3792799a4` for that commit.
The former was verified through GitHub's check result; the latter in the signed-in
Cloudflare build history/details. The Cloudflare connector is linked to another
account, so the existing GitHub build credentials performed both deployments.
No Cloudflare account, permission or credential was changed.

Added a narrow signed dashboard publisher to the existing sync Worker. It accepts
only the existing signing-key manifest, fetches a fixed code ZIP from the private
download service, verifies the checksum, writes immutable release bytes and
conditionally advances the current pointer last. It uses the existing
`kretiv-brand-assets` bucket and rejects rollback, archive replacement and pointer
races. This completes the code-feed publishing step that the GitHub web build
alone does not perform. Three additional security tests bring the service suite
to 25 passing checks. The configured Worker dry run also passed.

Dashboard 27 was activated at the existing public code-only feed. The live JSON
and release ZIP match the signed local manifest/hash exactly. The production
Android downloader fetched and verified release 27 with its normal User-Agent,
certificate, signature, checksum and file allowlist. The first Java connection
timed out on this PC; IPv4 verification passed. No Android source change was needed.
Actual phone installation/opening is still unverified.

The main app remains at https://app.kretiv.xyz and the sign-in gate was observed.
An authenticated live UI inspection was unavailable because the verifier had no
usable saved member session. Build success and the newly active Worker publisher
were verified. Browser fixture coverage from the implementation report remains
distinct from physical-device/live signed-in UI checks. No user login was reset.

On the phone: Settings & backup, Automatic app updates, Check for updates. Save
unfinished work, then reopen when the app reports a verified dashboard update.
The native APK stays v3.2/build 23. On the website: save work and refresh.

The machine-readable deployment receipt is at
`C:/Users/karti/Documents/Codex/2026-11-28/referenced-chatgpt-conversation-this-is-an/outputs/KRETIV_LEADS_27_DEPLOYMENT.json`.
The initial code patch ZIP retains its preparation-time README and hashes; this
addendum records the subsequent published outcome. No private records were imported.
