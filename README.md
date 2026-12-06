# MuslimSalat for Meta Quest

A prayer clock you place in your room (on a wall, over a desk) in mixed reality. It counts down to the next prayer and
calls the adhan while the headset is awake. It follows the shared spec in [`../SPEC.md`](../SPEC.md), especially §8 and §9.

**Fajr adhan (6 December 2026):** the Fajr prayer plays its own recording (`res/raw/adhan_fajr.mp3`, with "as-salatu khayrun min an-nawm"); every other prayer keeps the standard `adhan.mp3`. The Suhoor and Imsak chimes and reminders are not adhans. See `docs/AUDIO.md`.

**Status (6 December 2026): design approved; app partly built. The debug APK has started once on an emulator; nothing has run on a headset.**

Built and checked: the core rules (times, time zones, alerts, Ramadan, Iftar de-dup, late alerts, updates, Qibla and sun
maths) with 31 passing unit tests, and a debug APK that compiles with the astrolabe and simple clock faces, settings,
location, first run, alerts, the Media3 adhan service, tips (Meta Platform SDK, hidden until the app ID is set) and the
Qibla bearing screen. **Emulator:** the APK installs and the first-run screens draw (`docs/screens/`), but the emulator stalled while other
sessions loaded the Mac (load average above 60), so the clock, astrolabe, settings and adhan are not yet checked.
**Not yet done:** those on-screen checks, the see-through Qibla flavor (`seethrough`; the 1.0 flavor `standard` has none), website
translations, store art and listing. Build and test: `./gradlew :app:testStandardDebugUnitTest :app:assembleStandardDebug`.
Core rules were adapted from the sibling Android app (`../android`, read-only source).

- Mockups, platform limits and decisions: https://claude.ai/artifact/1k3pLBRJjpiqoYBU2UxznA
- Platform research with sources: [docs/RESEARCH.md](docs/RESEARCH.md)
- Mockup source: `python3 design/build.py` writes `design/index.html` (reads brand art from `../../v5`, read-only);
  `design/astro.py` draws the astrolabe clock and the see-through Qibla; `node design/export.mjs` writes the PNGs.

## Approved design

### 6 December 2026

Approved by the user ("Approve design") on the second design:
https://claude.ai/artifact/1k3pLBRJjpiqoYBU2UxznA (version `1796523780-a188`).

**What the user changed from the first design:** "The simple design looks good, but it should be a separate option." The
main design is the **astrolabe** of the logo, richer and more sophisticated, for the clock and the Qibla alike, and the
Qibla is **see-through** (the real room stays visible).

#### Features as approved

1. Astrolabe face (default): 24-hour dial with the brass rim, rete and throne of the logo; a band of prayer periods with
   a bead at each time, the next one ringed; a rule carrying the sun (a crescent at night); the countdown at its heart;
   Arabic prayer names and the Hijri date.
2. Simple face (option): a plain clock with the biggest countdown; same times, alerts and rules.
3. Compact (320 × 500) and large (1024 × 640) layouts chosen by window size; dark, light or system theme.
4. "Times: your local mosque"; no method or Asr is sent unless chosen.
5. Adhan, chime, silent notice or off per prayer, with "set all"; sunrise is never an adhan.
6. The full bundled adhan (3:21 after trimming) while the astrolabe's band fills; Stop on the window, the pop-up and the
   system media controls.
7. Pre-prayer reminder (off, 5–30 minutes) and app volume.
8. Ramadan turns itself on: day counter, Suhoor reminder (chime), Imsak (chime), Iftar as the one Maghrib alert, Hijri
   date adjustment.
9. Friday: Jumu'ah.
10. Offline first: the month is cached (next month and Ramadan when near); every alert is scheduled on the headset.
11. Alarms are restored after a restart; times are fetched again on a new month, place or time zone; times are shown in
    the place's own time zone.
12. Approximate Wi-Fi location or city search with saved places.
13. See-through Qibla: a floating astrolabe sight, a second one laid on the floor, a mihrab on the Qibla line; red with
    "turn left / turn right" and the degrees off; green-gold "Qibla ahead" within 5° (red again past 7°), one soft tone
    and a controller buzz.
