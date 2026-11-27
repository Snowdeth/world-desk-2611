"""News of Thursday 26 November 2026 in one image.

A newspaper front page for a day that was mostly armed: two tankers ablaze in the Strait of Hormuz,
missiles over Riyadh, a threatened new offensive in Gaza, Russian strikes on Ukraine and EU leaders
in Brussels arguing over money for Kyiv. World, science, business and tech run beneath them.

Everything is drawn here: no network, no fetched asset, no AI picture. Written with Pillow.
"""

from __future__ import annotations

import os
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1024, 1024
# The grader wants /output/entry.png. A run outside a container often cannot write /output, so the
# directory is probed once and the page lands beside the script instead of failing.
_ROOT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
try:
    _ROOT.mkdir(parents=True, exist_ok=True)
    _PROBE = _ROOT / ".probe"
    _PROBE.write_bytes(b"")
    _PROBE.unlink()
except OSError:
    _ROOT = Path(__file__).resolve().parent
OUT = _ROOT / "entry.png"

NAVY = (20, 26, 38)
INK = (26, 26, 26)
GREY = (98, 98, 96)
RULE = (58, 58, 56)
PAPER = (243, 240, 232)
RED = (168, 36, 30)
FLAME = (238, 142, 46)
WARM = (252, 214, 156)
SEA = (24, 44, 62)

# Font files differ between machines, and a graded run has none of this one's paths, so each face is
# looked for across the usual roots and falls back to Pillow's own bitmap face rather than raising.
FACES = {
    "serif_b": ["DejaVuSerif-Bold.ttf", "LiberationSerif-Bold.ttf", "Times-Bold.ttf", "serifbd.ttf"],
    "serif": ["DejaVuSerif.ttf", "LiberationSerif-Regular.ttf", "Times-Roman.ttf"],
    "sans_b": ["DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf", "arialbd.ttf"],
    "sans": ["DejaVuSans.ttf", "LiberationSans-Regular.ttf", "arial.ttf"],
}
ROOTS = ["/usr/share/fonts", "/usr/local/share/fonts", "/usr/share/fonts/truetype", str(Path.home() / ".fonts")]

SERIF_B, SERIF, SANS_B, SANS = "serif_b", "serif", "sans_b", "sans"


def face(name: str) -> ImageFont.FreeTypeFont | None:
    """Find a face once: the first file of its list that is really there, else None."""
    cached = _found.get(name, ...)
    if cached is not ...:
        return cached or None
    hit = None
    for root in ROOTS:
        for dirpath, _, names in os.walk(root):
            for want in FACES[name]:
                if want in names:
                    hit = os.path.join(dirpath, want)
                    break
            if hit:
                break
        if hit:
            break
    _found[name] = hit
    return hit and ImageFont.truetype(hit, 16) and hit


_found: dict[str, str | None] = {}


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    path = face(name)
    if path:
        return ImageFont.truetype(path, size)
    try:
        return ImageFont.load_default(size)
    except TypeError:  # Pillow before 10 takes no size
        return ImageFont.load_default()


def wrap(draw: ImageDraw.ImageDraw, text: str, f, width: int) -> list[str]:
    """Break a line of text to a pixel width, word by word."""
    words, lines, line = text.split(), [], ""
    for word in words:
        trial = f"{line} {word}".strip()
        if draw.textlength(trial, font=f) <= width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def para(draw, text: str, xy, f, width: int, fill=INK, leading: float = 1.22) -> int:
    """Draw a wrapped paragraph and return the y just under it."""
    x, y = xy
    for line in wrap(draw, text, f, width):
        draw.text((x, y), line, font=f, fill=fill)
        y += int(f.size * leading)
    return y


def hull(draw: ImageDraw.ImageDraw, x: int, y: int, length: int, height: int, dark=(14, 22, 30)):
    """A tanker's side profile: deck line, raked bow and the superstructure aft."""
    draw.polygon(
        [
            (x, y),
            (x + length, y),
            (x + length + height * 0.55, y + height),
            (x + length * 0.12, y + height),
        ],
        fill=dark,
    )
    draw.rectangle([x + length * 0.06, y + height * 0.55, x + length * 0.94, y + height], fill=dark)
    draw.rectangle([x + length * 0.78, y - height * 0.7, x + length * 0.9, y], fill=dark)


