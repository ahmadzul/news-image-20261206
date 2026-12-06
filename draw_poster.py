#!/usr/bin/env python3
"""Draw "The World Today" — a 1024x1024 newspaper poster of Sunday 6 December 2026.

Fresh, original code written for the make.fun news-image-20261206 bounty.
All illustrations are flat vector-style shapes drawn with Pillow primitives;
no photos, no copied artwork. Run: python3 draw_poster.py [out_path]
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (26, 26, 26)
RED = (163, 22, 33)
MUTED = (107, 101, 88)
RULE = (60, 56, 48)
CELL_BG = (255, 253, 247)
CELL_LINE = (216, 210, 194)
SKY = (178, 214, 235)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text):
    f = font(SANS_B, 13)
    draw.text((x, y), text, font=f, fill=RED)
    return y + 19


# ---------------------------------------------------------------- illustrations
def ill_flag_scales(d, x, y, w, h):
    """US flag on a pole above a small scales-of-justice motif."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 210), outline=CELL_LINE)
    # flag pole
    d.line([x + 18, y + 12, x + 18, y + h - 30], fill=(90, 80, 60), width=4)
    d.ellipse([x + 14, y + 8, x + 22, y + 16], fill=(200, 170, 60))
    fx, fy, fw, fh = x + 24, y + 14, 150, 78
    for i in range(7):
        col = (178, 34, 52) if i % 2 == 0 else (250, 250, 250)
        d.rectangle([fx, fy + i * fh // 7, fx + fw, fy + (i + 1) * fh // 7], fill=col)
    d.rectangle([fx, fy, fx + 62, fy + fh * 4 // 7], fill=(28, 48, 96))
    for r in range(3):
        for c in range(4):
            d.ellipse([fx + 8 + c * 14, fy + 8 + r * 12, fx + 14 + c * 14, fy + 14 + r * 12],
                      fill=(255, 255, 255))
    # scales of justice
    cy = y + h - 52
    d.line([x + w // 2, cy - 26, x + w // 2, cy + 22], fill=INK, width=4)
    d.line([x + w // 2 - 42, cy - 26, x + w // 2 + 42, cy - 26], fill=INK, width=4)
    for sgn in (-1, 1):
        px = x + w // 2 + sgn * 42
        d.line([px, cy - 26, px, cy - 2], fill=INK, width=3)
        d.polygon([(px - 20, cy), (px + 20, cy), (px, cy + 20)], fill=(200, 170, 60),
                  outline=INK)
    d.ellipse([x + w // 2 - 6, cy - 34, x + w // 2 + 6, cy - 22], fill=(200, 170, 60),
              outline=INK)
    d.rectangle([x + w // 2 - 26, cy + 22, x + w // 2 + 26, cy + 28], fill=INK)


def ill_tunnel(d, x, y, w, h):
    """Expressway tunnel arch, truck, flames and smoke."""
    d.rectangle([x, y, x + w, y + h], fill=(52, 52, 58), outline=CELL_LINE)
    d.pieslice([x + 6, y + 6, x + w - 6, y + h + 40], 180, 360, fill=(30, 30, 34))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 116, 108))
    d.line([x + 8, y + h - 26, x + w - 8, y + h - 26], fill=(240, 200, 60), width=3)
    # truck
    tx, ty = x + 18, y + h - 66
    d.rectangle([tx, ty, tx + 62, ty + 28], fill=(200, 70, 40))
    d.rectangle([tx + 62, ty + 8, tx + 82, ty + 28], fill=(70, 110, 160))
    d.ellipse([tx + 8, ty + 26, tx + 20, ty + 38], fill=INK)
    d.ellipse([tx + 58, ty + 26, tx + 70, ty + 38], fill=INK)
    # flames above the cargo
    for i, (fx, fy, s) in enumerate([(tx + 8, ty - 26, 16), (tx + 26, ty - 34, 20),
                                     (tx + 46, ty - 24, 14)]):
        col = [(255, 200, 40), (255, 120, 20), (255, 200, 40)][i]
        d.polygon([(fx, fy + s), (fx + s // 2, fy), (fx + s, fy + s)], fill=col)
    # smoke puffs
    for cx, cy, r in [(x + w - 30, y + 22, 12), (x + w - 52, y + 14, 9), (x + w - 14, y + 34, 8)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 150, 150))


def ill_mine(d, x, y, w, h):
    """Mountains, mine entrance and a pickaxe."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 196, 160), outline=CELL_LINE)
    d.polygon([(x, y + h), (x + 34, y + 26), (x + 74, y + h)], fill=(150, 118, 82))
    d.polygon([(x + 48, y + h), (x + 92, y + 14), (x + w, y + h)], fill=(120, 94, 64))
    d.polygon([(x + 84, y + 26), (x + 92, y + 14), (x + 100, y + 26)], fill=(255, 255, 255))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(96, 74, 50))
    d.pieslice([x + w // 2 - 26, y + h - 62, x + w // 2 + 26, y + h - 6], 180, 360,
               fill=(30, 24, 18))
    # gold nuggets near the entrance
    for gx, gy in [(x + w - 18, y + 16), (x + w - 34, y + 30), (x + w - 10, y + 34),
                   (x + 16, y + h - 44), (x + 30, y + h - 36)]:
        d.ellipse([gx - 4, gy - 4, gx + 4, gy + 4], fill=(230, 190, 60))


def ill_jet(d, x, y, w, h):
    """Jet over the sea and a small unmanned rescue boat."""
    d.rectangle([x, y, x + w, y + h], fill=SKY, outline=CELL_LINE)
    d.ellipse([x + w - 30, y + 10, x + w - 6, y + 34], fill=(255, 236, 150))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(38, 90, 130))
    for wx in range(x, x + w, 22):
        d.arc([wx, y + h - 30, wx + 22, y + h - 14], 200, 340, fill=(255, 255, 255), width=3)
    # jet silhouette
    jx, jy = x + 16, y + 26
    d.polygon([(jx, jy + 12), (jx + 58, jy + 12), (jx + 78, jy + 18), (jx + 58, jy + 24),
               (jx, jy + 24)], fill=(70, 74, 80))
    d.polygon([(jx + 30, jy + 12), (jx + 40, jy - 2), (jx + 48, jy + 12)], fill=(70, 74, 80))
    d.polygon([(jx + 30, jy + 24), (jx + 40, jy + 38), (jx + 48, jy + 24)], fill=(70, 74, 80))
    d.polygon([(jx + 58, jy + 16), (jx + 72, jy + 12), (jx + 72, jy + 24)], fill=(96, 100, 106))
    # drone boat
    bx, by = x + w - 62, y + h - 52
    d.polygon([(bx, by + 10), (bx + 44, by + 10), (bx + 38, by + 22), (bx + 6, by + 22)],
              fill=(240, 240, 240), outline=INK)
    d.rectangle([bx + 14, by, bx + 30, by + 10], fill=(220, 60, 40))
    d.line([bx + 22, by, bx + 22, by - 14], fill=INK, width=3)
    d.ellipse([bx + 19, by - 18, bx + 25, by - 12], fill=RED)


def ill_tents(d, x, y, w, h):
    """Flooded tent camp in the rain."""
    d.rectangle([x, y, x + w, y + h], fill=(196, 208, 220), outline=CELL_LINE)
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(120, 140, 170))
    d.ellipse([x + 10, y + h - 26, x + w - 10, y + h - 8], fill=(90, 120, 160))
    for tx, tc in [(x + 8, (210, 190, 140)), (x + 52, (170, 150, 110))]:
        d.polygon([(tx, y + h - 30), (tx + 26, y + h - 78), (tx + 52, y + h - 30)],
                  fill=tc, outline=INK)
        d.line([tx + 26, y + h - 78, tx + 26, y + h - 30], fill=INK, width=2)
    for rx in range(x + 6, x + w - 4, 18):
        d.line([rx, y + 10, rx - 6, y + 30], fill=(60, 110, 180), width=3)
        d.line([rx + 8, y + 44, rx + 2, y + 64], fill=(60, 110, 180), width=3)


def ill_podium(d, x, y, w, h):
    """Speaker's podium with microphones and two small flags."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 220, 204), outline=CELL_LINE)
    # flags: Qatar (maroon) and Iran (green-white-red)
    for i, (fx, cols) in enumerate([(x + 12, [(128, 0, 32)] * 3),
                                    (x + w - 44, [(0, 122, 61), (255, 255, 255), (218, 41, 28)])]):
        d.line([fx + 4, y + 12, fx + 4, y + 52], fill=INK, width=3)
        for j, c in enumerate(cols):
            d.rectangle([fx + 4, y + 12 + j * 9, fx + 30, y + 21 + j * 9], fill=c)
    # speaker: head and shoulders above the podium
    d.ellipse([x + w // 2 - 12, y + 34, x + w // 2 + 12, y + 58], fill=(214, 164, 120),
              outline=INK)
    d.pieslice([x + w // 2 - 22, y + 56, x + w // 2 + 22, y + 84], 180, 360, fill=(40, 40, 48))
    # podium
    d.polygon([(x + 30, y + h - 14), (x + 42, y + 84), (x + w - 42, y + 84),
               (x + w - 30, y + h - 14)], fill=(120, 84, 52))
    d.rectangle([x + 38, y + 78, x + w - 38, y + 86], fill=(90, 60, 36))
    d.line([x + w // 2 - 8, y + 78, x + w // 2 - 8, y + 56], fill=INK, width=3)
    d.line([x + w // 2 + 8, y + 78, x + w // 2 + 8, y + 56], fill=INK, width=3)
    d.ellipse([x + w // 2 - 12, y + 50, x + w // 2 - 4, y + 58], fill=INK)
    d.ellipse([x + w // 2 + 4, y + 50, x + w // 2 + 12, y + 58], fill=INK)


def ill_court(d, x, y, w, h):
    """Courthouse columns with a gavel."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 220, 204), outline=CELL_LINE)
    d.polygon([(x + 12, y + 34), (x + w // 2, y + 10), (x + w - 12, y + 34)], fill=(150, 140, 120),
              outline=INK)
    d.rectangle([x + 12, y + 34, x + w - 12, y + 42], fill=(120, 110, 92))
    for cx in (x + 22, x + w // 2 - 6, x + w - 34):
        d.rectangle([cx, y + 42, cx + 12, y + h - 34], fill=(240, 236, 224), outline=INK)
    d.rectangle([x + 12, y + h - 34, x + w - 12, y + h - 26], fill=(120, 110, 92))
    # gavel
    d.line([x + 20, y + h - 22, x + 52, y + h - 52], fill=(120, 80, 40), width=5)
    d.rectangle([x + 44, y + h - 58, x + 66, y + h - 42], fill=(90, 60, 30))
    d.rectangle([x + w - 58, y + h - 20, x + w - 20, y + h - 14], fill=(90, 60, 30))


def ill_goal(d, x, y, w, h):
    """Football pitch, goal net and ball."""
    d.rectangle([x, y, x + w, y + h], fill=(58, 140, 70), outline=CELL_LINE)
    for i in range(5):
        d.rectangle([x, y + i * h // 5, x + w, y + (i + 1) * h // 5],
                    fill=(58, 140, 70) if i % 2 == 0 else (66, 150, 78))
    d.rectangle([x + 12, y + 14, x + w - 12, y + 62], fill=(250, 250, 250), outline=INK)
    for gx in range(x + 12, x + w - 12, 12):
        d.line([gx, y + 14, gx, y + 62], fill=(180, 180, 180), width=1)
    for gy in range(y + 14, y + 62, 12):
        d.line([x + 12, gy, x + w - 12, gy], fill=(180, 180, 180), width=1)
    # ball
    bx, by, r = x + w // 2, y + h - 34, 20
    d.ellipse([bx - r, by - r, bx + r, by + r], fill=(255, 255, 255), outline=INK, width=2)
    d.polygon([(bx, by - 8), (bx + 8, by - 2), (bx + 5, by + 8), (bx - 5, by + 8),
               (bx - 8, by - 2)], fill=INK)
    for dx, dy in [(-16, -8), (16, -8), (0, 16)]:
        d.ellipse([bx + dx - 3, by + dy - 3, bx + dx + 3, by + dy + 3], fill=INK)


def ill_binoculars(d, x, y, w, h):
    """Binoculars over a simple map outline."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 214), outline=CELL_LINE)
    d.polygon([(x + 10, y + h - 16), (x + 30, y + 22), (x + 52, y + 44), (x + 44, y + h - 16)],
              fill=(190, 205, 180), outline=(140, 160, 130))
    d.polygon([(x + 56, y + 30), (x + 84, y + 16), (x + w - 12, y + 40), (x + w - 22, y + h - 16),
               (x + 66, y + h - 16)], fill=(190, 205, 180), outline=(140, 160, 130))
    d.ellipse([x + 52, y + 52, x + 62, y + 62], fill=RED)
    # binoculars
    for cx in (x + 30, x + w - 30):
        d.rounded_rectangle([cx - 20, y + 52, cx + 20, y + 96], radius=8, fill=(40, 44, 52),
                            outline=INK, width=2)
        d.ellipse([cx - 12, y + 58, cx + 12, y + 82], fill=(140, 190, 220), outline=INK)
    d.rectangle([x + w // 2 - 12, y + 66, x + w // 2 + 12, y + 76], fill=(40, 44, 52))


ILLUSTRATIONS = {
    "flag": ill_flag_scales, "tunnel": ill_tunnel, "mine": ill_mine, "jet": ill_jet,
    "tents": ill_tents, "podium": ill_podium, "court": ill_court, "goal": ill_goal,
    "binoculars": ill_binoculars,
}

# ---------------------------------------------------------------- stories
LEAD = {
    "kicker": "LEAD  ·  UNITED STATES",
    "headline": "FORT HOOD SHOOTER EXECUTED BY FIRING SQUAD",
    "body": ("Nidal Hasan, the former Army major who killed 13 people at Fort Hood in 2009, "
             "was executed by a 14-soldier firing squad on Saturday. He was pronounced dead at "
             "1:17 p.m. — the first U.S. military execution since 1961."),
    "ill": "flag",
}

STORIES = [
    {"kicker": "CHINA", "headline": "TUNNEL TRUCK FIRE KILLS 26 IN FUJIAN",
     "body": ("A tyre fire on a semi-trailer in the Jikeng tunnel trapped a bus behind it; "
              "22 died at the scene and 4 more in hospital."),
     "ill": "tunnel"},
    {"kicker": "PAKISTAN", "headline": "8 HOSTAGES KILLED IN RAID ON REKO DIQ MINE",
     "body": ("Militants seized about 30 workers at the copper-gold mine in Balochistan; "
              "an Australian and two South Africans are among the dead."),
     "ill": "mine"},
    {"kicker": "MIDDLE EAST", "headline": "F-16 DOWN NEAR HORMUZ; PILOT SAVED BY DRONE BOAT",
     "body": ("The jet went down on Friday near the Strait of Hormuz; an unmanned boat "
              "picked up the pilot, who is in good condition. Cause under investigation."),
     "ill": "jet"},
    {"kicker": "GAZA", "headline": "WINTER RAIN FLOODS GAZA'S TENT CAMPS",
     "body": ("Heavy storms flooded about 20,000 tents, leaving more than 1.5 million "
              "displaced people at risk of cold and disease."),
     "ill": "tents"},
    {"kicker": "DOHA", "headline": "IRAN: WE WILL HIT U.S. BASES, NOT NEIGHBOURS",
     "body": ("At the Doha Forum, FM Araghchi said Iran cannot strike U.S. soil; regional "
              "ministers reaffirmed support for mediation by Pakistan and Qatar."),
     "ill": "podium"},
    {"kicker": "UNITED STATES", "headline": "BOLTON GETS 6 MONTHS OVER CLASSIFIED NOTES",
     "body": ("Ex-Trump adviser John Bolton, 78, was sentenced on Friday for keeping "
              "classified notes; he must also pay a $2.25m fine."),
     "ill": "court"},
    {"kicker": "SPORT", "headline": "CHELSEA THRASH LIVERPOOL 3–0",
     "body": ("Goals from Caicedo, Emegha and Estêvão gave Xabi Alonso's Chelsea a thumping "
              "win over 10-man Liverpool at Stamford Bridge."),
     "ill": "goal"},
    {"kicker": "UKRAINE", "headline": "MI6: 600,000+ RUSSIAN TROOPS KILLED",
     "body": ("Spy chief Blaise Metreweli told the Doha Forum Russia has suffered over "
              "1.6 million casualties, with 50,000 a month."),
     "ill": "binoculars"},
]


def build(out_path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # outer frame
    d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=3)
    d.rectangle([20, 20, W - 21, H - 21], outline=RULE, width=1)

    # masthead
    mast = font(SERIF_B, 66)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 34), title, font=mast, fill=INK)
    d.line([60, 118, W - 60, 118], fill=INK, width=3)
    d.line([60, 122, W - 60, 122], fill=INK, width=1)

    # date bar
    date_f = font(SANS_B, 23)
    date = "SUNDAY · 6 DECEMBER 2026"
    dw = d.textlength(date, font=date_f)
    d.text(((W - dw) / 2, 132), date, font=date_f, fill=RED)
    d.line([60, 168, 380, 168], fill=RULE, width=1)
    d.line([W - 380, 168, W - 60, 168], fill=RULE, width=1)

    # ---- lead story (full width) ----
    lx, ly, lw, lh = 36, 182, W - 72, 196
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=CELL_BG, outline=CELL_LINE, width=1)
    y = ly + 12
    y = kicker(d, lx + 16, y, LEAD["kicker"])
    hf = font(SERIF_B, 27)
    lines = wrap(d, LEAD["headline"], hf, lw - 300)
    y = draw_lines(d, lines, lx + 16, y, hf, INK, 33)
    bf = font(SANS, 16)
    blines = wrap(d, LEAD["body"], bf, lw - 300)
    draw_lines(d, blines, lx + 16, y + 6, bf, (52, 52, 52), 22)
    ILLUSTRATIONS[LEAD["ill"]](d, lx + lw - 268, ly + 14, 252, lh - 28)

    # ---- grid of eight stories ----
    gx, gy = 36, 388
    cw, ch, gap = 468, 136, 12
    for i, s in enumerate(STORIES):
        cx = gx + (i % 2) * (cw + gap)
        cy = gy + (i // 2) * (ch + gap)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=CELL_BG, outline=CELL_LINE, width=1)
        ILLUSTRATIONS[s["ill"]](d, cx + 8, cy + 8, 118, ch - 16)
        tx = cx + 136
        y = cy + 9
        y = kicker(d, tx, y, s["kicker"])
        hf = font(SERIF_B, 17)
        lines = wrap(d, s["headline"], hf, cw - 146)
        y = draw_lines(d, lines, tx, y, hf, INK, 21)
        bf = font(SANS, 12.5)
        blines = wrap(d, s["body"], bf, cw - 146)
        draw_lines(d, blines, tx, y + 3, bf, (52, 52, 52), 16)

    # footer
    ff = font(SANS, 12)
    foot = "Sources: AP · Reuters · CNN · Al Jazeera · AFP · The Times  —  All events December 2026"
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, 978), foot, font=ff, fill=MUTED)

    img.save(out_path, format="PNG", optimize=True)


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
