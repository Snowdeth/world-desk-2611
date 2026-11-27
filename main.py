"""News of Thursday 26 November 2026 in one image.

A front page for a day that was mostly armed: two tankers ablaze in the Strait of Hormuz, missiles over
Riyadh, a threatened offensive in Gaza, Russian strikes on Ukraine and an EU summit split over money for
Kyiv. World, science, business and tech run beneath them.

Standard library only, drawn with this folder's own raster painter, so it runs in the grader's bare
python:3.13-slim with no network and no Pillow. No fetched asset and no image model: every mark is code.
"""

from __future__ import annotations

import os
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import raster  # noqa: E402

# The grader reads /output/entry.png. Run outside a container, /output is often unwritable, so the
# directory is probed once and the page lands beside the script instead of failing.
_ROOT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
try:
    _ROOT.mkdir(parents=True, exist_ok=True)
    _ROOT.joinpath(".probe").write_bytes(b"")
    _ROOT.joinpath(".probe").unlink()
except OSError:
    _ROOT = Path(__file__).resolve().parent
OUT = _ROOT / "entry.png"

W, H = 1024, 1024

NAVY = (20, 26, 38)
INK = (26, 26, 26)
GREY = (98, 98, 96)
RULE = (58, 58, 56)
PAPER = (243, 240, 232)
RED = (168, 36, 30)
FLAME = (238, 142, 46)
WARM = (252, 214, 156)
SEA = (24, 44, 62)

BODY: list[str] = ["........"]
HEAD: list[str] = ["......"] * 6


def wrap(s: str, font: list[str], width: int) -> list[str]:
    """Break a line to a pixel width, word by word."""
    words, lines, line = s.split(), [], ""
    for word in words:
        trial = f"{line} {word}".strip()
        if raster.Canvas.measure(trial, font) <= width or not line:
            line = trial
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def para(c: raster.Canvas, x: int, y: int, s: str, font, width: int, rgb=INK, lead: int = 16) -> int:
    """Draw a wrapped paragraph and return the y under it."""
    for line in wrap(s, font, width):
        c.text(x, y, line, font, rgb)
        y += lead
    return y


def hull(c: raster.Canvas, x: int, y: int, length: int, height: int, dark=(14, 22, 30)) -> None:
    """A tanker's profile: raked bow, deck, hull block and the superstructure aft."""
    c.polygon([(x, y), (x + length, y), (x + length + height * 0.6, y + height), (x + length * 0.1, y + height)], dark)
    c.rect(x + int(length * 0.05), y + int(height * 0.55), x + int(length * 0.95), y + height, dark)
    c.rect(x + int(length * 0.76), y - int(height * 0.8), x + int(length * 0.9), y, dark)


def flame(c: raster.Canvas, cx: int, base: int, w: int, hh: int) -> None:
    for reach, tone in ((1.0, RED), (0.7, FLAME), (0.4, WARM)):
        ah, aw = hh * reach, w * reach
        c.polygon([(cx - aw / 2, base), (cx - aw * 0.33, base - ah * 0.42), (cx, base - ah),
                   (cx + aw * 0.33, base - ah * 0.42), (cx + aw / 2, base)], tone)


def smoke(c: raster.Canvas, cx: int, base: int, size: int) -> None:
    for i, (dx, dy, k) in enumerate(((0, 0, 1.0), (14, -26, 1.2), (30, -56, 1.45))):
        shade = 96 - i * 18
        c.ellipse(cx + dx, base + dy, int(size * k), int(size * k * 0.78), (shade, shade - 6, shade - 12))


def read_heads() -> dict[str, list[str]]:
    """The headline cells: one line per character, its rows joined by slashes."""
    out: dict[str, list[str]] = {}
    for line in (Path(__file__).resolve().parent / "fonts" / "head.txt").read_text().splitlines():
        if not line or line.startswith("#") or " " not in line:
            continue
        ch, _, cells = line.partition(" ")
        rows = cells.split("/")
        if rows and rows[0]:
            out[ch] = rows
    return out


