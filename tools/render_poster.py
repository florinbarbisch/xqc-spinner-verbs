"""Render assets/verbs.png from verbs.json.

Run from the repo root on Windows: uv run --no-project --with pillow tools/render_poster.py
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
VERBS = json.loads((ROOT / "verbs.json").read_text(encoding="utf-8"))
REPO = "github.com/florinbarbisch/xqc-spinner-verbs"
FONTS = Path("C:/Windows/Fonts")
BG, WIN, EDGE = "#0e0e0f", "#19191b", "#34343a"
TEXT, DIM, ORANGE = "#ececec", "#8b8b93", "#d97757"
GLYPHS = "·✢✳✶✻✽✻✶✳✢"


def mono(size):
    return ImageFont.truetype(str(FONTS / "CascadiaMono.ttf"), size)


def symbol(size):
    return ImageFont.truetype(str(FONTS / "seguisym.ttf"), size)


def window(w, h):
    im = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((36, 32, w - 36, h - 32), 18, fill=WIN, outline=EDGE, width=2)
    for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840")):
        d.ellipse((62 + i * 28, 54, 78 + i * 28, 70), fill=c)
    return im, d


def spinner(d, x, y, tick, label, size):
    d.text((x + size * .45, y + size * .62), GLYPHS[tick % len(GLYPHS)], font=symbol(size), fill=ORANGE, anchor="mm")
    d.text((x + size * 1.2, y), label + "…", font=mono(size), fill=ORANGE)


def poster():
    im, d = window(1600, 900)
    d.text((90, 110), "xQc spinner verbs for Claude Code", font=mono(44), fill=TEXT)
    for i, v in enumerate(VERBS):
        col, row = divmod(i, 11)
        spinner(d, 90 + col * 730, 210 + row * 52, i, v["verb"], 31)
    d.text((90, 808), REPO, font=mono(26), fill=DIM)
    im.save(ASSETS / "verbs.png")


poster()
