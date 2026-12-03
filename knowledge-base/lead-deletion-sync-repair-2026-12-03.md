# Lead deletion conflict reconciliation, dashboard 36

3 December 2026. Follow-up to the user's screenshot after P34 cleanup.

## Cause and scope

The shared database correctly retained seven contacts, but an older client
classified lead delete/edit differences as manual conflicts. It made an exception
for client/freelancer deletion, while treating lead deletion as two independently
edited copies. The screenshot showed 338 local contacts and 333 reviews. Read-only
inspection of the user's open app confirmed the 333-review banner. The database
count alone did not establish that the device view had synchronized.

Dashboard 36 batches newly observed cloud lead deletions before other sync work.
It saves the corresponding local lead versions in one local recovery entry,
persists the removal, advances the acknowledged deletion revisions and clears
only those lead conflicts. Removed copies are excluded from normal cloud sync,
preventing that backup from repopulating the live list. The view refreshes at
once. Unfinished work defers the operation; a failed backup/save leaves local
leads and conflicts intact. Older metadata cannot discard a newer reviewed
revision. A deliberate restore after an acknowledged deletion uploads normally.

Unrelated records and genuine edit conflicts remain subject to normal review.
No broad conflict reset, browser-storage wipe, credential extraction or manual
selection of all cloud copies is used. The existing Saved device copies section
offers a downloadable Removed leads backup. This is a client sync repair;
no further shared lead deletion is performed.

## Checks and publication

64 repository checks passed, including the 333-review reproduction, backup
failure, unsaved edits, explicit restore, stale metadata and UI refresh despite
an unrelated read failure. Full hosted fixtures at 390 and 1440 pixels loaded
338 cached contacts with 333 old reviews, then verified seven contacts/three
companies, 331 local versions in a downloadable recovery, two unrelated document
reviews preserved, unseen tombstones ignored and no resurrected leads. Existing
hosted login/task/file/AI-attachment/quotation-PDF/cross-tab fixtures passed.

The PC patch verified unchanged data and saved credential hashes. Dashboard 36
uses the existing native v3.2/build 23 APK. Cloudflare, signed feed and live-window
verification are recorded in the private release receipt after deployment.
Physical phone behavior remains unverified.

- Safe patch: outputs/Kretiv_Lead_Sync_Repair_36.zip
- Update notes: outputs/Kretiv_Dashboard_36_Update.txt
- Editable changed sources/tests: outputs/Kretiv_Lead_Sync_36_Editable_Sources.zip
- Receipt: outputs/Kretiv_Dashboard_36_Release_Receipt.json


## Production and actual-window evidence

Private main 2003df2a3352597b3a5a4ca1ea4b571a085bee0e completed both Cloudflare
builds. Dashboard 36 was activated; live manifest and ZIP matched local bytes.
The shipping Android downloader passed HTTPS, certificate/signature, checksum
and allowed-file checks. No new APK or login reset was introduced.

The open Windows Kretiv app was inspected through its UI and still showed
338 contacts, 334 companies and 333 reviews in the old loaded session. The
published repair requires refreshing that session. Automatic approval review
rejected confirming the reload because the app warned about unsaved changes.
The prompt was cancelled and the workspace left open; user approval was requested
after saving unfinished work. Actual-window reconciliation is therefore not
claimed at this point. Unrelated private UI contents are not copied into this
report. The full synthetic hosted reproduction passed independently.

Subsequent chat follow-up on 3 December: the attempted reload was stopped and the open session was left unchanged. Reconciliation in that session and on a physical phone remains unverified.