def build() -> raster.Canvas:
    c = raster.Canvas(W, H, PAPER)

    # masthead
    c.rect(0, 0, W, 132, NAVY)
    c.text(28, 14, "THE WORLD DESK", BODY, WARM)
    c.text(28, 44, "THURSDAY 26 NOVEMBER 2026", HEAD, (255, 255, 255))
    c.text(30, 100, "One day, five continents  ·  the events of the day as reported that day", BODY, (186, 196, 208))
    c.text(W - 28, 20, "NO. 26", HEAD, WARM, right=True)

    # lead picture: the Strait of Hormuz
    top = 132
    c.text(28, top + 8, "STRAIT OF HORMUZ", BODY, WARM)
    sky_top, sea_top = top + 34, top + 236
    c.vgrad(0, sky_top, W, sea_top, (34, 44, 62), (184, 162, 154))
    c.rect(0, sea_top, W, sea_top + 92, SEA)
    for y in range(sea_top + 8, sea_top + 92, 22):
        c.hline(20 + (y * 37) % 90, 300 + (y * 53) % 420, y, (34, 58, 78), 2)

    hull(c, 96, sea_top - 20, 300, 30)
    hull(c, 590, sea_top - 6, 322, 32, (18, 26, 34))
    for x, base in ((250, sea_top - 18), (700, sea_top - 4), (172, sea_top - 16), (760, sea_top - 2)):
        flame(c, x, base, 46, 96 if x < 500 else 80)
    smoke(c, 250, sky_top + 52, 14)
    smoke(c, 700, sky_top + 60, 16)
    c.text(30, sea_top + 58, "Two tankers hit mines and burned north of Oman, one carrying 2 million barrels",
           BODY, (214, 226, 236))

    # lead story
    y = sea_top + 104
    for line in ("OIL AT RISK AS TWO", "TANKERS BURN IN HORMUZ"):
        c.text(28, y, line, HEAD, INK)
        y += 30
    y = para(c, 28, y + 4, "Iran's Revolutionary Guard said two 'violating' tankers struck naval mines off "
                           "Khasab. A supertanker carrying more than 2 million barrels was abandoned ablaze.",
             BODY, W - 56)
    col_top = y + 10

    # left column
    y = para(c, 28, col_top, "Houthi missiles fired at Riyadh were intercepted by the Saudi-led coalition; "
                             "drones were brought down over the Eastern Province.", BODY, 296)
    y += 8
    c.hline(28, 328, y, RULE, 2)
    y += 8
    c.text(28, y, "GAZA", BODY, RED)
    para(c, 28, y + 18, "Israel's defence minister threatened a new offensive displacing a million people, "
                        "after strikes killed 10, among them a Hamas commander.", BODY, 296)

    # centre column
    cx = 356
    c.text(cx, col_top, "EUROPE SPLITS OVER", HEAD, INK)
    c.text(cx, col_top + 30, "KYIV'S MONEY", HEAD, INK)
    y = para(c, cx, col_top + 64, "A Brussels summit ran long with no breakthrough on funding Ukraine.",
             BODY, 300)
    y = para(c, cx, y + 8, "Trump and NATO's Rutte urged Moscow not to widen the war; five died in a drone "
                           "strike.", BODY, 300)
    c.hline(cx, cx + 300, y + 8, RULE, 2)
    c.text(cx, y + 16, "\"PULL BACK ALL", HEAD, RED)
    c.text(cx, y + 46, "MILITARY AGGRESSION\"", HEAD, RED)
    c.text(cx, y + 80, "- the US president, on Russia", BODY, GREY)

    # right rail
    rx = 692
    c.vline(rx - 22, col_top, H - 138, RULE, 2)
    y = col_top

    def brief(yy: int, kicker: str, head: str, line: str) -> int:
        c.text(rx, yy, kicker, BODY, RED)
        yy = para(c, rx, yy + 15, head, BODY, 306, INK, 15)
        yy = para(c, rx, yy + 3, line, BODY, 306, GREY, 14)
        c.hline(rx, W - 28, yy + 6, (196, 192, 182))
        return yy + 14

    y = brief(y, "TAX", "Brazil, China and the EU call US tariffs baseless", "A joint rebuke; markets fell.")
    y = brief(y, "BRITAIN", "Poundland collapses, 11,000 jobs at risk", "The year's largest retail failure.")
    y = brief(y, "SPACE", "SpaceX cleared for a million orbital data centres", "Satellites to host AI computing.")
    y = brief(y, "HEALTH", "Alzheimer's drug slows memory in an early trial", "A tau candidate showed promise.")

    # footer strip
    fy = H - 138
    c.rect(0, fy, W, fy + 76, (232, 228, 218))
    c.text(28, fy + 8, "ALSO ON THE DAY", BODY, RED)
    para(c, 28, fy + 24, "A fuel tanker crash on a Cairo highway killed 31  ·  NATO flew AWACS over Poland "
                         "after three Russians were accused of spying  ·  Kim Jong Un vowed more nuclear weapons  ·  "
                         "Shenzhou-24 flew the first foreign astronaut to Tiangong  ·  nine miners died in West Java  ·  "
                         "Serbia set a snap election", BODY, W - 56, lead=14)

    c.rect(0, H - 56, W, H, NAVY)
    c.text(28, H - 44, "THE WORLD DESK  ·  26 NOVEMBER 2026", BODY, WARM)
    c.text(W - 28, H - 44, "COMPILED 27 NOVEMBER 2026", BODY, (150, 162, 178), right=True)
    return c


def main() -> None:
    global BODY, HEAD
    raster.GLYPHS = raster.glyphs("body.txt")
    raster.GLYPHS.setdefault(" ", ["." * 8] * 13)  # the space's head reads blank, so it is set here
    raster.GLYPHS.update(read_heads())
    BODY = raster.GLYPHS[" "]
    raster.GLYPHS.update({k: v for k, v in raster.glyphs("head.txt").items() if k not in raster.GLYPHS})
    HEAD = raster.GLYPHS["A"]

    page = build()
    page.save_png(OUT)
    print(f"wrote {OUT} {page.w}x{page.h} at {datetime.now(timezone.utc).isoformat(timespec='seconds')}")


if __name__ == "__main__":
    main()
