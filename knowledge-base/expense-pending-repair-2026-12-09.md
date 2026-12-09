# Pending expense action repair

9 December 2026. The user supplied a phone screenshot showing two rejected pending save actions: one changes a settled payment and one uses a record version superseded by another device. The request is to repair action approval, not to automatically approve or overwrite those financial changes.

## Causes and repair

Retry resent the same rejected payload and version. Review draft reopened that old version without fetching the current ledger. Editing a pending draft also removed its old outbox entry before the revised entry was durably stored. The interface did not offer a usable settled-payment correction path.

Review & resolve now fetches a full current snapshot, retains the pending values and local receipt files, and shows current versus pending fields. The user confirms against the displayed latest version. A further concurrent edit still results in another conflict requiring review. Network-failure retries retain their original request IDs; an uncertain result is retried/reconciled before opening a new edit. Known version/settlement conflicts show review instead of repeatedly retrying an unchanged invalid request. Other pending ledger transitions can also be explicitly reviewed against their latest version.

Settled entries offer Use recorded payment details to restore the saved amount, currency, expense/paid date and payer while preserving other edits. Changing protected payment details requires an explicit Void & save corrected entry confirmation. This queues the reversal and replacement under stable separate request IDs. The confirmed reversal phase is durably recorded before saving the replacement. Both existing backend operations retain duplicate protection. If a connection or validation failure interrupts the second step, the corrected entry stays pending with an explicit warning; it is not an atomic two-entry database transaction. Reload/retry does not repeat a confirmed reversal. This changes ledger records only and never initiates or reverses a bank payment. Confirmed corrections have no misleading single-save Undo control.

Outbox replacement is persisted before changing the displayed queue. Concurrent additions, removals and status writes serialize so a newly added expense is not lost. Failed local storage preserves the previous pending action. Discarding a correction after its reversal requires a warning that no corrected expense will remain. Queue controls have spaced, wrapping mobile buttons and the comparison table scrolls inside the dialog.

## Scope and verification

Shared source masters: apps/document-studio/work/expense-sync.js, expense-review.js, expenses.js and expense-style.js; build_assistant_assets.py includes the review helper in web, PC and Android dashboard assets. Existing native APIs, backend save/void operations, database schema, member permissions and credentials are unchanged. Native v3.7/build 27 remains current; dashboard 42 supports native build 26 or newer.

All 97 Node tests passed. Seven new focused cases cover latest-version review with draft/receipt preservation; failed refresh and failed outbox persistence; protected payment comparison; connection recovery with stable IDs; stale correction review before reversal; reload between correction steps; and concurrent outbox writes. Isolated browser checks at 390/1440 pixels reproduce both reported errors, confirm the latest reviewed version, restore recorded payment fields while keeping notes, and explicitly correct an expense with one reversal and one active replacement. Existing expense/manual/AI/receipt/offline/microphone/export and task-workflow regressions pass. Mobile correction UI was visually reviewed. No test expense, reversal or replacement was written to production.

The local PC ai.js was backed up and updated while data and credential hashes stayed unchanged. No running app was forcibly reloaded. The original phone outbox is device-local and was not remotely edited, approved or discarded. Physical Android interaction remains unverified. The fix is delivered as a signed dashboard patch without a new APK or permission.

## Use and private artifacts

Save unfinished work and reload the web/PC dashboard. Android: Check for updates for dashboard 42. Do not uninstall or clear storage. In Expenses open pending device actions, choose Review & resolve, inspect both values and confirm. For a settled expense keep its recorded payment details, or explicitly choose the correction action.

- Private release receipt: outputs/Kretiv_Expense_Pending_Actions_Release_42.json
- Code-only PC patch: outputs/Kretiv_Expense_Pending_Actions_Patch_42.zip
- Editable source archive: outputs/Kretiv_Expense_Pending_Actions_42_Editable_Sources.zip
- Isolated browser fixture: apps/document-studio/work/test_expenses_browser.cjs
- Focused service tests: apps/document-studio/work/cloudflare-downloads/test/expense-pending.test.cjs
- Private synthetic review screenshots: apps/document-studio/outputs/Kretiv-Expense-Conflict-Review-390.png and Kretiv-Expense-Conflict-Review-1440.png
- Prior knowledge: knowledge-base/version-history/2026-12-09-before-expense-pending-repair.zip

Publication identity and live-byte verification are recorded in the private receipt. Private financial values, phone screenshot contents, app binaries and credentials are excluded from the general bundle. P44-P46, the agency baseline and reusable skills remain unchanged.

Verified publication: private main efb7c99915aae329b851ecb8ed16617269b4402f. Both Cloudflare Builds succeeded. The private live web asset matches committed bytes and rejects anonymous access. Android feed and ZIP match signed dashboard 42, SHA-256 d53bffac2d383d46ede213b81d09ae2c80eee49e3e6dd28d8ae49d424d49b34b.