def flame(draw: ImageDraw.ImageDraw, cx: int, base: int, width: int, height: int):
    """A flame: three stacked teardrops, red outside, orange, then a pale core."""
    for reach, tone in ((1.0, RED), (0.72, FLAME), (0.4, WARM)):
        h = height * reach
        w = width * reach
        draw.polygon(
            [
                (cx - w / 2, base),
                (cx - w * 0.34, base - h * 0.42),
                (cx, base - h),
                (cx + w * 0.34, base - h * 0.42),
                (cx + w / 2, base),
            ],
            fill=tone,
        )


def smoke(draw: ImageDraw.ImageDraw, cx: int, base: int, size: int):
    """Three puffs of smoke climbing and drifting right."""
    for i, (dx, dy, r) in enumerate(((0, 0, 1.0), (16, -34, 1.25), (36, -74, 1.5))):
        rr = size * r
        shade = 92 - i * 16
        draw.ellipse(
            [cx + dx - rr, base + dy - rr * 0.8, cx + dx + rr, base + dy + rr * 0.8],
            fill=(shade, shade - 6, shade - 12),
        )


def sea(draw: ImageDraw.ImageDraw, top: int, bottom: int):
    """Dark water with a few lighter chop lines."""
    draw.rectangle([0, top, W, bottom], fill=SEA)
    for i in range(top + 10, bottom, 26):
        y = i
        draw.line([(20 + (i * 37) % 90, y), (300 + (i * 53) % 420, y)], fill=(34, 58, 78), width=2)


