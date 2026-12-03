# Three-company lead retention

3 December 2026. Explicit user-authorized data cleanup, separate from agency
positioning, acquisition priorities or client acceptance.

The user asked to remove all active leads except three selected companies,
identifying one by a named contact. The prior surname clarification was applied;
no contact was renamed. A live read-only scan reviewed all 403 current lead
records, rather than the stale 15-record installed-PC snapshot. It identified
seven contacts across the exact three requested companies and planned removal
of 396 other active leads. An encrypted full snapshot was saved to private cloud
storage before deletion. The reviewed preview and final receipt are kept under
outputs/lead-retention-2026-12-03, outside the general knowledge bundle.

The temporary backend task accepts only its locally generated one-off
authorization capability; its digest, not the secret, is in source. It accepts
no caller-supplied deletion selectors. Missing/ambiguous keep targets stop before
deletion. Removal uses normal revision-checked sync tombstones, fresh backups for
concurrent edits and read-back. Retained contact records, notes and follow-ups
are not rewritten. Call history and unrelated documents/files/settings/tasks are
outside the deletion scope. Historical research workbooks and archives remain.

58 checks passed, covering 403-row keep/delete scope, preview without deletion,
encrypted snapshot timing, retained records/history, revision retries, newly kept
contacts, missing/ambiguous identity refusal and wrong/absent authorization.
Normal app login and public health behavior are preserved. Live execution and
final cleanup deployment are recorded after read-back in the private receipt.

Dashboard 35 and native v3.2/build 23 are unchanged. The data deletion reaches
connected apps through normal private sync; no app reinstall is needed.
Signed-in live UI and physical phone receipt are not inspected.


## Verified live outcome

The live preview identified exactly the intended three companies and seven
contacts. Applied 396 normal lead deletions and read back seven active contacts,
all belonging to the allowed companies. No name change was made. The final
keep-set receipt SHA-256 is
d18a4cbfdc50ac88d5859c650181962386160579f28d175c14686ad52663f75d.
Supabase independently confirmed seven active leads and 397 deletion markers
(including the one pre-existing deletion). All other collection counts stayed
unchanged, including 438 active activity entries, two documents and 30 tasks.
The one-off updater was removed from the running service after verification;
inactive recovery source and encrypted backups remain. Final build/access
revocation verification is in outputs/lead-retention-2026-12-03/receipt.json.
Reopen/refresh connected apps to receive the deletions through normal sync.
Actual phone receipt remains unverified.

Final private main f09e86ce5943525cc35d611e65ef39eadcc52d21 completed both Cloudflare builds. Normal health was verified with the former task header, and the local temporary capability was deleted. No future cleanup execution is configured.