14. Qibla is set once per room by phone compass or prayer mat (recommended), by the sun, or by north, and saved to a
    spatial anchor; "Set Qibla again for this room"; bearing and distance are always shown.
15. A placing guide and an honest "what stays, what sounds" screen.
16. Updates: a new data version is fetched silently; new-version, required-update and notice banners; Horizon Store
    updates.
17. Support MuslimSalat: four optional tips under Settings › About; they unlock nothing.
18. Languages follow the system, reusing the website's strings.
19. No account, ads or tracking.

Planned permissions: internet, approximate location, exact alarm, start at boot, background media playback,
notifications, spatial anchor. No camera, microphone or room scan.

#### Decisions

| Question | Answer |
|---|---|
| Look | Approved: astrolabe main, simple face as an option, see-through Qibla |
| Stack | Approved: one native Kotlin app; 2D window clock in Jetpack Compose, a short see-through Qibla view in Meta Spatial SDK 0.15.0 with a small native piece for the room anchor, Meta Platform SDK for tips; no Google services |
| Package name | `com.muslimsalat.quest` (tips `.tip3`, `.tip10`, `.tip25`, `.tip50`); new signing key in `~/.ms-signing/quest/`, outside every repo |
| Age group | Teens and adults (13+) for 1.0 (the self-certification is the user's to make) |
| Headset | **"No headset yet"**: 1.0 shows the Qibla as bearing and distance; the see-through view is built but switched on only after a headset test |
| Sun method | Offered only when the sun is 3° to 60° high |
| North method | A magnetic compass reading is corrected to true north with the bundled public-domain World Magnetic Model |
| Pop-ups | Android notification permission; if Meta refuses it in review, the Platform SDK on-device pop-up |
| Late alerts | More than 5 minutes late, nothing plays; the clock lists what passed while the Quest was asleep |
| Imsak equal to Fajr | One "Fajr · suhoor ends" row and one alert; the Suhoor reminder counts back from it |
| Fajr adhan | The user will send a recording when they can; until then the one recording is used and the slot is kept |
| Downloads | "Yes, download": Meta Spatial SDK 0.15.0, Meta Platform SDK core and in-app purchase 0.2.2, Khronos OpenXR loader 1.1.65, and the smaller libraries these and the unit tests pull in, from Maven Central and Google's Maven |

#### Boards

#### The placed clock

<figure><img src="docs/design/01-wall-day.png" width="360" alt="Astrolabe, on a wall, passthrough"><figcaption>Astrolabe, on a wall, passthrough</figcaption></figure>
<figure><img src="docs/design/02-desk-ramadan.png" width="360" alt="Astrolabe, over a desk, passthrough, Ramadan"><figcaption>Astrolabe, over a desk, passthrough, Ramadan</figcaption></figure>
<figure><img src="docs/design/03-wall-ramadan.png" width="360" alt="Astrolabe, on a wall, virtual room, Ramadan"><figcaption>Astrolabe, on a wall, virtual room, Ramadan</figcaption></figure>
<figure><img src="docs/design/04-desk-day.png" width="360" alt="Astrolabe, over a desk, virtual room"><figcaption>Astrolabe, over a desk, virtual room</figcaption></figure>

#### Faces, sizes and themes

<figure><img src="docs/design/05-size-large.png" width="360" alt="Astrolabe, large: 1024 × 640 (default)"><figcaption>Astrolabe, large: 1024 × 640 (default)</figcaption></figure>
<figure><img src="docs/design/06-size-compact.png" width="200" alt="Astrolabe, compact: 320 × 500 (default)"><figcaption>Astrolabe, compact: 320 × 500 (default)</figcaption></figure>
<figure><img src="docs/design/07-size-compact-ldn-ram.png" width="200" alt="Compact, Ramadan in London"><figcaption>Compact, Ramadan in London</figcaption></figure>
<figure><img src="docs/design/08-size-compact-light.png" width="200" alt="Compact, light theme"><figcaption>Compact, light theme</figcaption></figure>
<figure><img src="docs/design/09-size-large-ram.png" width="360" alt="Large, Ramadan before dawn"><figcaption>Large, Ramadan before dawn</figcaption></figure>
<figure><img src="docs/design/10-size-simple-large.png" width="360" alt="Simple face, large (option)"><figcaption>Simple face, large (option)</figcaption></figure>
<figure><img src="docs/design/11-size-simple-compact.png" width="200" alt="Simple face, compact (option)"><figcaption>Simple face, compact (option)</figcaption></figure>

#### Qibla: see your room, see the way

<figure><img src="docs/design/12-qibla-right.png" width="360" alt="Wrong way: turn right"><figcaption>Wrong way: turn right</figcaption></figure>
<figure><img src="docs/design/13-qibla-ahead.png" width="360" alt="Qibla ahead"><figcaption>Qibla ahead</figcaption></figure>
<figure><img src="docs/design/14-qibla-left.png" width="360" alt="Turn left"><figcaption>Turn left</figcaption></figure>
<figure><img src="docs/design/15-qibla-far.png" width="360" alt="Far off"><figcaption>Far off</figcaption></figure>
<figure><img src="docs/design/16-qibla-lost.png" width="360" alt="Room not recognised"><figcaption>Room not recognised</figcaption></figure>
<figure><img src="docs/design/17-qibla-level.png" width="360" alt="Head tipped"><figcaption>Head tipped</figcaption></figure>
<figure><img src="docs/design/18-qibla-panel.png" width="200" alt="From the clock window"><figcaption>From the clock window</figcaption></figure>

#### Setting Qibla, once per room

<figure><img src="docs/design/19-qset-choose.png" width="360" alt="Three ways"><figcaption>Three ways</figcaption></figure>
<figure><img src="docs/design/20-qset-mat.png" width="360" alt="1. Phone compass or prayer mat"><figcaption>1. Phone compass or prayer mat</figcaption></figure>
<figure><img src="docs/design/21-qset-sun.png" width="360" alt="2. The sun"><figcaption>2. The sun</figcaption></figure>
<figure><img src="docs/design/22-qset-north.png" width="360" alt="3. North"><figcaption>3. North</figcaption></figure>
<figure><img src="docs/design/23-qset-saved.png" width="360" alt="Saved"><figcaption>Saved</figcaption></figure>

#### Adhan and notifications

<figure><img src="docs/design/24-adhan-compact.png" width="200" alt="Adhan playing, compact"><figcaption>Adhan playing, compact</figcaption></figure>
<figure><img src="docs/design/25-adhan-fajr.png" width="200" alt="Fajr"><figcaption>Fajr</figcaption></figure>
<figure><img src="docs/design/26-adhan-large.png" width="360" alt="Iftar = Maghrib, large"><figcaption>Iftar = Maghrib, large</figcaption></figure>
<figure><img src="docs/design/27-adhan-over-app.png" width="360" alt="While you are in another app"><figcaption>While you are in another app</figcaption></figure>
<figure><img src="docs/design/28-notifications.png" width="200" alt="Notifications"><figcaption>Notifications</figcaption></figure>
<figure><img src="docs/design/29-missed.png" width="200" alt="After the headset was asleep"><figcaption>After the headset was asleep</figcaption></figure>

#### Placing it

<figure><img src="docs/design/30-place-1.png" width="200" alt="1. Grab"><figcaption>1. Grab</figcaption></figure>
<figure><img src="docs/design/31-place-2.png" width="200" alt="2. Put it on a wall"><figcaption>2. Put it on a wall</figcaption></figure>
<figure><img src="docs/design/32-place-3.png" width="200" alt="3. Choose a size"><figcaption>3. Choose a size</figcaption></figure>
<figure><img src="docs/design/33-place-honest.png" width="200" alt="What stays, honestly"><figcaption>What stays, honestly</figcaption></figure>

#### First run

<figure><img src="docs/design/34-first-1.png" width="200" alt="Welcome"><figcaption>Welcome</figcaption></figure>
<figure><img src="docs/design/35-first-2.png" width="200" alt="Location"><figcaption>Location</figcaption></figure>
<figure><img src="docs/design/36-first-2b.png" width="200" alt="Quest's own question"><figcaption>Quest's own question</figcaption></figure>
<figure><img src="docs/design/37-first-3.png" width="200" alt="Alerts"><figcaption>Alerts</figcaption></figure>
<figure><img src="docs/design/38-first-done.png" width="200" alt="Summary"><figcaption>Summary</figcaption></figure>

#### Location search

<figure><img src="docs/design/39-loc-list.png" width="200" alt="Location"><figcaption>Location</figcaption></figure>
<figure><img src="docs/design/40-loc-result.png" width="200" alt="Search result"><figcaption>Search result</figcaption></figure>
<figure><img src="docs/design/41-loc-none.png" width="200" alt="Not found"><figcaption>Not found</figcaption></figure>
<figure><img src="docs/design/42-loc-denied.png" width="200" alt="Location refused"><figcaption>Location refused</figcaption></figure>

#### Settings

<figure><img src="docs/design/43-set-root.png" width="200" alt="Settings"><figcaption>Settings</figcaption></figure>
<figure><img src="docs/design/44-set-method.png" width="200" alt="Calculation method"><figcaption>Calculation method</figcaption></figure>
<figure><img src="docs/design/45-set-asr.png" width="200" alt="Asr"><figcaption>Asr</figcaption></figure>
<figure><img src="docs/design/46-set-alerts.png" width="200" alt="Alerts"><figcaption>Alerts</figcaption></figure>
<figure><img src="docs/design/47-set-alert-one.png" width="200" alt="One prayer's alert"><figcaption>One prayer's alert</figcaption></figure>
<figure><img src="docs/design/48-set-ramadan.png" width="200" alt="Ramadan"><figcaption>Ramadan</figcaption></figure>
<figure><img src="docs/design/49-set-display.png" width="200" alt="Display"><figcaption>Display</figcaption></figure>
<figure><img src="docs/design/50-set-general.png" width="200" alt="General"><figcaption>General</figcaption></figure>
<figure><img src="docs/design/51-set-light.png" width="200" alt="Settings, light"><figcaption>Settings, light</figcaption></figure>

#### Support MuslimSalat

<figure><img src="docs/design/52-sup-about.png" width="200" alt="Settings › About"><figcaption>Settings › About</figcaption></figure>
<figure><img src="docs/design/53-sup-screen.png" width="200" alt="Support MuslimSalat"><figcaption>Support MuslimSalat</figcaption></figure>
<figure><img src="docs/design/54-sup-partial.png" width="200" alt="One tip unavailable"><figcaption>One tip unavailable</figcaption></figure>
<figure><img src="docs/design/55-sup-pending.png" width="200" alt="Pending"><figcaption>Pending</figcaption></figure>
<figure><img src="docs/design/56-sup-failed.png" width="200" alt="Failed"><figcaption>Failed</figcaption></figure>
<figure><img src="docs/design/57-sup-thanks.png" width="200" alt="Thank you"><figcaption>Thank you</figcaption></figure>
<figure><img src="docs/design/58-sup-hidden.png" width="200" alt="No products"><figcaption>No products</figcaption></figure>

#### Updates and notices

<figure><img src="docs/design/59-upd-available.png" width="200" alt="New version"><figcaption>New version</figcaption></figure>
<figure><img src="docs/design/60-upd-required.png" width="200" alt="Crucial update"><figcaption>Crucial update</figcaption></figure>
<figure><img src="docs/design/61-upd-notice.png" width="200" alt="Notice"><figcaption>Notice</figcaption></figure>

#### Offline and errors

<figure><img src="docs/design/62-err-offline.png" width="200" alt="Offline"><figcaption>Offline</figcaption></figure>
<figure><img src="docs/design/63-err-first-offline.png" width="200" alt="First start, offline"><figcaption>First start, offline</figcaption></figure>
<figure><img src="docs/design/64-err-expired.png" width="200" alt="Saved times ran out"><figcaption>Saved times ran out</figcaption></figure>
<figure><img src="docs/design/65-err-notif.png" width="200" alt="Notifications refused"><figcaption>Notifications refused</figcaption></figure>
<figure><img src="docs/design/66-err-alarm.png" width="200" alt="Exact alarms refused"><figcaption>Exact alarms refused</figcaption></figure>
