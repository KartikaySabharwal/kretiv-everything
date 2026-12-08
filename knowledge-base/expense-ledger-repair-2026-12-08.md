# Expense ledger connection repair

8 December 2026. The user asked to make the expense tracker functional and clarified that the ledger was not connected. This is an implementation repair, not a change to agency positioning, team roles or commercial terms. The existing four-member expense administrator decision remains in effect.

## Confirmed causes and repair

Read-only calls through the existing PC member session reproduced two production failures. The financial RPC and exchange-rate lookup used redirect:error, which the deployed Workers compatibility settings rejected before sending a request. They now use manual redirect mode, never follow an unexpected redirect and explicitly reject redirected database responses. The second failure came from reading object pointers from the sync index, which intentionally exposes only keys, revisions, deletion flags and checksums. Existing client/freelancer/document context now obtains each pointer through the normal sync read operation and skips records deleted during a refresh.

The shared interface retries failed initial connections with backoff, distinguishes connecting/connected/error states, and disables Add/AI/Export until context and the ledger are available. A Retry action control lets users retry older queued operations while retaining their original request IDs and duplicate protection. No existing expense, document, client or account record was migrated or reset.

## Deployment dependency and approval

The download-service deployment initially passed all 81 tests but failed because its PUBLIC_ASSISTANT binding referenced the deleted kretiv-landing Worker. The backend/web service deployed successfully. Automatic approval review rejected removing that binding without explicit approval of the possible impact on the legacy website-chat settings integration. After the precise consequence was explained, the user replied "do what is best". Only the stale binding was then removed; PRIVATE_SYNC remains connected. Legacy website-chat settings retain their existing unavailable response until separately configured for the current website. The current public website was not redeployed or modified.

Both final Cloudflare builds succeeded at private application main d9efc064385dcbbfa298b50933ce6a640a57a5b2, following repair commit 4aa4b2acd677c71807a02c09e6bcd321b3ea29f5. Signed dashboard 39 is live and requires the existing Android v3.6/build 26. The APK, signing identity, native permissions, database schema, accounts and API credentials are unchanged. This release is a signed dashboard patch, not a new APK version.

## Verification and scope limits

All 81 Node checks passed locally and in Cloudflare Builds. Three added regressions exercise the real sync-store contract, linked expense save/read validation and the actual Workers runtime with redirect rejection. Isolated browser flows at 390/1440 pixels cover initial context/snapshot failure, recovery, blocked premature actions, manual save, AI confirmation, receipt attachments, offline retry, retained request IDs, filters, subscriptions, tags and CSV/XLSX/PDF export. Six-width overflow checks passed. The Worker dry-run passed.

Live existing-member checks passed for snapshot/admin role/categories, client/project context, query, FX and reminders through the PC adapter and the hosted web expense endpoints. A synthetic Gemini command returned a draft. An invalid save was rejected before writing. No synthetic financial expense was created; one synthetic draft command remains in that member's AI action history. The final web asset matches the exact committed Git bytes. Windows checkout line endings differ; the release verifier now compares with Git's committed source. The signed manifest and dashboard ZIP bytes match the live feed, and anonymous web asset access remains denied.

The live signed-in mobile-width browser opened the ledger, enabled Add expense and rendered overview metrics without JavaScript errors.

The original 5 December report's test coverage did not exercise these two deployed boundaries. Its release and signed-byte statements remain historical evidence, while this record qualifies the earlier functional coverage. Physical-phone installation/use, microphone, camera and battery-policy notification delivery remain unverified. A fresh browser downloads the existing workspace before opening the dashboard; this cold-start delay is distinct from expense API availability.

## Use and artifacts

Save work and reload https://app.kretiv.xyz. On the existing Android v3.6 app use Check for updates for dashboard 39; no reinstall is required. Local PC code was updated after preserving its previous ai.js and verifying unchanged data/credential hashes. Save work and restart the launcher to load it. Pending actions can be reviewed and retried in Expenses.

Private release receipt: outputs/Kretiv_Expense_Ledger_Repair_39.json. Safe code-only PC patch: outputs/Kretiv_Expense_Ledger_Patch_39.zip. Editable changed sources/tests: outputs/Kretiv_Expense_Ledger_39_Editable_Sources.zip. App masters: apps/document-studio/work. Private screenshots and synthetic export fixtures remain under apps/document-studio/outputs. These payloads, account/session files and signing resources are excluded from the general knowledge bundle.

Dashboard 39 ZIP SHA-256: 5cfc785831e928016a5567a7575bef732065205435c52e35051b79f6de71dfb6.
