"""Render assets/xqc-spinner-demo.mp4 and assets/demo.gif: a scripted Claude Code session.

Cell size, colors and timing are copied from a real Claude Code 2.1.350 session.
The window around it is drawn in macOS style. Run from anywhere on Windows, with ffmpeg on PATH:
uv run --no-project --with pillow tools/render_demo.py
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

FONTS = Path("C:/Windows/Fonts")
W, H, FPS, SS = 1920, 1080, 30, 2
BG, TEXT, GRAY, ORANGE, SHINE, RULE, BAR, YELLOW = (
    "#141312", "#ffffff", "#a8a8a8", "#d77757", "#eb9f7f", "#888888", "#323232", "#ffc107")
LOGO = [" ▐▛███▛█", "▝▜██████▀", " ▝▝   ▝▝"]
QUADRANTS = {"█": "abcd", "▐": "bd", "▛": "abc", "▜": "abd", "▝": "b", "▀": "ab"}
TICK, GLYPHS = 0.112, "··✢*✶✻✽✽✻✶*✢"
TOKENS_PER_SECOND = 285
PROMPT1 = "GET EVERYBODY BACK TO WORK BEFORE I GET REALLY MAD"
PROMPT2 = "INSTALL OR RUN GIT, WHATEVER THE FUCK GIT IS"
VERBS = ["Megacooking", "Swarming that bitch", "Stealing their workers", "Not pinching for pennies", "Hallucinating",
         "Token smashing", "Melting water", "Visualizationing", "Draining the local pond"]
TALK1, RATE1 = 0.3, 0.18  # slow enough to read along, so nobody is still reading when the verbs start
START, HOLD = TALK1 + RATE1 * len(PROMPT1.split()) + 0.6, 1.8
RATE2 = 0.12
TALK2, SEND2 = START + 2 * HOLD + 0.3, START + 3 * HOLD
END = START + len(VERBS) * HOLD


def layout(cols, rows, cell):
    """Set the window size in character cells. render_poster.py uses this too."""
    global COLS, CW, CH, WIN_W, WIN_H, WX, WY, X0, Y0, U, FONT, SYMBOL, BOLD, TITLE, BASE
    COLS, CW, CH, U = cols, cell * SS, cell * 2 * SS, cell * SS / 30
    WIN_W, WIN_H = (cols + 3) * CW, 100 * U + rows * CH
    WX, WY = (W * SS - WIN_W) / 2, (H * SS - WIN_H) / 2
    X0, Y0, BASE = WX + CW * 1.5, WY + 74 * U, CH * 0.76
    FONT = ImageFont.truetype(str(FONTS / "CascadiaMono.ttf"), CW / 0.5859375)
    SYMBOL = ImageFont.truetype(str(FONTS / "seguisym.ttf"), CW / 0.5859375 * 0.92)
    TITLE = ImageFont.truetype(str(FONTS / "seguisb.ttf"), 25 * U)
    BOLD = ImageFont.truetype(str(FONTS / "CascadiaMono.ttf"), CW / 0.5859375)
    BOLD.set_variation_by_axes([700])


def backdrop(name, version, plan):
    """The parts that never change: wallpaper, window and header."""
    glow = Image.new("RGB", (W // 8, H // 8), "#1b1210")
    d = ImageDraw.Draw(glow)
    d.ellipse((-60, -70, 130, 90), fill="#a3553b")
    d.ellipse((130, 60, 300, 210), fill="#5e2d22")
    d.ellipse((150, -60, 270, 40), fill="#3a211c")
    im = glow.filter(ImageFilter.GaussianBlur(38)).resize((W * SS, H * SS), Image.BICUBIC)
    noise = Image.effect_noise((W * SS, H * SS), 5).convert("RGB")
    im = ImageChops.add(im, noise, 1, -128)
    shadow = Image.new("L", (W // 2, H // 2), 0)
    k = 1 / (2 * SS)
    ImageDraw.Draw(shadow).rounded_rectangle((WX * k, WY * k + 8, (WX + WIN_W) * k, (WY + WIN_H) * k + 8), 10, fill=170)
    shadow = shadow.filter(ImageFilter.GaussianBlur(12)).resize(im.size, Image.BICUBIC)
    im.paste(Image.new("RGB", im.size, "#000000"), (0, 0), shadow)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((WX, WY, WX + WIN_W, WY + WIN_H), 20 * U, fill=BG, outline="#4a4542", width=round(U))
    for i, color in enumerate(("#ff5f57", "#febc2e", "#28c840")):
        x, y, r = WX + (34 + i * 32) * U, WY + 31 * U, 9.5 * U
        d.ellipse((x - r, y - r, x + r, y + r), fill=color)
    d.text((WX + WIN_W / 2, WY + 31 * U), "claude", font=TITLE, fill="#9b9692", anchor="mm")
    for row, line in enumerate(LOGO):
        for col, ch in enumerate(line):
            for q in QUADRANTS.get(ch, ""):
                x = X0 + col * CW + (q in "bd") * CW / 2
                y = Y0 + (row + .1) * CH + (q in "cd") * CH / 2
                d.rectangle((x, y, x + CW / 2 - 1, y + CH / 2 - 1), fill=ORANGE)
    d.text((X0 + 11 * CW, Y0 + .35 * CH + BASE), name, font=BOLD, fill=TEXT, anchor="ls")
    put(d, .35, 12 + len(name), version, GRAY)
    put(d, 1.35, 11, plan, GRAY)
    return im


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


def spoken(text, t, rate):
    words = text.split(" ")
    return " ".join(words[:max(0, int(t / rate))])


def frame(t):
    im = BACKDROP.copy()
    d = ImageDraw.Draw(im)
    tick = int(max(0, t - START) / TICK)
    now = tick * TICK
    typed, blink = "", t % 1.06 < .53
    working = t >= START
    if not working:
        typed = spoken(PROMPT1, t - TALK1, RATE1)
    else:
        rows = 1 if t < SEND2 else 3
        bar(d, 7 - rows, PROMPT1)
        if t >= SEND2:
            bar(d, 6, PROMPT2, GRAY if t < SEND2 + 1 else TEXT)  # gray while queued, as in the real app
        if TALK2 <= t < SEND2:
            typed = spoken(PROMPT2, t - TALK2, RATE2)
        i = min(len(VERBS) - 1, int((t - START) / HOLD))
        label = VERBS[i] + "…"
        put(d, 8, 0, GLYPHS[tick % len(GLYPHS)], ORANGE)
        put(d, 8, 2, label, ORANGE)
        shine = len(label) + 2 - int(now / .2) % (len(label) + 12)
        for k in range(shine, shine + 3):
            if 0 <= k < len(label):
                put(d, 8, 2 + k, label[k], SHINE)
        if now > .4:
            put(d, 8, 3 + len(label), f"({int(now)}s · ↓ {short(now * TOKENS_PER_SECOND)} tokens)", GRAY)
    rule(d, 10)
    put(d, 11, 0, "❯", TEXT if typed else GRAY)
    put(d, 11, 2, typed, TEXT)
    if typed or blink:
        x = X0 + (2 + len(typed)) * CW
        d.rectangle((x, Y0 + 11 * CH + CH * .06, x + CW * .07, Y0 + 12 * CH - CH * .06), fill=TEXT)
    rule(d, 12)
    put(d, 13, 2, "⏵⏵ auto mode on", YELLOW)
    if working:
        n = min(128, max(1, round(128 ** min(1, now / 1.5))))
        put(d, 13, 18, f"· ← {n} agent{'s' * (n > 1)}", GRAY)
    return im.resize((W, H), Image.LANCZOS)


if __name__ == "__main__":
    layout(54, 14, 30)
    BACKDROP = backdrop("Claude Code", "v2.1.350", "Opus 5.5 · Claude Max")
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
                    "fps=12,scale=1100:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=160[p];[b][p]paletteuse=dither=bayer:bayer_scale=4",
                    str(out / "demo.gif")], check=True)
