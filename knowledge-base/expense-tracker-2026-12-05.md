# Expense Tracker implementation and release

5 December 2026. Source: the user's Expense Tracker brief, the correction that everyone is an administrator, and the subsequent approval in the Kretiv Backend chat. The brief is retained at C:/Users/karti/.codex/attachments/62d3c3ee-1221-48fb-a75c-97193dd8b966/Pasted text.txt. This record concerns application access and implementation. It does not establish agency roles, client engagements or commercial policy.

## Approved scope and result

Added the Expenses section to the existing Kretiv application, preserving its yellow, ink and paper theme. All four existing members, Kartikay, Sahil, Vishal and Ishita, are expense administrators. Existing client, freelancer, invoice, document project and member identifiers are referenced rather than copied into isolated entities.

The module includes manual expense entry; categories, tags and vendors; client/project links; billable status; fixed currency conversion; team claims and review/reimbursement records; monthly, quarterly and annual recurring schedules; dated incoming payment records; filtered ledger and analytics; and CSV, Excel and PDF exports with protected receipt references. Recording payment or reimbursement does not initiate a bank transfer. Budget caps, overspend alerts and GST/tax tracking are outside this release.

AI Space accepts text, recorded audio, camera images and PDF/image receipts. It presents editable confirmation cards and supports confirming all or selected drafts. Query tools are read-only and report server-calculated ledger values. Gemini uses gemini-3.5-flash-lite through the official Google GenAI SDK on the backend, with structured outputs and Zod validation. Large decoding-schema size limits are omitted provider-side after a provider rejection; the original bounded validation remains enforced on the backend. Model tests used synthetic fixtures, not saved client records.

## Data, access and calculation rules

Additive migrations were applied to the existing private Supabase project. New financial tables use row-level security and deny direct anonymous/authenticated table access. The private RPC requires both the backend credential and a verified member session. Existing account identities and login secrets were preserved. No new API secret is required: the existing server-held Gemini and database/storage connection secrets are reused.

Receipts use encrypted private R2 storage. Voice uploads use a separate temporary prefix with 24-hour expiry. Per-profile offline queues retain pending files, reuse submission identifiers and expose conflicts for review. Updated phone/PC clients no longer download Gemini keys; legacy local Gemini caches are cleared after the new server connection is used. Other existing provider integrations are preserved.

Money calculations use exact decimal conversion and SQL numeric columns. Historical exchange rates are frozen. Cash flow uses dated payment events. Existing cumulative invoice paid amounts remain undated opening balances and are excluded from invented monthly receipts. Reimbursement settles a cost without recording a second expense. Subscription generation creates scheduled, unpaid entries; a failed rate lookup is visible and does not block other renewals.

## Release and verification

Private application main: 544117168ecbd413db492ba4db5eb62eab14c3bd. Both Cloudflare Builds succeeded. Dashboard 38 requires native build 26. Android v3.6/build 26 retains the existing package and signing identity and adds microphone permission. Camera capture delegates to the device camera application. The updater's earlier native compatibility ceiling was updated and covered by its signed-manifest regression checks.

Verification passed: 78 Node service/security/release tests; Worker dry-run; PC account/server checks; rolled-back financial SQL integration; browser flows at 390 and 1440 pixels plus overflow checks at six widths; offline retry and duplicate protection; filtered CSV/XLSX/PDF exports; PDF visual rendering and protected receipt link bounds; live FX; live synthetic Gemini text, image, PDF, silent-audio clarification and read-only function calls; signed APK/bundled dashboard checks; live feed and paired-device APK byte verification; and unauthenticated access rejection. Test fixtures were rolled back or kept outside the shared ledger. The new private tables introduced no security advisor finding; a pre-existing backend-gated sync definer warning remains outside this change.

This repository has no separate typechecker or linter command. Runtime schemas, syntax/compilation, service tests and Worker bundling were used. Signed-in live web visuals and actual phone installation, microphone/camera behavior and notification timing were not verified. Android battery restrictions can delay background alerts. Browser renewal notifications require an open browser.

## Artifacts and use

- Web workspace: https://app.kretiv.xyz. Save unfinished work, then reload and open Expenses.
- Protected downloads and notes: https://private.kretiv.xyz. Install v3.6 over the existing Android app without uninstalling it.
- Local PC application code was updated with a code backup and unchanged data/credential hashes. Save unfinished work and restart the launcher to load its new server routes. The running user session was not restarted automatically.
- Private release receipt: outputs/Kretiv_Expense_Tracker_Release.json.
- Safe code-only PC patch: outputs/Kretiv_Expense_Tracker_PC_Patch.zip.
- Editable changed masters, backend, native source and tests: outputs/Kretiv_Expense_Tracker_Editable_Sources.zip.
- APK: apps/document-studio/outputs/Kretiv_3.6.apk.
- Private test screenshots/reports: apps/document-studio/outputs. Synthetic receipt/audio fixtures, binaries, secrets, signatures and runtime payloads are excluded from the general knowledge bundle.

APK SHA-256: a5839e4591b032c345e121899b51473fd5514875793c44b6962a45bde02ad9bc.
Dashboard ZIP SHA-256: 50276a7fde8700bd846a84f7c6f815c95d321ae4b2c9fda7c80160f9e387e030.

Earlier v3.5 and dashboard 37 records remain dated history. Reusable agency skills and the agency baseline were not changed by this application release.

## 8 December follow-up

The user reported a disconnected ledger. Live authenticated checks reproduced failures not covered by the original helper/UI tests. They were repaired in dashboard 39 and the deployed backend. The [connection repair record](expense-ledger-repair-2026-12-08.md) supersedes the earlier functional coverage for those boundaries while retaining this report as dated release evidence.
