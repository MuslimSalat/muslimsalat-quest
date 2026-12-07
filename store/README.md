# Store preparation (Meta Horizon Store)

Drafts for the user to review; nothing has been entered in the dashboard or uploaded.

- `listing.md`: name, descriptions, reviewer notes
- `data-use-checkup.md`: what to request and the answers
- `privacy-policy.md`: text for a public page (the website session publishes it)
- `art/`: icon, cover and hero, made by `art/build.mjs`
- Release signing: `../tools/make-signing-key.sh` (the user runs it; the key stays in `~/.ms-signing/quest/`)

## Dashboard state (6 December 2026)

- App entry created in the Noora Labs dashboard: "MuslimSalat: Prayer Times", Meta Horizon Store, draft submission v1.
  App ID `1544356938751981` (an identifier, not a secret). `questAppId` in `gradle.properties` stays empty until the
  tip add-ons exist, so tips stay hidden in the meantime.
- Build: version code 1 was uploaded first (ALPHA), then replaced by **version code 2** (1.0.0), uploaded straight to the
  Production channel as a draft and attached to the submission. Code 2 has the countdown fix (the big countdown wrapped onto
  two lines in the large layout). The Gradle APK is 11.4 MB and the dashboard upload tool limit is 10.4 MB, so the uploaded
  copy has `classes.dex` deflated, is re-aligned and re-signed with the same key (same certificate, 9.7 MB). Meta rejected the
  first build for `READ_PHONE_STATE`, added by the Meta Platform SDK; the manifest now removes it and the two storage permissions.
  Selecting a new build on the submission's Build tab clears the ads answer, the permission reasons and the age-group
  confirmation; they were filled in again.
- Also done in the dashboard: privacy URL (https://muslimsalat.com/privacy), age group 13+ self-certified and confirmed,
  IARC content rating (Everyone / PEGI 3, all "No"; country of origin set to United Kingdom from the Mac's timezone, check it),
  pricing (Full release, Free app), name/descriptions, category, specs, details, covers (landscape, square, portrait, hero)
  and icon. The build was pushed to the Production channel as a draft and attached to the submission; reviewer notes saved.
  The square and portrait covers are the landscape art padded with `sips` (`build.mjs` could not start headless Chrome).
- Screenshots: five real 2560x1440 captures from the emulator (London, Quest-sized window), in `art/screenshots/`. The
  emulator's status bar and home indicator were painted over with the plain background next to them; nothing else was
  changed. They were made by seeding London into the app's saved settings (`adb root`, `shared_prefs/muslimsalat.xml`)
  because typing into the emulator under host load was unreliable.
- Sharing preferences (Sharing Terms) confirmed on the submission.
- Data Use Checkup: User ID requested. The data-handling form is filled and saved as a draft: no data processors, entity
  "Noora Labs Ltd", United Kingdom, no national-security requests, policies "None of the above". Not submitted: the last
  step is the certification checkbox ("I certify compliance with all applicable Meta terms and policies"), which the
  harness blocked; the user ticks it and presses "Submit for Review" in the checkup dialog.
- Not done: the Data Use Checkup certification and submit (above), then "Submit for Review" on the submission.
