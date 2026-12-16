"""Replay the Claude Code screen in this terminal with scripted verbs, quotes and numbers.

Layout, colors and timing are copied from a real Claude Code 2.1.350 session.
Run from anywhere in a terminal that is 68 columns wide: python tools/play_demo.py
"""
import json
import math
import random
import sys
import time
from pathlib import Path

W, TICK = 68, 0.112
GLYPHS = "··✢*✶✻✽✽✻✶*✢"
PROMPT = "build me a roblox game. make no mistakes"
ORDER = ["Megacooking", "Swarming that bitch", "Repopulating the workstations", "Zerging", "Token smashing",
         "Visualizationing", "Hypercooking", "Stealing their workers", "Melting water", "Not pinching for pennies",
         "Hallucinating", "Draining the local pond"]
VERBS = {v["verb"]: v for v in json.loads((Path(__file__).resolve().parent.parent / "verbs.json").read_text(encoding="utf-8"))}


def c(color, text, bold=False):
    r, g, b = (int(color[i:i + 2], 16) for i in (0, 2, 4))
    return f"\x1b[{'1;' if bold else ''}38;2;{r};{g};{b}m{text}\x1b[0m"


def bg(text, color="323232"):
    r, g, b = (int(color[i:i + 2], 16) for i in (0, 2, 4))
    return f"\x1b[48;2;{r};{g};{b}m" + text.replace("\x1b[0m", f"\x1b[0m\x1b[48;2;{r};{g};{b}m") + "\x1b[0m"


GRAY, ORANGE = "a8a8a8", "d77757"
BLACK = "\x1b[48;2;0;0;0m"
RULE = c("888888", "─" * W)


def header(model, cwd):
    o = "\x1b[38;2;215;119;87m"
    return [f"{o} ▐{BLACK}▛███▛█\x1b[0m   \x1b[1mClaude Code\x1b[0m " + c(GRAY, "v2.1.350"),
            f"{o}▝▜{BLACK}█████\x1b[0m{o}█▀\x1b[0m  " + c(GRAY, model),
            f"{o} ▝▝   ▝▝\x1b[0m   " + c(GRAY, cwd), "", ""]


def draw(lines, cursor):
    out = "\x1b[?2026h\x1b[?25l" + "".join(f"\x1b[{i + 1};1H\x1b[0m\x1b[K{l}\x1b[0m" for i, l in enumerate(lines))
    sys.stdout.write(out + f"\x1b[J\x1b[{cursor[0] + 1};{cursor[1] + 1}H\x1b[?25h\x1b[?2026l")
    sys.stdout.flush()


def working(head, tick, verb, stats, tip, agents):
    level = round(0xa8 + 12.5 * (1 - math.cos(2 * math.pi * tick * TICK / 2)))
    think = f"{level:02x}" * 3
    spin = c(ORANGE, f"{GLYPHS[tick % len(GLYPHS)]} {verb}… ")
    if stats:
        assert len(verb) + len(stats) + 18 <= W, (verb, stats)
        spin += c(GRAY, f"({stats} · ") + c(think, "thinking") + c(GRAY, ")")
    body = head + [bg(c(GRAY, "❯ ") + c("ffffff", PROMPT) + " " * (W - 2 - len(PROMPT))), "", spin]
    if tip:
        assert len(tip) + 5 <= W, tip
        body.append(c(GRAY, "  ⎿  " + tip))
    body += ["", RULE]
    row = len(body)
    body += [c(GRAY, "❯ "), RULE, "  " + c(GRAY, f"⏸ manual mode on · esc to interrupt · ← {agents} agent{'s' * (agents > 1)}")]
    draw(body, (row, 2))


def short(n):
    for div, unit in ((1e6, "m"), (1e3, "k")):
        if n >= div:
            return f"{n / div:.1f}{unit}"
    return str(round(n))


def clock(s):
    h, m, s = s // 3600, s // 60 % 60, s % 60
    return f"{h}:{m:02}:{s:02}" if h else f"{m}:{s:02}"


def main():
    sys.stdout.reconfigure(encoding="utf-8", newline="")
    sys.stdout.write("\x1b[?1049h\x1b[2J")
    head = header("Opus 5.5 · Claude Max", "C:\\dev\\roblox-game")
    for n in range(len(PROMPT) + 1):
        foot = "  " + c(GRAY, "⏸ manual mode on" + (" · ? for shortcuts" if n == 0 else ""))
        draw(head + [RULE, "❯ " + PROMPT[:n], RULE, foot], (6, 2 + n))
        time.sleep(0.4 if n == 0 else 0.032 * random.uniform(.5, 1.6))
    time.sleep(0.3)
    holds = [16 if v in (ORDER[0], ORDER[-1]) else 11 if v == ORDER[1] else 8 for v in ORDER]
    total, tick = sum(holds), 0
    t = time.perf_counter()
    for verb, hold in zip(ORDER, holds):
        v = VERBS[verb]
        for _ in range(hold):
            p = tick / total
            secs = int(1 + 598 * p ** 2)
            took = f"{secs // 60}m {secs % 60}s" if secs >= 60 else f"{secs}s"
            stats = "" if tick < 4 else f"{took} · ↓ {short(18 * (8.34e6 / 18) ** p)} tokens"
            quote = v["quote"].removesuffix(" on my tokens").replace("open up a bunch of sub agents and ", "")
            working(head, tick, verb, stats, f"“{quote}” (xQc, {clock(v['t'])})", max(1, round(128 ** p)))
            tick += 1
            t += TICK
            time.sleep(max(0, t - time.perf_counter()))
    time.sleep(1)
    sys.stdout.write("\x1b[?1049l")


main()
