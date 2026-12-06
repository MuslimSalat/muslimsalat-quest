# MuslimSalat for Meta Quest

A prayer clock you place in your room (on a wall, over a desk) in mixed reality. It counts down to the next prayer and
calls the adhan while the headset is awake. It follows the shared spec in [`../SPEC.md`](../SPEC.md), especially §9.

**Status (6 December 2026): design waiting for approval. There is no app code yet.**

- Mockups, feature list, stack, platform limits and open decisions: https://claude.ai/artifact/1k3pLBRJjpiqoYBU2UxznA
- Platform research with sources: [docs/RESEARCH.md](docs/RESEARCH.md)
- Mockup source: `python3 design/build.py` writes `design/index.html` (reads brand art from `../../v5`, read-only).
  `design/index.html#shot-<board id>` shows one board alone at its real size, for the PNG export after approval.

Proposed, not yet approved: a native Kotlin / Jetpack Compose 2D window app, package `com.muslimsalat.quest`,
signing key in `~/.ms-signing/quest/` (outside every repo, never printed or committed).

## Approved design

None yet. When the design is approved, record here (SPEC §6): the date, the artifact link, the feature list as approved,
every decision with the answer, and one checked PNG per board in `docs/design/`.
