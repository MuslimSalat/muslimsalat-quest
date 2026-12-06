# MuslimSalat for Meta Quest

A prayer clock you place in your room (on a wall, over a desk) in mixed reality. It counts down to the next prayer and
calls the adhan while the headset is awake. It follows the shared spec in [`../SPEC.md`](../SPEC.md), especially §8 and §9.

**Status (6 December 2026): second design published, waiting for approval. There is no app code yet.**

- Mockups, feature list, stack, platform limits and open decisions: https://claude.ai/artifact/1k3pLBRJjpiqoYBU2UxznA
- Platform research with sources: [docs/RESEARCH.md](docs/RESEARCH.md)
- Mockup source: `python3 design/build.py` writes `design/index.html` (reads brand art from `../../v5`, read-only).
  `design/astro.py` draws the astrolabe clock and the see-through Qibla.
  `design/index.html#shot-<board id>` shows one board alone at its real size, for the PNG export after approval.

Direction given by the user on the first design: the **astrolabe** of the logo is the main face and the Qibla look, the
Qibla is **see-through** (the room stays visible), and the plain clock is kept as a **separate option**.

Proposed, not yet approved: one native Kotlin app (2D window clock in Jetpack Compose, a short see-through Qibla view in
Meta Spatial SDK with a saved room anchor, Meta Platform SDK for tips), package `com.muslimsalat.quest`, signing key in
`~/.ms-signing/quest/` (outside every repo, never printed or committed).

## Approved design

None yet. When the design is approved, record here (SPEC §6): the date, the artifact link, the feature list as approved,
every decision with the answer, and one checked PNG per board in `docs/design/`.
