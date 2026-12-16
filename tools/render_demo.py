"""Render assets/xqc-spinner-demo.mp4 and assets/demo.gif: a scripted Claude Code session.

Font, cell size, colors and timing are copied from a real Claude Code 2.1.350 session
in Windows Terminal. Run from anywhere on Windows, with ffmpeg on PATH:
uv run --no-project --with pillow tools/render_demo.py
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONTS = Path("C:/Windows/Fonts")
W, H, FPS, SS = 1920, 1080, 30, 2
COLS, ROWS = 54, 11
CW = W * SS / (COLS + 3)
CH = CW * 2
X0, Y0 = CW * 1.5, (H * SS - ROWS * CH) / 2
BG, TEXT, GRAY, ORANGE, SHINE, RULE, BAR, YELLOW = (
    "#0a0c0a", "#ffffff", "#a8a8a8", "#d77757", "#eb9f7f", "#888888", "#323232", "#ffc107")
FONT = ImageFont.truetype(str(FONTS / "CascadiaMono.ttf"), CW / 0.5859375)
SYMBOL = ImageFont.truetype(str(FONTS / "seguisym.ttf"), CW / 0.5859375 * 0.92)
BASE = CH * 0.76
TICK, GLYPHS = 0.112, "··✢*✶✻✽✽✻✶*✢"
TOKENS_PER_SECOND = 285
PROMPT1 = "GET EVERYBODY BACK TO WORK BEFORE I GET REALLY MAD"
PROMPT2 = "RUN GIT. WHATEVER THE FUCK GIT IS"
VERBS = ["Megacooking", "Swarming that bitch", "Stealing their workers", "Not pinching for pennies", "Hallucinating",
         "Token smashing", "Melting water", "Visualizationing", "Draining the local pond"]
START, HOLD = 0.8, 1.8
TALK, SEND2 = START + 2 * HOLD + 0.5, START + 3 * HOLD
END = START + len(VERBS) * HOLD


def put(d, row, col, text, color):
    for i, ch in enumerate(text):
        if ch == " ":
            continue
        x, y = X0 + (col + i) * CW, Y0 + row * CH + BASE
        if ch in "·✢✶✻✽⏵":
            d.text((x + CW / 2, Y0 + (row + (.5 if ch == "·" else .45)) * CH), ch, font=SYMBOL if ch != "·" else FONT, fill=color, anchor="mm")
        else:
            d.text((x, y), ch, font=FONT, fill=color, anchor="ls")


def rule(d, row):
    y = Y0 + (row + .5) * CH
    d.rectangle((X0, y - CW * .035, X0 + COLS * CW, y + CW * .035), fill=RULE)


def bar(d, row, text, color=TEXT):
    d.rectangle((X0, Y0 + row * CH, X0 + COLS * CW, Y0 + (row + 1) * CH), fill=BAR)
    put(d, row, 0, "❯", GRAY)
    put(d, row, 2, text, color)


def short(n):
    return f"{n / 1000:.1f}k" if n >= 1000 else str(int(n))


def spoken(text, t, rate=0.07):
    words = text.split(" ")
    return " ".join(words[:max(0, int(t / rate))])


def frame(t):
    im = Image.new("RGB", (W * SS, H * SS), BG)
    d = ImageDraw.Draw(im)
    tick = int(max(0, t - START) / TICK)
    now = tick * TICK
    typed, blink = "", t % 1.06 < .53
    working = t >= START
    if not working:
        typed = PROMPT1
    else:
        rows = 1 if t < SEND2 else 3
        bar(d, 3 - rows + 1, PROMPT1)
        if t >= SEND2:
            bar(d, 3, PROMPT2, GRAY if t < SEND2 + 1 else TEXT)  # gray while queued, as in the real app
        if TALK <= t < SEND2:
            typed = spoken(PROMPT2, t - TALK)
        i = min(len(VERBS) - 1, int((t - START) / HOLD))
        label = VERBS[i] + "…"
        put(d, 5, 0, GLYPHS[tick % len(GLYPHS)], ORANGE)
        put(d, 5, 2, label, ORANGE)
        shine = len(label) + 2 - int(now / .2) % (len(label) + 12)
        for k in range(shine, shine + 3):
            if 0 <= k < len(label):
                put(d, 5, 2 + k, label[k], SHINE)
        if now > .4:
            put(d, 5, 3 + len(label), f"({int(now)}s · ↓ {short(now * TOKENS_PER_SECOND)} tokens)", GRAY)
    rule(d, 7)
    put(d, 8, 0, "❯", TEXT if typed else GRAY)
    put(d, 8, 2, typed, TEXT)
    if typed or blink:
        x = X0 + (2 + len(typed)) * CW
        d.rectangle((x, Y0 + 8 * CH + CH * .06, x + CW * .07, Y0 + 9 * CH - CH * .06), fill=TEXT)
    rule(d, 9)
    put(d, 10, 2, "⏵⏵ auto mode on", YELLOW)
    if working:
        n = min(128, max(1, round(128 ** min(1, now / 1.5))))
        put(d, 10, 18, f"· ← {n} agent{'s' * (n > 1)}", GRAY)
    return im.resize((W, H), Image.LANCZOS)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        for s in sys.argv[2:]:
            frame(float(s)).save(f"{sys.argv[1]}_{s}.png")
        sys.exit()
    out = Path(__file__).resolve().parent.parent / "assets"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "12", "-pix_fmt", "yuv420p",
                           "-movflags", "+faststart", str(out / "xqc-spinner-demo.mp4")], stdin=subprocess.PIPE)
    for n in range(int(END * FPS)):
        ff.stdin.write(frame(n / FPS).tobytes())
    ff.stdin.close()
    assert ff.wait() == 0
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(out / "xqc-spinner-demo.mp4"), "-vf",
                    "fps=15,scale=1200:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=64[p];[b][p]paletteuse=dither=none",
                    str(out / "demo.gif")], check=True)
