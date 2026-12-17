"""Render assets/verbs.png (3840x2160) from verbs.json, in the style of the demo video.

Run from anywhere on Windows: uv run --no-project --with pillow tools/render_poster.py
"""
import json
from pathlib import Path

import render_demo as demo

ROOT = Path(__file__).resolve().parent.parent
VERBS = json.loads((ROOT / "verbs.json").read_text(encoding="utf-8"))
REPO = "github.com/florinbarbisch/xqc-spinner-verbs"
PER_COLUMN, GLYPHS = 11, "✢*✶✻✽✻✶*"

demo.layout(61, 17, 27.5)
im = demo.backdrop("xQc spinner verbs", "", "for Claude Code")
d = demo.ImageDraw.Draw(im)
for i, v in enumerate(VERBS):
    col, row = divmod(i, PER_COLUMN)
    demo.put(d, 4 + row, col * 29, GLYPHS[i % len(GLYPHS)], demo.ORANGE)
    demo.put(d, 4 + row, col * 29 + 2, v["verb"] + "…", demo.ORANGE)
demo.put(d, 15.8, 0, REPO, demo.GRAY)
im.save(ROOT / "assets" / "verbs.png", optimize=True)
