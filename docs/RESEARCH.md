# Horizon OS research (checked 6 December 2026)

What Meta Quest allows for a placed prayer clock. "Unverified" means it needs a real headset.

## Windows and placement

- Horizon OS 2.1 (February 2026): apps, windows and panels snap to nearby walls.
  2.9 (rolled out from 19 October 2026): windows launch spatially, a Window manager arranges up to three, snapping is
  "more reliable", and **the stand-alone Anchor option was removed**.
  [Release notes](https://www.meta.com/help/quest/172903867975450/). Newest listed: 2.10 (9 November 2026).
- Horizon OS v81 (October 2025) windows pinned with Anchor survived a reboot
  ([UploadVR](https://www.uploadvr.com/quest-v81-new-immersive-home-window-anchoring-quickplay/)).
  **Whether placement survives a restart after 2.9 is unverified.**
- Window sizes: default 1024 × 640 dp (landscape) or 400 × 640; smallest 320 × 500; largest 1600 × 960. Meta VR Glasses
  show dp larger; design 360 to 1280 dp wide.
  [Features overview](https://developers.meta.com/horizon/documentation/android-apps/features-overview).
- Layout SDK spatial windows are opaque and anchored to the main window; the OS decides final placement
  ([anchors](https://developers.meta.com/horizon/documentation/android-apps/meta-vr-layout-anchors)). Not used in 1.0.
- Meta Spatial SDK is immersive. A developer reported on 10 November 2026 (unanswered) that SDK 0.15.0 only discovers
  spaces: no create / save / erase of app anchors
  ([forum](https://communityforums.atmeta.com/questions-and-discussions-26/spatial-sdk-persistent-spatial-anchors-create-save-load-roadmap-182234)).
  MRUK walls from the system room scan have UUIDs, so a later "wall mode" could hang the clock off a scanned wall
  (needs `USE_SCENE`, `USE_ANCHOR_API`). Only one immersive app runs at a time.

## Alerts

- Background audio: Meta documents Media3 `MediaSession` + `MediaSessionService` foreground service + MediaStyle, with
  system media controls (features overview above).
- `SCHEDULE_EXACT_ALARM` / `USE_EXACT_ALARM` appear on neither the
  [prohibited](https://developers.meta.com/horizon/resources/permissions-prohibited/) nor the
  [review](https://developers.meta.com/horizon/resources/permissions-review-required/) list.
  **Alarm reliability while closed, asleep or off-head is unverified**; No Meta page on it was found.
- Review required: `POST_NOTIFICATIONS` (Meta says to use dashboard User Notifications, which are server-sent),
  `RECEIVE_BOOT_COMPLETED`, `WAKE_LOCK`.
- Prohibited: `ACCESS_NOTIFICATION_POLICY` (no DND break-through), `ACCESS_BACKGROUND_LOCATION`,
  `SYSTEM_ALERT_WINDOW` (no overlays), `START_FOREGROUND_SERVICES_FROM_BACKGROUND`.
- On-device alternative to Android notifications: Platform SDK `Notifications.deviceNotification()` (toast + feed).
  Needs the Platform SDK and app ID; with the "Mixed ages" group, using the Platform SDK brings in the Get Age Category API.
- **Unverified:** how local Android notifications look on Horizon OS, whether pop-ups or audio appear over an
  immersive app, whether media notifications are exempt from the notification permission there.

## Location and Qibla

- `LocationManager` with Wi-Fi positioning, no GPS, foreground only
  ([Location API](https://developers.meta.com/horizon/documentation/native/android/move-location/)). No Google services.
- No compass: a third-party library
  ([expo-horizon](https://github.com/software-mansion-labs/expo-horizon/blob/main/expo-horizon-location/README.md))
  reports no magnetometer and no orientation sensors for 2D apps. No Meta statement found. A window app also gets no
  head pose or own position, so it cannot draw an arrow into the room (see "Knowing which way the wearer faces").

## Knowing which way the wearer faces (Qibla indicator)

- A 2D window gets no head pose. An immersive activity does: Spatial SDK `Scene.getViewerPose()`
  ([reference](https://developers.meta.com/horizon/reference/spatial-sdk/v0.15.0/com_meta_spatial_runtime_scene/)), with
  [passthrough](https://developers.meta.com/horizon/documentation/android-apps/spatial-sdk/spatial-sdk-passthrough/)
  (`scene.enablePassthrough(true)`, skybox hidden).
- [Hybrid apps](https://developers.meta.com/horizon/documentation/android-apps/spatial-sdk/hybrid-apps-overview/): one APK
  with a 2D activity (`com.oculus.intent.category.2D`, `VR_HOME_LAUNCHER`, `OVERLAY_LAUNCHER`) and an immersive one
  (`...category.VR`); `metavr:uses-metavr-sdk minSdkVersion="69" targetSdkVersion="207"`. Panel to immersive:
  `finishAndRemoveTask()`. Back to Home: `CATEGORY_HOME` intent with `extra_launch_in_home_pending_intent`.
  **Unverified: whether the clock window comes back to its wall.** Targets API 34.
- Saving the direction: native OpenXR spatial anchors (`XR_FB_spatial_entity`, `_storage`, `_query`; set STORABLE, save,
  find by UUID; manifest `com.oculus.permission.USE_ANCHOR_API`)
  ([persist](https://developers.meta.com/horizon/documentation/native/android/openxr-lsa-persist-content/)). Meta's pages
  differ on the save call's name (`xrSaveSpaceFB` / `xrSaveSpacesMETA`): check the headers.
- Spatial SDK 0.15.0 has `SpatialFeature.registerRequiredOpenXRExtensions()`
  ([reference](https://developers.meta.com/horizon/reference/spatial-sdk/v0.15.0/com_meta_spatial_core_spatialfeature/))
  and experimental `getOpenXrInstanceHandle()`, `getOpenXrSessionHandle()`, `getOpenXrGetInstanceProcAddrHandle()`.
  So a small JNI file can create, save and locate one anchor per room. **Untested; first thing to prove on a headset.**
- Fallback: MRUK scene walls ([doc](https://developers.meta.com/horizon/documentation/android-apps/spatial-sdk/spatial-sdk-mruk/)):
  needs Space Setup and the `USE_SCENE` runtime permission; store the angle relative to a wall UUID.
- Sun setup: azimuth computed on device; offered between 3° and 60° altitude (proposal). London 6 December 11:00:
  azimuth 168°, altitude 15°. North setup: magnetic declination needs the World Magnetic Model (NOAA, public domain).

## Tips (SPEC §8) and age group

- [Platform SDK IAP](https://developers.meta.com/horizon/documentation/android-apps/ps-iap/) (Meta recommends it over the
  Billing Compatibility SDK for an app with no Play Billing code): `getProductsBySku`, `launchCheckoutFlow`,
  `getViewerPurchases`, `consumePurchase`. Unconsumed consumables are refunded after 3 days.
- Data Use Checkup must request **User ID** and **In-app purchases and/or downloadable content**; without it buying fails
  even for test users. An APK must be uploaded first.
- [Add-ons](https://developers.meta.com/horizon/resources/add-ons-setup/): SKU letters, digits, periods, dashes,
  underscores; paid ones need a financial account and linked payee.
- [Age group](https://developers.meta.com/horizon/resources/age-groups/): only Mixed ages must integrate Get Age Category
  (within 30 days of self-certification). Teens and adults (13+) need not.
- Testing: Meta test users and Meta's published test cards only.

## Store and packaging

- [Manifest rules](https://developers.meta.com/horizon/resources/publish-mobile-manifest) (30 November 2026):
  minSdk 32 recommended (29-34), targetSdk 34 (2D-only may use 34-37), `installLocation` auto, launch activity
  `excludeFromRecents="true"`, `com.oculus.supportedDevices` = `quest2|questpro|quest3|quest3s|vrglasses`,
  `android.hardware.vr.headtracking` omitted or `required="false"` for 2D apps.
- Testing without a headset: Android emulator, and Meta Spatial Simulator (`metavr ssim`)
  ([porting guide](https://developers.meta.com/horizon/documentation/android-apps/port-an-existing-app/)).
  The Immersive Web Emulator is for WebXR only.
- PWA / TWA route ([packaging](https://developers.meta.com/horizon/documentation/web/pwa-packaging)) rejected: no way
  for a closed web page to schedule an alert offline.

## Lessons from Global Quran VR (Quest)

- Signing key outside every repo (`~/.gq-signing/quest-vr/` there; proposed `~/.ms-signing/quest/` here); never print it.
- Build 1 failed VRC.Quest.Functional.1 (crash / unresponsive, no detail). So: never a blank first screen, never block
  on network or permission, a clear offline first run.
- The Data Use Checkup was rejected when the privacy policy said "we collect nothing" while a feature handled data.
  Keep the policy and the checkup saying the same thing: place sent to muslimsalat.com, server logs, deletion route.
- Age group self-certification, store sign-in and submit are the user's. Release is a separate step after approval.
- `android:allowBackup="false"` (their build scan flagged it).

## Found on the live server (6 December 2026)

- `https://muslimsalat.com/api/apps.json` is not deployed: it answers as an unknown place (`status_valid: 0`).
  The app must treat a body without `platforms` as a failed check.
- `https://muslimsalat.com/privacy` is not a privacy page: it shows times for a place called "Privacy".
- Place search "manchester" answers with city and state "Greater Manchester".
- London Ramadan 2027: `imsak` equals `fajr`; Jakarta: 10 minutes earlier.