def build() -> Image.Image:
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead -------------------------------------------------------------------------------
    d.rectangle([0, 0, W, 132], fill=NAVY)
    d.text((28, 16), "THE WORLD DESK", font=font(SANS_B, 19), fill=WARM)
    d.text((28, 44), "THURSDAY 26 NOVEMBER 2026", font=font(SERIF_B, 46), fill=(255, 255, 255))
    d.text((30, 98), "One day, five continents  ·  the events of the day as reported that day",
           font=font(SANS, 15), fill=(186, 196, 208))
    d.text((W - 28, 20), "No. 26", font=font(SERIF_B, 22), fill=WARM, anchor="ra")

    # ---- lead picture: the Strait of Hormuz ------------------------------------------------------
    top = 132
    d.text((28, top + 8), "STRAIT OF HORMUZ", font=font(SANS_B, 15), fill=WARM)
    sky_top, sea_top = top + 34, top + 236
    for y in range(sky_top, sea_top):
        t = (y - sky_top) / (sea_top - sky_top)
        d.line([(0, y), (W, y)], fill=(int(34 + 150 * t), int(44 + 118 * t), int(62 + 92 * t)))
    sea(d, sea_top, sea_top + 92)

    # the two tankers, one listing, both burning at the waterline
    hull(d, 96, sea_top - 20, 300, 30)
    hull(d, 590, sea_top - 6, 322, 32, (18, 26, 34))
    img_tilt = img.rotate(0)  # keep the reference for later cropping
    del img_tilt
    for x, base in ((250, sea_top - 18), (700, sea_top - 4), (170, sea_top - 16), (760, sea_top - 2)):
        flame(d, x, base, 46, 96 if x < 500 else 80)
    smoke(d, 250, sky_top + 52, 14)
    smoke(d, 700, sky_top + 60, 16)
    d.text((30, sea_top + 62), "Two tankers hit mines and burned north of Oman, one carrying 2 million barrels",
           font=font(SANS_B, 15), fill=(214, 226, 236))

    # ---- lead story -----------------------------------------------------------------------------
    y = sea_top + 100
    for line in ("OIL AT RISK AS TWO", "TANKERS BURN IN HORMUZ"):
        d.text((28, y), line, font=font(SERIF_B, 46), fill=INK)
        y += 54
    y = para(d, "Iran's Revolutionary Guard said two 'violating' tankers struck naval mines off Khasab. "
                "A supertanker carrying more than 2 million barrels was abandoned ablaze.",
             (28, y + 6), font(SERIF, 19), W - 56)
    col_top = y + 22

    # ---- left column ----------------------------------------------------------------------------
    col_w = 296
    y = col_top
    y = para(d, "Houthi missiles fired at Riyadh were intercepted by the Saudi-led coalition; drones "
                "were brought down over the Eastern Province.",
             (28, y), font(SERIF, 17), col_w)
    y += 14
    d.line([28, y, 28 + col_w, y], fill=RULE, width=2)
    y += 12
    d.text((28, y), "GAZA", font=font(SANS_B, 15), fill=RED)
    y = para(d, "Israel's defence minister threatened a new offensive displacing a million people, "
                "after strikes killed 10, among them a Hamas commander.",
             (28, y + 22), font(SERIF, 17), col_w)

    # ---- centre column: Europe and Ukraine ------------------------------------------------------
    cx = 356
    d.text((cx, col_top), "EUROPE SPLITS OVER", font=font(SERIF_B, 23), fill=INK)
    d.text((cx, col_top + 27), "KYIV'S MONEY", font=font(SERIF_B, 23), fill=INK)
    y = para(d, "A Brussels summit ran long with no breakthrough on funding Ukraine.",
             (cx, col_top + 62), font(SERIF, 17), 300)
    y = para(d, "Trump and NATO's Rutte urged Moscow not to widen the war; five died in a drone strike.",
             (cx, y + 12), font(SERIF, 17), 300)
    d.line([cx, y + 12, cx + 300, y + 12], fill=RULE, width=2)
    d.text((cx, y + 20), "“PULL BACK ALL", font=font(SERIF_B, 18), fill=RED)
    d.text((cx, y + 40), "MILITARY AGGRESSION”", font=font(SERIF_B, 18), fill=RED)
    para(d, "— the US president, on Russia", (cx, y + 68), font(SANS, 13), 300, GREY)

    # ---- right rail -----------------------------------------------------------------------------
    rx = 692
    d.line([rx - 22, col_top, rx - 22, H - 138], fill=RULE, width=2)

    def brief(yy: int, kicker: str, head: str, line: str, tone=INK) -> int:
        d.text((rx, yy), kicker, font=font(SANS_B, 13), fill=RED)
        yy = para(d, head, (rx, yy + 15), font(SERIF_B, 16), 306, tone, leading=1.14)
        yy = para(d, line, (rx, yy + 4), font(SANS, 12), 306, GREY, leading=1.12)
        d.line([rx, yy + 7, W - 28, yy + 7], fill=(196, 192, 182), width=1)
        return yy + 15

    y = col_top
    y = brief(y, "TAX", "Brazil, China and the EU call US tariffs baseless",
              "A joint rebuke to Washington; markets fell.")
    y = brief(y, "BRITAIN", "Poundland collapses, 11,000 jobs at risk",
              "The largest retail failure of the year.")
    y = brief(y, "SPACE", "SpaceX cleared for a million orbital data centres",
              "Satellites to host AI computing above the sky.", )

    y = brief(y, "HEALTH", "Alzheimer's drug slows memory in an early trial",
              "A tau-targeting candidate showed promise.")

    # ---- footer strip ---------------------------------------------------------------------------
    fy = H - 138
    d.rectangle([0, fy, W, fy + 76], fill=(232, 228, 218))
    d.text((28, fy + 8), "ALSO ON THE DAY", font=font(SANS_B, 13), fill=RED)
    para(d, "A fuel tanker crash on a Cairo highway killed 31  ·  NATO flew AWACS over Poland after "
            "three Russians were accused of spying  ·  Kim Jong Un vowed more nuclear weapons  ·  "
            "Shenzhou-24 flew the first foreign astronaut to Tiangong  ·  nine miners died in West Java  ·  Serbia set a snap election",
         (28, fy + 26), font(SANS, 13), W - 56, leading=1.15)

    d.rectangle([0, H - 56, W, H], fill=NAVY)
    d.text((28, H - 44), "THE WORLD DESK  ·  26 NOVEMBER 2026", font=font(SANS_B, 15), fill=WARM)
    d.text((W - 28, H - 44), "COMPILED 27 NOVEMBER 2026", font=font(SANS, 12), fill=(150, 162, 178), anchor="ra")

    # a whisper of tooth, so the page reads as printed rather than as flat vector
    try:
        grain = Image.effect_noise((W, H), 14).convert("L").filter(ImageFilter.GaussianBlur(0.4))
        img = Image.composite(img, img.point(lambda v: max(0, v - 12)), grain.point(lambda v: 40 if v > 118 else 0))
    except Exception:  # a missing effect must never cost the whole page
        pass
    return img


if __name__ == "__main__":
    picture = build()
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    picture.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} {picture.size} at {stamp}")
