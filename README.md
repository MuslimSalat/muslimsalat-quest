# MuslimSalat for Meta Quest

A prayer clock you can leave on a wall or over your desk in mixed reality. It counts down to the next prayer, calls the adhan while the headset is awake, keeps a month of times offline and uses your local mosque's timetable by default.

Part of [MuslimSalat](https://muslimsalat.com). Built with Kotlin and Jetpack Compose as a 2D Horizon OS window app.

| | |
|:-:|:-:|
| <img src="store/art/screenshots/1-astrolabe-clock.png" width="400" alt="Astrolabe clock"> | <img src="store/art/screenshots/3-simple-clock.png" width="400" alt="Simple clock"> |
| <img src="store/art/screenshots/4-settings.png" width="400" alt="Settings"> | <img src="store/art/screenshots/2-display-settings.png" width="400" alt="Display settings"> |
| <img src="store/art/screenshots/5-qibla.png" width="400" alt="Qibla bearing and distance"> | <img src="docs/screens/emulator-first-run-place.png" width="400" alt="First run"> |

## Features

- **Astrolabe clock**: a 24-hour dial with the day's prayers round the rim, the sun's place and the countdown at its heart. A simple clock face is an option
- **Compact and large layouts** chosen by window size, in a light, dark or system theme
- **Alerts** for each prayer: adhan, chime, silent notice or off, with "set all", an optional reminder and Stop from the window, the notification and the media controls
- **Ramadan mode** that switches on by itself: day count, Suhoor reminder, Imsak and Iftar
- **Jumu'ah** on Fridays, and a list of prayers that passed while the headset was asleep
- **Local mosque times** by default, or any calculation method you choose
- **Qibla** as a bearing from true north and the distance to Makkah
- **Works offline**, with no account, ads or tracking. English only for now

## Getting started

### Requirements

- Android Studio (recent version) with Android SDK 36
- JDK 17
- A Quest 2, Quest Pro, Quest 3 or Quest 3S, or an Android emulator (API 32 or newer)

The Gradle wrapper (8.14.3) downloads everything else, including the Meta Platform SDK.

### Build and run

```bash
git clone https://github.com/MuslimSalat/muslimsalat-quest.git
cd muslimsalat-quest
./gradlew :app:installStandardDebug
```

Or open the folder in Android Studio and run the `app` configuration with the `standardDebug` variant.

There are two product flavors. `standard` is the one that ships. `seethrough` is reserved for an immersive, see-through Qibla view that needs testing on a headset; for now it builds the same app.

Useful Gradle properties:

- `-PapiBase=http://10.0.2.2:8080` points the app at a local server (debug builds allow plain HTTP to `10.0.2.2` and `localhost`).
- `questAppId` in `gradle.properties` is empty on purpose. The optional tips need the numeric Meta Horizon app ID; while it's empty, they stay hidden and everything else works.

### Run the tests

```bash
./gradlew :app:testStandardDebugUnitTest
```

Release builds are signed by the maintainers. Without a signing key the release build is simply unsigned, so you never need one to build or contribute.

So far the app has been tested on the Android emulator. Testing on a real headset is very welcome.

## Project structure

```
app/src/main/java/com/muslimsalat/quest/
  core/        Plain Kotlin: API parser, schedule, Ramadan, late alerts, Qibla and sun maths, updates
  data/        HTTP client, repository, month cache, calculation methods
  alarm/       Exact alarms, the adhan service (Media3), notifications, refresh worker
  ui/          Compose: astrolabe and simple clocks, first run, settings, location, Qibla
  store/       Optional tips (Meta Platform SDK)
app/src/test/  Unit tests for the core rules
design/        Sources for the design boards in docs/design
docs/          Design boards, screenshots, audio notes, Horizon OS research
store/         Horizon Store listing, privacy text and art
```

## How it works

Prayer times come from the [MuslimSalat](https://muslimsalat.com) API. The app fetches the current month (and the next one near month end), caches it, and schedules exact alarms on the headset from the cache. Alarms are set again after a restart or a clock or time-zone change, and times are fetched again for a new month, place or time zone.

A few rules worth knowing before you change anything:

- **Local mosque first.** Don't send a `method` or `asr` value unless the user picked one. Without them, the API uses the local mosque's own timetable, and the app shows its name ("Times: Regent's Park Mosque").
- **Times are local to the place**, not the headset's time zone.
- **Alerts only sound while the headset is awake.** An alarm delivered more than 5 minutes late plays nothing; the clock lists what passed instead (`Late` in `core/Schedule.kt`).
- **Quest has no compass**, so a window can't point into the room. The Qibla screen shows the bearing and distance.
- **One Iftar alert.** In Ramadan the Maghrib alert is relabelled Iftar; there is no second alert.
- **Fajr has its own adhan recording.** See [docs/AUDIO.md](docs/AUDIO.md) and `Config.clip`.
- **The API key** in `app/src/main/java/com/muslimsalat/quest/Config.kt` identifies this app. It isn't a secret. If you publish your own build, please ask for your own key at info@muslimsalat.com.
- **API quirks** (handled in `core/ApiParser.kt`): dates come unpadded (`2026-12-6`), times look like `6:05 am`, and an unknown place comes back with `status_valid: 0`.

Platform notes, with sources, are in [docs/RESEARCH.md](docs/RESEARCH.md).

## Contributing

Contributions are welcome: bug reports, fixes, translations, headset testing and new features.

1. Open an issue first for anything bigger than a small fix, so we can agree on the approach.
2. Keep pull requests focused on one change.
3. Run `./gradlew :app:testStandardDebugUnitTest` before you push, and check the change in both the compact and the large window.

The Horizon Store rejects some permissions that SDKs add on their own (such as `READ_PHONE_STATE`), so the manifest removes them. Please don't add permissions without a reason.

## Design

The original design boards are in [`docs/design`](docs/design), drawn from `design/index.html`. To export them again, run `node design/export.mjs` (needs Node 22 or later and Google Chrome). `python3 design/build.py` rebuilds `index.html`, but it reads brand art from the MuslimSalat server repository.

Some boards show the see-through Qibla, which isn't in the app yet.

<details>
<summary>Show the design boards</summary>

**The placed clock**<br>
<img src="docs/design/01-wall-day.png" width="200" alt="On a wall, passthrough"> <img src="docs/design/02-desk-ramadan.png" width="200" alt="Over a desk, Ramadan"> <img src="docs/design/03-wall-ramadan.png" width="200" alt="On a wall, virtual room, Ramadan"> <img src="docs/design/04-desk-day.png" width="200" alt="Over a desk, virtual room">

**Faces, sizes and themes**<br>
<img src="docs/design/05-size-large.png" width="200" alt="Large"> <img src="docs/design/09-size-large-ram.png" width="200" alt="Large, Ramadan before dawn"> <img src="docs/design/10-size-simple-large.png" width="200" alt="Simple face, large"> <img src="docs/design/06-size-compact.png" width="100" alt="Compact"> <img src="docs/design/07-size-compact-ldn-ram.png" width="100" alt="Compact, Ramadan"> <img src="docs/design/08-size-compact-light.png" width="100" alt="Compact, light"> <img src="docs/design/11-size-simple-compact.png" width="100" alt="Simple face, compact">

**See-through Qibla**<br>
<img src="docs/design/12-qibla-right.png" width="200" alt="Turn right"> <img src="docs/design/13-qibla-ahead.png" width="200" alt="Qibla ahead"> <img src="docs/design/14-qibla-left.png" width="200" alt="Turn left"> <img src="docs/design/15-qibla-far.png" width="200" alt="Far off"> <img src="docs/design/16-qibla-lost.png" width="200" alt="Room not recognised"> <img src="docs/design/17-qibla-level.png" width="200" alt="Head tipped"> <img src="docs/design/18-qibla-panel.png" width="100" alt="From the clock window">

**Setting Qibla once per room**<br>
<img src="docs/design/19-qset-choose.png" width="200" alt="Three ways"> <img src="docs/design/20-qset-mat.png" width="200" alt="Phone compass or prayer mat"> <img src="docs/design/21-qset-sun.png" width="200" alt="The sun"> <img src="docs/design/22-qset-north.png" width="200" alt="North"> <img src="docs/design/23-qset-saved.png" width="200" alt="Saved">

**Adhan and notifications**<br>
<img src="docs/design/24-adhan-compact.png" width="120" alt="Adhan, compact"> <img src="docs/design/25-adhan-fajr.png" width="120" alt="Fajr"> <img src="docs/design/26-adhan-large.png" width="200" alt="Iftar, large"> <img src="docs/design/27-adhan-over-app.png" width="200" alt="Over another app"> <img src="docs/design/28-notifications.png" width="140" alt="Notifications"> <img src="docs/design/29-missed.png" width="120" alt="After the headset was asleep">

**Placing it and first run**<br>
<img src="docs/design/30-place-1.png" width="120" alt="Grab"> <img src="docs/design/31-place-2.png" width="120" alt="Put it on a wall"> <img src="docs/design/32-place-3.png" width="120" alt="Choose a size"> <img src="docs/design/33-place-honest.png" width="120" alt="What stays"> <img src="docs/design/34-first-1.png" width="120" alt="Welcome"> <img src="docs/design/35-first-2.png" width="120" alt="Location"> <img src="docs/design/36-first-2b.png" width="120" alt="Quest's own question"> <img src="docs/design/37-first-3.png" width="120" alt="Alerts"> <img src="docs/design/38-first-done.png" width="120" alt="Summary">

**Location and settings**<br>
<img src="docs/design/39-loc-list.png" width="120" alt="Location"> <img src="docs/design/40-loc-result.png" width="120" alt="Search result"> <img src="docs/design/41-loc-none.png" width="120" alt="Not found"> <img src="docs/design/42-loc-denied.png" width="120" alt="Location refused"> <img src="docs/design/43-set-root.png" width="120" alt="Settings"> <img src="docs/design/44-set-method.png" width="120" alt="Calculation method"> <img src="docs/design/45-set-asr.png" width="120" alt="Asr"> <img src="docs/design/46-set-alerts.png" width="120" alt="Alerts"> <img src="docs/design/47-set-alert-one.png" width="120" alt="One prayer's alert"> <img src="docs/design/48-set-ramadan.png" width="120" alt="Ramadan"> <img src="docs/design/49-set-display.png" width="120" alt="Display"> <img src="docs/design/50-set-general.png" width="120" alt="General"> <img src="docs/design/51-set-light.png" width="120" alt="Settings, light">

**Support MuslimSalat (tips)**<br>
<img src="docs/design/52-sup-about.png" width="120" alt="Settings, About"> <img src="docs/design/53-sup-screen.png" width="120" alt="Support MuslimSalat"> <img src="docs/design/54-sup-partial.png" width="120" alt="One tip unavailable"> <img src="docs/design/55-sup-pending.png" width="120" alt="Pending"> <img src="docs/design/56-sup-failed.png" width="120" alt="Failed"> <img src="docs/design/57-sup-thanks.png" width="120" alt="Thank you"> <img src="docs/design/58-sup-hidden.png" width="120" alt="No products">

**Updates, offline and errors**<br>
<img src="docs/design/59-upd-available.png" width="120" alt="New version"> <img src="docs/design/60-upd-required.png" width="120" alt="Crucial update"> <img src="docs/design/61-upd-notice.png" width="120" alt="Notice"> <img src="docs/design/62-err-offline.png" width="120" alt="Offline"> <img src="docs/design/63-err-first-offline.png" width="120" alt="First start, offline"> <img src="docs/design/64-err-expired.png" width="120" alt="Saved times ran out"> <img src="docs/design/65-err-notif.png" width="120" alt="Notifications refused"> <img src="docs/design/66-err-alarm.png" width="120" alt="Exact alarms refused">

</details>

## MuslimSalat apps

[Android](https://github.com/MuslimSalat/muslimsalat-android) · [iPhone and iPad](https://github.com/MuslimSalat/muslimsalat-ios) · [Apple Watch](https://github.com/MuslimSalat/muslimsalat-apple-watch) · [Wear OS](https://github.com/MuslimSalat/muslimsalat-wear-os) · [Mac](https://github.com/MuslimSalat/muslimsalat-macos) · [Windows](https://github.com/MuslimSalat/muslimsalat-windows) · [ChromeOS](https://github.com/MuslimSalat/muslimsalat-chromeos) · [Vision Pro](https://github.com/MuslimSalat/muslimsalat-vision-pro) · **Meta Quest** · [Meta glasses](https://github.com/MuslimSalat/muslimsalat-meta-glasses) · [WordPress](https://github.com/MuslimSalat/muslimsalat-wordpress)

## License

The code is licensed under [Apache 2.0](LICENSE). The fonts in `app/src/main/res/font` (Amiri, Fraunces, Inter) are under the SIL Open Font License; see [`docs/licenses/Fraunces-OFL.txt`](docs/licenses/Fraunces-OFL.txt). The adhan recordings aren't covered by the Apache license.

The MuslimSalat name and logo aren't covered by the license either. Please use a different name for your own builds.
