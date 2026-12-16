"""Render assets/demo.mp4, demo.gif and verbs.png from verbs.json.

Run from the repo root on Windows: uv run --no-project --with pillow tools/render_demo.py
Needs ffmpeg on PATH.
"""
import json
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
VERBS = json.loads((ROOT / "verbs.json").read_text(encoding="utf-8"))
REPO = "github.com/florinbarbisch/xqc-spinner-verbs"
FONTS = Path("C:/Windows/Fonts")
W, H, FPS = 1280, 720, 30
BG, WIN, EDGE = "#0e0e0f", "#19191b", "#34343a"
TEXT, DIM, ORANGE = "#ececec", "#8b8b93", "#d97757"
GLYPHS = "·✢✳✶✻✽✻✶✳✢"
SHOWN = ["Megacooking", "Mass swarming", "Zerging", "Token smashing", "Visualizationing",
         "Melting water", "Draining the local pond", "Not pinching for pennies",
         "Stealing their workers", "Repopulating the workstations", "Hallucinating"]


def mono(size):
    return ImageFont.truetype(str(FONTS / "CascadiaMono.ttf"), size)


def symbol(size):
    return ImageFont.truetype(str(FONTS / "seguisym.ttf"), size)


def clock(s):
    h, m, s = s // 3600, s // 60 % 60, s % 60
    return f"{h}:{m:02}:{s:02}" if h else f"{m}:{s:02}"


def window(w=W, h=H):
    im = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((36, 32, w - 36, h - 32), 18, fill=WIN, outline=EDGE, width=2)
    for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840")):
        d.ellipse((62 + i * 28, 54, 78 + i * 28, 70), fill=c)
    return im, d


def spinner(d, x, y, tick, label, size):
    d.text((x + size * .45, y + size * .62), GLYPHS[tick % len(GLYPHS)], font=symbol(size), fill=ORANGE, anchor="mm")
    d.text((x + size * 1.2, y), label + "…", font=mono(size), fill=ORANGE)


def frames():
    prompt = "build me a roblox game. make no mistakes"
    by_name = {v["verb"]: v for v in VERBS}
    typing = 42
    for f in range(typing + 12):
        im, d = window()
        n = min(len(prompt), round(f / typing * len(prompt)))
        d.text((80, 130), "> " + prompt[:n] + ("█" if f // 8 % 2 == 0 else ""), font=mono(32), fill=TEXT)
        yield im
    per, total = 36, 36 * len(SHOWN)
    for f in range(total):
        v = by_name[SHOWN[f // per]]
        p = f / total
        im, d = window()
        d.text((80, 130), "> " + prompt, font=mono(32), fill=DIM)
        spinner(d, 80, 262, f // 4, v["verb"], 48)
        agents = max(1, round(128 ** p))
        tokens = 1.2 * (8340 / 1.2) ** p
        d.text((138, 336), f"↓ {tokens:,.1f}k tokens · {agents} agent{'s' if agents > 1 else ''}", font=mono(26), fill=DIM)
        d.line((138, 426, 138, 530), fill=ORANGE, width=4)
        d.text((164, 420), "“" + v["quote"] + "”", font=mono(30), fill=TEXT)
        d.text((164, 486), f"xQc, {clock(v['t'])}, youtu.be/{v['video']}", font=mono(24), fill=DIM)
        d.text((80, 622), "every verb has a timestamp", font=mono(24), fill=DIM)
        yield im
    for f in range(75):
        im, d = window()
        spinner(d, 80, 220, f // 4, "21 xQc spinner verbs", 48)
        d.text((138, 310), "for Claude Code. all sourced.", font=mono(32), fill=TEXT)
        d.text((138, 420), REPO, font=mono(28), fill=TEXT)
        yield im


def poster():
    im, d = window(1600, 900)
    d.text((90, 110), "xQc spinner verbs for Claude Code", font=mono(44), fill=TEXT)
    for i, v in enumerate(VERBS):
        col, row = divmod(i, 11)
        spinner(d, 90 + col * 730, 210 + row * 52, i, v["verb"], 31)
    d.text((90, 808), REPO, font=mono(26), fill=DIM)
    im.save(ASSETS / "verbs.png")


mp4 = ASSETS / "demo.mp4"
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                       "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p",
                       "-movflags", "+faststart", str(mp4)], stdin=subprocess.PIPE)
for frame in frames():
    ff.stdin.write(frame.tobytes())
ff.stdin.close()
assert ff.wait() == 0
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp4), "-vf",
                "fps=12,scale=860:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=64[p];[b][p]paletteuse=dither=none",
                str(ASSETS / "demo.gif")], check=True)
poster()
