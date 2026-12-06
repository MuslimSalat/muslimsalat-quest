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
- Signed release build exists: `app/build/outputs/apk/standard/release/app-standard-release.apk` (11.4 MB, R8 on,
  signed with the key in `~/.ms-signing/quest/`). Upload dialog is open to the ALPHA channel (never LIVE); the
  automation tool caps uploads at 10.4 MB, so the file must be picked by hand in the dialog ("choose file on your device").
- Not done, and why: build not uploaded yet (see above); the release build has not been seen running (emulator too slow
  under host load); no privacy policy address yet (https://muslimsalat.com/privacy is not a page); no real screenshots;
  age-group self-certification, Data Use Checkup and submit are not done (the checkup needs an uploaded build).
