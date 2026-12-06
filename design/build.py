#!/usr/bin/env python3
"""Builds design/index.html, the MuslimSalat Meta Quest design (static mockups).

    python3 design/build.py

Brand art is read from the server repo (../../v5, read-only) and inlined.
Open index.html#shot-<board id> to see one board alone at its real size (for PNG export).
"""
import base64, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
V5 = os.path.join(HERE, "..", "..", "..", "v5", "internal", "web", "static")

import page, boards  # noqa: E402

def data_uri(rel, mime):
    with open(os.path.join(V5, rel), "rb") as f:
        return f"data:{mime};base64," + base64.b64encode(f.read()).decode()

def main():
    art = {"icon": data_uri("icon-192.png", "image/png")}
    for n in ("body", "rete", "kaaba", "needle", "hub", "throne"):
        art[n] = data_uri(f"qibla/{n}.webp", "image/webp")
    out = os.path.join(HERE, "index.html")
    with open(out, "w") as f:
        f.write(page.render(art, boards.sections()))
    print(out, os.path.getsize(out), "bytes")

if __name__ == "__main__":
    main()
