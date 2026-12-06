# Adhan recordings

| File | Used for | Notes |
|---|---|---|
| `app/src/main/res/raw/adhan.mp3` | Dhuhr, Asr, Maghrib, Isha (and the Settings preview of them) | Played from 8.8 s to 211.8 s; the file has silence at both ends. |
| `app/src/main/res/raw/adhan_fajr.mp3` | The Fajr prayer only | 4 min 2 s, 96 kbps, no tags or cover. Has "as-salatu khayrun min an-nawm". Played whole. |

The Suhoor and Imsak chimes, reminders and Iftar are not adhans and never use the Fajr recording (`core/Recording.kt`).

## Provenance (repository only; not for the app or store text)

The Fajr recording is "Athan Al-fajer - Malek chebae.mp3" from the abodehq/Athan-MP3 collection. No licence is stated
there. The owner confirmed on 6 December 2026 that we have the rights to use it, and cleaned the file (trimmed it and
stripped its tags). Do not put this note in the app, the store listing or the privacy policy.
