#!/usr/bin/env python3
"""One-page broadsheet of Thursday 26 November 2026 for make.fun news-image-20261126.

35 stories, every one of them a 26 November 2026 event, checked against the
outlets named on the page. Drawn with PIL at twice size, then reduced to
1024x1024. No randomness anywhere: two runs give byte-identical output.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

SCALE = 2
PAGE = 1024 * SCALE
EDGE = 26 * SCALE

CREAM = (248, 243, 231)
BLACK = (26, 24, 20)
GREY = (105, 98, 84)
RULE = (198, 188, 162)
CRIMSON = (168, 32, 36)
WINE = (124, 22, 27)
NAVY = (33, 80, 122)
AQUA = (16, 110, 110)
PLUM = (94, 60, 142)
EMBER = (186, 94, 2)
FOREST = (48, 110, 54)
SAND = (233, 224, 198)

FONT_HOMES = ("/usr/share/fonts/truetype/liberation",
              "/usr/share/fonts/truetype/dejavu")


def find_font(*candidates):
    for home in FONT_HOMES:
        for name in candidates:
            spot = os.path.join(home, name)
            if os.path.exists(spot):
                return spot
    raise FileNotFoundError(candidates)


SERIF_HEAVY = find_font("LiberationSerif-Bold.ttf", "DejaVuSerif-Bold.ttf")
SERIF_PLAIN = find_font("LiberationSerif-Regular.ttf", "DejaVuSerif.ttf")
SANS_HEAVY = find_font("LiberationSans-Bold.ttf", "DejaVuSans-Bold.ttf")
SANS_PLAIN = find_font("LiberationSans-Regular.ttf", "DejaVuSans.ttf")


def typeface(path, points):
    return ImageFont.truetype(path, int(round(points * SCALE)))


def fit_lines(canvas, wording, face, limit):
    """Greedy word wrap: returns the lines that fit inside `limit` pixels."""
    lines = []
    current = ""
    for word in wording.split():
        trial = word if not current else current + " " + word
        if canvas.textlength(trial, font=face) <= limit or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def put(canvas, x, y, wording, face, ink=BLACK, anchor="la"):
    canvas.text((x, y), wording, font=face, fill=ink, anchor=anchor)


def rule(canvas, left, right, y, ink=BLACK, weight=1.0):
    canvas.line([(left, y), (right, y)], fill=ink,
                width=max(1, int(round(weight * SCALE))))


def upright(canvas, x, top, bottom, ink=RULE, weight=1.0):
    canvas.line([(x, top), (x, bottom)], fill=ink,
                width=max(1, int(round(weight * SCALE))))


def starburst(canvas, cx, cy, reach=1.0):
    """Little explosion mark: eight spokes around a bright core."""
    for step in range(8):
        angle = math.radians(step * 45)
        length = (12 if step % 2 == 0 else 7.5) * SCALE * reach
        canvas.line([(cx, cy),
                     (cx + length * math.cos(angle),
                      cy - length * math.sin(angle))],
                    fill=(255, 148, 32), width=max(1, int(2 * SCALE * reach)))
    r = 3 * SCALE * reach
    canvas.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 202, 64))


def corner_tag(canvas, right, bottom, big, small, ink=CRIMSON):
    """Stat tag pinned to the lower-right corner of an illustration."""
    face_big = typeface(SERIF_HEAVY, 16)
    face_small = typeface(SANS_HEAVY, 6.5)
    tag_w = 58 * SCALE
    tag_h = 25 * SCALE
    x0 = right - tag_w - 4 * SCALE
    y0 = bottom - tag_h - 4 * SCALE
    label_w = canvas.textlength(small, font=face_small)
    canvas.rectangle([right - 4 * SCALE - label_w - 3 * SCALE,
                      y0 - 12 * SCALE, right - 4 * SCALE, y0 - 2 * SCALE],
                     fill=CREAM)
    canvas.rectangle([x0, y0, x0 + tag_w, y0 + tag_h], fill=ink)
    put(canvas, x0 + tag_w / 2, y0 + 2 * SCALE, big, face_big,
        ink=(255, 255, 255), anchor="ma")
    put(canvas, right - 4 * SCALE, y0 - 10 * SCALE, small, face_small,
        ink=ink, anchor="ra")


def number_chip(canvas, x, y, number, ink, wide=16, tall=13, points=9.5):
    canvas.rectangle([x, y, x + wide * SCALE, y + tall * SCALE], fill=ink)
    put(canvas, x + wide * SCALE / 2, y - 1 * SCALE, str(number),
        typeface(SANS_HEAVY, points), ink=(255, 255, 255), anchor="ma")


# ------------------------------------------------------------------ the news
# Every item below happened, or was first reported, on Thursday 26 Nov 2026.

LEADS = [
    {
        "n": 1, "tag": "MIDDLE EAST · WAR", "ink": WINE, "art": "kuwait",
        "head": "Drone attack in Kuwait kills two Italian technicians",
        "body": "Kuwait and Italy blame Iran for the strike on an air-defence "
                "surveillance station; Tehran denies it and offers a joint "
                "probe. Two of four people wounded by falling debris died.",
        "src": "REUTERS · CNN",
    },
    {
        "n": 2, "tag": "EUROPE · WAR", "ink": NAVY, "art": "kyiv",
        "head": "Russia launches 113 drones overnight; Kyiv mall hit",
        "body": "87 were shot down or suppressed, 76 of them jet-powered; 7 "
                "people were wounded in Kyiv. Zelenskiy warns of a new mass "
                "strike in the coming days.",
        "src": "REUTERS · NYPOST",
    },
    {
        "n": 3, "tag": "AMERICAS · WEATHER", "ink": EMBER, "art": "storm",
        "head": "Thanksgiving storm: ~900,000 lose power; parade postponed",
        "body": "70 mph gusts and coastal flooding hit the East Coast, with "
                "400+ flights canceled. The 100th Macy's parade moves to "
                "Saturday — its first weather postponement.",
        "src": "REUTERS · WSJ",
    },
]

GRID = [
    {"n": 4, "tag": "EUROPE · ECB", "ink": NAVY, "stat": "Feb 27",
     "stat_label": "LAGARDE STEPS DOWN",
     "head": "De Cos picked to succeed Lagarde at ECB",
     "body": "First Spaniard to lead the ECB; the Netherlands withdrew Klaas Knot.",
     "src": "REUTERS"},
    {"n": 5, "tag": "MIDDLE EAST · WAR", "ink": WINE, "stat": "~9",
     "stat_label": "KILLED",
     "head": "Israeli strikes kill ~9 in Gaza",
     "body": "Hamas deputy education minister among the dead; 19 killed in 48 hours.",
     "src": "REUTERS"},
    {"n": 6, "tag": "MIDDLE EAST · ENERGY", "ink": WINE, "stat": "400k",
     "stat_label": "BPD REFINERY HIT",
     "head": "Projectile hits Aramco's Jazan refinery",
     "body": "A Nepali worker was killed, some operations halted; coalition hit Hodeidah.",
     "src": "REUTERS"},
    {"n": 7, "tag": "AFRICA · HEALTH", "ink": FOREST, "stat": "12,000",
     "stat_label": "CASES, 5,900 DEAD",
     "head": "DR Congo Ebola passes 12,000 cases",
     "body": "Second-largest outbreak on record; fighting in Ituri hampers response.",
     "src": "UN NEWS"},
    {"n": 8, "tag": "ASIA · MARKETS", "ink": EMBER, "stat": "3.25%",
     "stat_label": "KEY RATE",
     "head": "Bank of Korea raises rate 25bp",
     "body": "Highest in two years as inflation persists; the Kospi pared gains.",
     "src": "CNBC"},
    {"n": 9, "tag": "GLOBAL · TRADE", "ink": AQUA, "stat": "4",
     "stat_label": "CHOKEPOINTS",
     "head": "UNCTAD: seaborne trade stagnates",
     "body": "Hormuz, the Red Sea, the Black Sea and Panama all under pressure.",
     "src": "UN NEWS"},
    {"n": 10, "tag": "AMERICAS · AID", "ink": FOREST, "stat": "4.9m",
     "stat_label": "NEED HEALTH AID",
     "head": "Haiti: 4.9m need health assistance",
     "body": "WHO chief Tedros spoke from Haiti on the gang-violence crisis.",
     "src": "UN NEWS"},
    {"n": 11, "tag": "ASIA · LABOUR", "ink": PLUM, "stat": "Tk17k",
     "stat_label": "NEW MINIMUM",
     "head": "Garment workers reject new wage",
     "body": "Police fired tear gas in Gazipur; workers want Tk18,000+, 30 factories shut.",
     "src": "REUTERS"},
    {"n": 12, "tag": "ASIA · DISASTER", "ink": PLUM, "stat": "9",
     "stat_label": "INJURED, 3 CRITICAL",
     "head": "Blast at Bangkok's Bangchak refinery",
     "body": "All production units shut at the 120,000 bpd plant after the blast.",
     "src": "REUTERS · CNN"},
    {"n": 13, "tag": "EUROPE · MIGRATION", "ink": NAVY, "stat": "77k",
     "stat_label": "NET MIGRATION",
     "head": "UK net migration falls to 77,000",
     "body": "Lowest since 1997 excl. pandemic, down 62% from 204,000.",
     "src": "ONS · REUTERS"},
    {"n": 14, "tag": "EUROPE · MARKETS", "ink": EMBER, "stat": "+1.8%",
     "stat_label": "STOXX 600",
     "head": "European stocks rally on Thursday",
     "body": "DAX +2.1%, CAC 40 +1.6%, FTSE 100 +1.8%, Milan +2.4%; US closed.",
     "src": "REUTERS"},
    {"n": 15, "tag": "EUROPE · SHIPPING", "ink": AQUA, "stat": "7,000t",
     "stat_label": "DIESEL ABOARD",
     "head": "Tanker capsizes off Ibiza; 1 crew dies",
     "body": "All 17 crew rescued, one later died in hospital; no big spill yet.",
     "src": "REUTERS"},
]

ALSO = [
    (16, "ASEAN+3 agree working group on cross-border payments", "REUTERS"),
    (17, "Kim Jong Un tours nuclear sites, vows more warheads", "STATE MEDIA"),
    (18, "Asia stocks rebound: Nikkei +0.86%, Hang Seng +1.19%", "REUTERS"),
    (19, "Brent ~$96.25 as OPEC+ meets Sunday", "REUTERS"),
    (20, "M5.6 quake south of Sumbawa; no tsunami threat", "BMKG"),
    (21, "M5.7 quake near Revillagigedo Islands off Baja", "USGS"),
    (22, "M5.2 quake 183km north of Hicks Bay, NZ", "USGS"),
    (23, "Bears beat Lions 39-35 on last-second TD", "REUTERS"),
    (24, "EU leaders clash over €1.6tn budget, €45bn Ukraine loan", "REUTERS"),
    (25, "Rocker the coonhound wins National Dog Show", "AP"),
    (26, "Marie-Antoinette's Sèvres bowl sells for €2.9m in Paris", "AFP"),
    (27, "UK cold snap: 2.7GW power-margin shortfall", "NESO"),
    (28, "Hong Kong marks 1 year since fire that killed 168", "AP"),
    (29, "Norse Atlantic suspends all flights, warns bankruptcy", "WSJ"),
    (30, "Depardieu ordered to stand trial for rape", "REUTERS"),
    (31, "Ten-man Bournemouth beat Celta Vigo 2-1", "UEFA"),
    (32, "Crystal Palace beat Real Sociedad 2-1", "UEFA"),
    (33, "Campbell Wright: first US biathlon World Cup winner", "AP"),
    (34, "Venezuela to repeal law barring opponents", "CARACAS"),
    (35, "Sinner ruled out of Australian Open after knee surgery", "REUTERS"),
]

TOP_STATS = [
    ("113", "Russian drones launched overnight"),
    ("900k", "people without power in US storms"),
    ("12,000", "Ebola cases in DR Congo"),
    ("3.25%", "Bank of Korea key rate"),
    ("77k", "UK net migration, lowest since 1997"),
]

EXCLUDED = (
    "Left out on purpose — other days' news: Huawei convicted in Brooklyn "
    "(Tue 24 Nov) · FCC approves 1m SpaceX satellites (Wed 25 Nov) · "
    "Shenzhou-24 Pakistani astronaut docks (Wed 25 Nov) · Cairo tanker fire "
    "kills 31 (Wed 25 Nov) · Poundland into administration (Wed 25 Nov) · "
    "Spain election debate (Thu 19 Nov) · Ukraine laser drone kill "
    "(Wed 25 Nov) · US tariff proposal on 14 economies (Wed 25 Nov)"
)


# ------------------------------------------------------------------ artwork
def art_kuwait(canvas, box):
    """Desert radar post under drone attack."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    canvas.rectangle(box, fill=(237, 226, 194), outline=BLACK,
                     width=max(1, SCALE // 2))
    put(canvas, x0 + 8 * SCALE, y0 + 6 * SCALE, "KUWAIT",
        typeface(SANS_HEAVY, 8), ink=(122, 97, 52))
    ground = y0 + 0.78 * h
    canvas.rectangle([x0, ground, x1, y1], fill=(217, 193, 141))
    # blockhouse with two dark windows
    hut_x, hut_w = x0 + 0.30 * w, 0.26 * w
    canvas.rectangle([hut_x, ground - 0.30 * h, hut_x + hut_w, ground],
                     fill=(121, 113, 96), outline=BLACK)
    for off in (0.05, 0.16):
        canvas.rectangle([hut_x + off * w, ground - 0.24 * h,
                          hut_x + (off + 0.05) * w, ground - 0.16 * h],
                         fill=(60, 60, 60))
    # mast and dish
    mast_x = hut_x + hut_w * 0.5
    canvas.line([(mast_x, ground - 0.30 * h), (mast_x, ground - 0.52 * h)],
                fill=BLACK, width=2 * SCALE)
    canvas.pieslice([mast_x - 0.11 * w, ground - 0.72 * h,
                     mast_x + 0.11 * w, ground - 0.40 * h],
                    start=200, end=340, fill=(201, 206, 211), outline=BLACK)
    starburst(canvas, hut_x + hut_w * 0.72, ground - 0.34 * h, 1.15)
    for fx, fy in ((0.62, 0.42), (0.68, 0.36), (0.58, 0.30), (0.72, 0.48)):
        px, py = x0 + fx * w, y0 + fy * h
        r = 1.5 * SCALE
        canvas.ellipse([px - r, py - r, px + r, py + r], fill=(90, 80, 60))
    # quadcopter top-left, firing line to the blast
    qx, qy = x0 + 0.16 * w, y0 + 0.30 * h
    arm = 9 * SCALE
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        ex, ey = qx + sx * arm, qy + sy * arm * 0.7
        canvas.line([(qx, qy), (ex, ey)], fill=BLACK, width=max(1, SCALE // 2))
        canvas.ellipse([ex - 4 * SCALE, ey - 1.8 * SCALE,
                        ex + 4 * SCALE, ey + 1.8 * SCALE],
                       outline=BLACK, width=max(1, SCALE // 2))
    canvas.rectangle([qx - 4 * SCALE, qy - 3 * SCALE,
                      qx + 4 * SCALE, qy + 3 * SCALE], fill=BLACK)
    canvas.line([(qx + 4 * SCALE, qy + 2 * SCALE),
                 (hut_x + hut_w * 0.72, ground - 0.34 * h)],
                fill=CRIMSON, width=max(1, SCALE // 2))
    corner_tag(canvas, x1, y1, "2", "KILLED")


def art_kyiv(canvas, box):
    """Night skyline with domes, drones overhead."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    canvas.rectangle(box, fill=(197, 211, 229), outline=BLACK,
                     width=max(1, SCALE // 2))
    put(canvas, x0 + 8 * SCALE, y0 + 6 * SCALE, "KYIV · OVERNIGHT",
        typeface(SANS_HEAVY, 8), ink=(62, 82, 112))
    silhouette = (70, 78, 96)
    towers = [(0.02, 0.34, 0.10), (0.13, 0.44, 0.09), (0.24, 0.30, 0.08),
              (0.40, 0.40, 0.09), (0.58, 0.32, 0.08), (0.70, 0.46, 0.10),
              (0.83, 0.36, 0.09), (0.93, 0.28, 0.07)]
    for fx, fh, fw in towers:
        canvas.rectangle([x0 + fx * w, y1 - fh * h, x0 + (fx + fw) * w, y1],
                         fill=silhouette)
    for fx, fh in ((0.175, 0.44), (0.445, 0.40), (0.75, 0.46)):
        cx = x0 + fx * w
        top = y1 - fh * h
        canvas.polygon([(cx - 5 * SCALE, top), (cx + 5 * SCALE, top),
                        (cx, top - 9 * SCALE)], fill=silhouette)
        canvas.ellipse([cx - 4 * SCALE, top - 15 * SCALE,
                        cx + 4 * SCALE, top - 7 * SCALE], fill=silhouette)
        canvas.line([(cx, top - 15 * SCALE), (cx, top - 19 * SCALE)],
                    fill=silhouette, width=max(1, SCALE // 2))
    for fx, fy in ((0.05, 0.72), (0.16, 0.80), (0.27, 0.76), (0.43, 0.78),
                   (0.61, 0.80), (0.73, 0.72), (0.86, 0.78), (0.95, 0.84)):
        px, py = x0 + fx * w, y0 + fy * h
        r = 1.2 * SCALE
        canvas.rectangle([px - r, py - r, px + r, py + r], fill=(255, 220, 130))
    for fx, fy in ((0.12, 0.22), (0.26, 0.16), (0.38, 0.26), (0.50, 0.18),
                   (0.62, 0.24), (0.74, 0.14), (0.86, 0.20), (0.32, 0.34)):
        dx, dy = x0 + fx * w, y0 + fy * h
        canvas.line([(dx, dy), (dx - 8 * SCALE, dy - 3 * SCALE)],
                    fill=CRIMSON, width=max(1, SCALE // 2))
        r = 2.4 * SCALE
        canvas.polygon([(dx, dy - r), (dx + r, dy), (dx, dy + r), (dx - r, dy)],
                       fill=BLACK)
    starburst(canvas, x0 + 0.52 * w, y0 + 0.52 * h, 1.1)
    corner_tag(canvas, x1, y1, "113", "DRONES")


def art_storm(canvas, box):
    """Parade balloon blown sideways over a rainy skyline."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    canvas.rectangle(box, fill=(173, 191, 209), outline=BLACK,
                     width=max(1, SCALE // 2))
    put(canvas, x0 + 8 * SCALE, y0 + 6 * SCALE, "NEW YORK",
        typeface(SANS_HEAVY, 8), ink=(52, 72, 97))
    for i in range(16):
        rx = x0 + (0.04 + i * 0.06) * w
        ry = y0 + (0.10 + (i % 4) * 0.09) * h
        canvas.line([(rx, ry), (rx - 5 * SCALE, ry + 12 * SCALE)],
                    fill=(120, 150, 185), width=max(1, SCALE // 2))
    for fx, fh, fw in ((0.02, 0.30, 0.09), (0.12, 0.40, 0.08),
                       (0.22, 0.26, 0.07), (0.60, 0.36, 0.09),
                       (0.71, 0.28, 0.08), (0.81, 0.42, 0.09),
                       (0.92, 0.30, 0.08)):
        canvas.rectangle([x0 + fx * w, y1 - fh * h, x0 + (fx + fw) * w, y1],
                         fill=(58, 68, 88))
    cx, cy = x0 + 0.42 * w, y0 + 0.36 * h
    bw, bh = 0.16 * w, 0.26 * h
    canvas.ellipse([cx - bw, cy - bh, cx + bw, cy + bh],
                   fill=(222, 84, 60), outline=BLACK, width=max(1, SCALE // 2))
    canvas.ellipse([cx - bw * 0.55, cy - bh * 0.8,
                    cx - bw * 0.1, cy - bh * 0.3], fill=(240, 140, 110))
    canvas.polygon([(cx - 3 * SCALE, cy + bh), (cx + 3 * SCALE, cy + bh),
                    (cx, cy + bh + 5 * SCALE)], fill=(180, 60, 45))
    tether = []
    for step in range(9):
        tether.append((cx + math.sin(step * 1.2) * 4 * SCALE - step * 1.2 * SCALE,
                       cy + bh + 5 * SCALE + step * 3.4 * SCALE))
    canvas.line(tether, fill=BLACK, width=max(1, SCALE // 2))
    for fx, fy in ((0.68, 0.22), (0.76, 0.34), (0.62, 0.44)):
        px, py = x0 + fx * w, y0 + fy * h
        canvas.arc([px - 12 * SCALE, py - 6 * SCALE,
                    px + 12 * SCALE, py + 6 * SCALE],
                   start=200, end=340, fill=(255, 255, 255),
                   width=max(1, SCALE // 2))
    corner_tag(canvas, x1, y1, "900k", "NO POWER", ink=EMBER)


ARTWORK = {"kuwait": art_kuwait, "kyiv": art_kyiv, "storm": art_storm}


# ------------------------------------------------------------------ the page
def render():
    page = Image.new("RGB", (PAGE, PAGE), CREAM)
    pen = ImageDraw.Draw(page)
    left, right = EDGE, PAGE - EDGE
    cursor = 13 * SCALE

    # masthead band
    band_face = typeface(SANS_HEAVY, 10.5)
    put(pen, left, cursor, "THE WORLD IN ONE DAY", band_face)
    put(pen, PAGE // 2, cursor, "DAY 330 OF 2026", band_face,
        ink=CRIMSON, anchor="ma")
    put(pen, right, cursor, "THURSDAY 26 NOV", band_face, anchor="ra")
    cursor += 17 * SCALE
    rule(pen, left, right, cursor, weight=1.2)
    cursor += 6 * SCALE
    put(pen, PAGE // 2, cursor, "Thursday 26 November 2026",
        typeface(SERIF_HEAVY, 56), anchor="ma")
    cursor += 60 * SCALE
    rule(pen, left, right, cursor, weight=1)
    cursor += 4 * SCALE
    put(pen, PAGE // 2, cursor,
        "35 STORIES  ·  7 REGIONS  ·  EVERY ONE DATED THURSDAY 26 NOVEMBER 2026",
        typeface(SANS_HEAVY, 12), anchor="ma")
    cursor += 17 * SCALE
    rule(pen, left, right, cursor, weight=2.2)
    cursor += 5 * SCALE

    # headline numbers
    stat_face = typeface(SERIF_HEAVY, 27)
    stat_note = typeface(SANS_PLAIN, 9)
    slot = (right - left) // len(TOP_STATS)
    for idx, (figure, note) in enumerate(TOP_STATS):
        x0 = left + idx * slot
        mid = x0 + slot // 2
        put(pen, mid, cursor, figure, stat_face,
            ink=CRIMSON if idx == 0 else BLACK, anchor="ma")
        note_lines = fit_lines(pen, note, stat_note, slot - 10 * SCALE)
        for j, line in enumerate(note_lines[:2]):
            put(pen, mid, cursor + (26 + j * 11) * SCALE, line, stat_note,
                ink=GREY, anchor="ma")
        if idx:
            upright(pen, x0, cursor + 2 * SCALE, cursor + 46 * SCALE)
    cursor += 50 * SCALE
    rule(pen, left, right, cursor, weight=1)
    cursor += 6 * SCALE

    # three lead stories
    kick_face = typeface(SANS_HEAVY, 10)
    head_face = typeface(SERIF_HEAVY, 20)
    body_face = typeface(SANS_PLAIN, 10.5)
    src_face = typeface(SANS_HEAVY, 8)
    gutter = 12 * SCALE
    col_w = (right - left - 2 * gutter) // 3
    art_h = 96 * SCALE
    lead_bottom = cursor
    for idx, story in enumerate(LEADS):
        x0 = left + idx * (col_w + gutter)
        x1 = x0 + col_w
        ARTWORK[story["art"]](pen, (x0, cursor, x1, cursor + art_h))
        y = cursor + art_h + 8 * SCALE
        number_chip(pen, x0, y, story["n"], story["ink"])
        put(pen, x0 + 21 * SCALE, y, story["tag"], kick_face, ink=story["ink"])
        y += 17 * SCALE
        for line in fit_lines(pen, story["head"], head_face, col_w):
            put(pen, x0, y, line, head_face)
            y += 22 * SCALE
        y += 4 * SCALE
        for line in fit_lines(pen, story["body"], body_face, col_w):
            put(pen, x0, y, line, body_face, ink=(50, 48, 42))
            y += 13 * SCALE
        y += 3 * SCALE
        put(pen, x0, y, story["src"], src_face, ink=GREY)
        lead_bottom = max(lead_bottom, y + 10 * SCALE)
    cursor = lead_bottom + 4 * SCALE
    rule(pen, left, right, cursor, weight=1)
    cursor += 6 * SCALE

    # twelve-story grid, four across
    g_kick = typeface(SANS_HEAVY, 8.5)
    g_stat = typeface(SERIF_HEAVY, 19)
    g_stat_small = typeface(SERIF_HEAVY, 16.5)
    g_stat_note = typeface(SANS_HEAVY, 6.5)
    g_head = typeface(SERIF_HEAVY, 13.5)
    g_body = typeface(SANS_PLAIN, 9.5)
    g_src = typeface(SANS_HEAVY, 7.5)
    cell_w = (right - left - 3 * gutter) // 4
    cell_h = 96 * SCALE
    cell_gap = 5 * SCALE
    for idx, story in enumerate(GRID):
        row, col = divmod(idx, 4)
        x0 = left + col * (cell_w + gutter)
        y0 = cursor + row * (cell_h + cell_gap)
        x1 = x0 + cell_w
        pen.line([(x0, y0), (x1, y0)], fill=story["ink"], width=3 * SCALE)
        y = y0 + 5 * SCALE
        number_chip(pen, x0, y, story["n"], story["ink"],
                    wide=13, tall=11, points=8)
        put(pen, x0 + 17 * SCALE, y, story["tag"], g_kick, ink=story["ink"])
        stat_w = 60 * SCALE
        face = g_stat_small if len(story["stat"]) > 5 else g_stat
        put(pen, x0, y + 15 * SCALE, story["stat"], face)
        note_lines = fit_lines(pen, story["stat_label"], g_stat_note, stat_w)
        for j, line in enumerate(note_lines[:2]):
            put(pen, x0, y + (36 + j * 8) * SCALE, line, g_stat_note, ink=GREY)
        tx = x0 + stat_w + 4 * SCALE
        tw = x1 - tx
        y += 15 * SCALE
        for line in fit_lines(pen, story["head"], g_head, tw):
            put(pen, tx, y, line, g_head)
            y += 16 * SCALE
        y += 2 * SCALE
        body_lines = fit_lines(pen, story["body"], g_body, tw)
        for line in body_lines[:3]:
            put(pen, tx, y, line, g_body, ink=(50, 48, 42))
            y += 11.5 * SCALE
        put(pen, tx, y + 2 * SCALE, story["src"], g_src, ink=GREY)
    cursor += 3 * cell_h + 2 * cell_gap + 6 * SCALE
    rule(pen, left, right, cursor, weight=1)
    cursor += 4 * SCALE

    # dotted world map with numbered pins
    put(pen, left, cursor, "WHERE IT HAPPENED", typeface(SANS_HEAVY, 11))
    put(pen, left + 150 * SCALE, cursor, "pins carry the story numbers",
        typeface(SANS_PLAIN, 9.5), ink=GREY)
    cursor += 16 * SCALE
    map_h = 92 * SCALE
    draw_map(pen, left, cursor, right - left, map_h)
    cursor += map_h + 4 * SCALE
    rule(pen, left, right, cursor, weight=1)
    cursor += 4 * SCALE

    # the remaining twenty, two columns
    pen.rectangle([left, cursor, right, cursor + 14 * SCALE], fill=BLACK)
    put(pen, left + 5 * SCALE, cursor + 1 * SCALE, "ALSO ON THURSDAY 26 NOV",
        typeface(SANS_HEAVY, 10), ink=(255, 255, 255))
    cursor += 17 * SCALE
    also_face = typeface(SANS_PLAIN, 9)
    also_bold = typeface(SANS_HEAVY, 9)
    also_src = typeface(SANS_PLAIN, 8)
    half = (right - left) // 2
    for idx, (number, headline, source) in enumerate(ALSO):
        col = idx % 2
        row = idx // 2
        x0 = left + col * half
        y = cursor + row * 9 * SCALE
        put(pen, x0, y, str(number), also_bold, ink=CRIMSON)
        nx = x0 + pen.textlength(f"{number}  ", font=also_bold)
        room = half - (nx - x0) - 4 * SCALE
        trimmed = headline
        while (pen.textlength(trimmed + "  — " + source, font=also_face) > room
               and len(trimmed) > 20):
            trimmed = trimmed[:-1].rstrip(" ,;")
        put(pen, nx, y, trimmed, also_face)
        sx = nx + pen.textlength(trimmed + "  ", font=also_face)
        put(pen, sx, y, "— " + source, also_src, ink=GREY)
    cursor += 10 * 9 * SCALE + 6 * SCALE

    # date-check strip and sign-off
    rule(pen, left, right, cursor, weight=1)
    cursor += 4 * SCALE
    pen.rectangle([left, cursor, left + 74 * SCALE, cursor + 13 * SCALE],
                  fill=CRIMSON)
    put(pen, left + 5 * SCALE, cursor + 1 * SCALE, "DATE CHECK",
        typeface(SANS_HEAVY, 9.5), ink=(255, 255, 255))
    note_face = typeface(SANS_PLAIN, 9)
    note_x = left + 80 * SCALE
    for line in fit_lines(pen, EXCLUDED, note_face, right - note_x):
        put(pen, note_x, cursor, line, note_face, ink=(50, 48, 42))
        cursor += 11 * SCALE
    cursor += 4 * SCALE
    put(pen, PAGE // 2, cursor,
        "Every story here happened, or was first reported, on Thursday 26 "
        "November 2026, as the named outlets reported it. Maps and drawings "
        "are original vector-style art.",
        typeface(SANS_PLAIN, 8), ink=GREY, anchor="ma")

    return page.resize((1024, 1024), Image.LANCZOS)


# Land as an ASCII chart, 90 columns x 20 rows ('#' = land). Each column is
# 4 degrees of longitude from -180; each row is 6.5 degrees of latitude
# from +71. Coarse, but the continents read at a glance.
LAND_CHART = [
    "    #####################      #######              ######################################",
    "   ###########################  ########             ##########################################",
    "        #####################               ###############################################",
    "           ####################             ###############################################",
    "            ################               ##########  ##########################  #       ",
    "             ##############               ########################################        ",
    "              ###########                 ##################  ###############             ",
    "                ########                 ##################  ############                 ",
    "                 #######                 ##############   ###  #####  #                     ",
    "                     ############        #################      ######                      ",
    "                        ##############           ############ ###############              ",
    "                       ###############           ##########       #########                 ",
    "                        ##############            #########          ########                ",
    "                          ############            ######## ##         #########               ",
    "                          ###########             ######              ###########            ",
    "                          ########                #####               ##########   ###       ",
    "                         #######                                       ###                 ",
    "                         ####                                          ##                  ",
    "                         ###                                                               ",
    "                                                                                           ",
]


def on_land(lon, lat):
    col = int((lon + 180) / 4)
    row = int((71 - lat) / 6.5)
    if 0 <= row < len(LAND_CHART):
        line = LAND_CHART[row].ljust(90)
        if 0 <= col < 90:
            return line[col] == "#"
    return False

PINS = [
    (1, 47.5, 29.4, 10, 4), (2, 30.5, 50.4, 0, 0), (3, -74, 40.7, 0, 0),
    (4, 8.7, 50.1, 12, -6), (5, 34.5, 31.5, -10, 2), (6, 42.6, 16.9, 0, 0),
    (7, 30, 1.5, 0, 0), (8, 127, 37.6, 0, 0), (9, 6.1, 46.2, 14, 10),
    (10, -72.4, 19, 0, 0), (11, 90.4, 24, 0, 0), (12, 100.5, 13.7, 0, 0),
    (13, -0.1, 51.5, -12, -10), (14, 2.3, 48.9, -8, 12),
    (15, 1.4, 38.9, -8, 14),
]


def draw_map(pen, x0, y0, width, height):
    cols, rows = 90, 20
    cell_w, cell_h = width / cols, height / rows
    dot = 2.1 * SCALE
    for r in range(rows):
        lat = 71 - (r + 0.5) * (130 / rows)
        cy = y0 + (r + 0.5) * cell_h
        for c in range(cols):
            lon = -180 + (c + 0.5) * (360 / cols)
            if on_land(lon, lat):
                cx = x0 + (c + 0.5) * cell_w
                pen.ellipse([cx - dot, cy - dot, cx + dot, cy + dot],
                            fill=(182, 162, 118))
    pin_face = typeface(SANS_HEAVY, 7)
    for number, lon, lat, dx, dy in PINS:
        px = x0 + (lon + 180) / 360 * width + dx * SCALE
        py = y0 + (71 - lat) / 130 * height + dy * SCALE
        pr = 5.5 * SCALE
        pen.ellipse([px - pr, py - pr, px + pr, py + pr], fill=CRIMSON,
                    outline=(255, 255, 255), width=max(1, SCALE // 2))
        put(pen, px, py - pr + 1 * SCALE, str(number), pin_face,
            ink=(255, 255, 255), anchor="ma")


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    render().save(os.path.join(here, "entry.png"))
    print("wrote entry.png")
