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
- Signed release build uploaded to the ALPHA channel (not LIVE) on 6 December 2026, draft. The release APK from Gradle is
  11.4 MB; the dashboard tool limit is 10.4 MB, so the uploaded copy has `classes.dex` deflated, is re-aligned and
  re-signed with the same key (same certificate, 9.7 MB). Meta rejected the first build for `READ_PHONE_STATE`, added by the
  Meta Platform SDK; the manifest now removes it and the two storage permissions the SDK also adds.
- Also done in the dashboard: privacy URL (https://muslimsalat.com/privacy), age group 13+ self-certified and confirmed,
  IARC content rating (Everyone / PEGI 3, all "No"; country of origin set to United Kingdom from the Mac's timezone, check it),
  pricing (Full release, Free app), name/descriptions, category, specs, details, covers (landscape, square, portrait, hero)
  and icon. The build was pushed to the Production channel as a draft and attached to the submission; reviewer notes saved.
  The square and portrait covers are the landscape art padded with `sips` (`build.mjs` could not start headless Chrome).
- Not done, and why: five real 2560x1440 screenshots (the emulator is very slow under host load); the Data Use Checkup
  (the data-use agreement checkbox and the Sharing Terms confirmation are the user's to tick); "Submit for Review".
