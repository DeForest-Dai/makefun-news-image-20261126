#!/usr/bin/env python3
"""Draw the entry image for make.fun news-image-20261126.

Dense one-page infographic, drawn with PIL at 2x then downscaled to 1024x1024.
All 35 stories are 26 November 2026 events (verified against news sources).
Deterministic: no randomness, no timestamps in the image.
"""
import os
from PIL import Image, ImageDraw, ImageFont

S = 2  # render scale
W, H = 1024 * S, 1024 * S
M = 28 * S  # side margin

PAPER = (247, 242, 230)
INK = (23, 21, 16)
MUTED = (96, 90, 78)
FAINT = (150, 142, 122)
RED = (164, 30, 34)
DARKRED = (120, 20, 24)
BLUE = (31, 78, 121)
TEAL = (14, 107, 107)
PURPLE = (91, 58, 140)
ORANGE = (184, 92, 0)
GREEN = (46, 107, 52)
BROWN = (122, 90, 46)
GOLD = (176, 141, 58)
LINEC = (196, 186, 160)
PARCH = (233, 224, 200)

FONT_DIRS = [
    "/usr/share/fonts/truetype/liberation",
    "/usr/share/fonts/truetype/dejavu",
]


def font_path(*names):
    for d in FONT_DIRS:
        for n in names:
            p = os.path.join(d, n)
            if os.path.exists(p):
                return p
    raise FileNotFoundError(names)


SERIF_B = font_path("LiberationSerif-Bold.ttf", "DejaVuSerif-Bold.ttf")
SERIF = font_path("LiberationSerif-Regular.ttf", "DejaVuSerif.ttf")
SERIF_I = font_path("LiberationSerif-Italic.ttf", "DejaVuSerif-Italic.ttf")
SANS_B = font_path("LiberationSans-Bold.ttf", "DejaVuSans-Bold.ttf")
SANS = font_path("LiberationSans-Regular.ttf", "DejaVuSans.ttf")


def F(path, size):
    return ImageFont.truetype(path, int(round(size * S)))


def wrap(d, text, font, max_w):
    """Word-wrap text to fit max_w (in render px). Returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(d, x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)


def hline(d, x0, x1, y, fill=INK, width=1):
    d.line([(x0, y), (x1, y)], fill=fill, width=int(round(width * S)))


def vline(d, x, y0, y1, fill=LINEC, width=1):
    d.line([(x, y0), (x, y1)], fill=fill, width=int(round(width * S)))


def burst(d, bx, by, scale=1.0):
    """Explosion starburst."""
    import math
    for ang, ln in ((0, 10), (45, 7), (90, 12), (135, 7), (180, 10),
                    (225, 7), (270, 12), (315, 7)):
        ex = bx + ln * S * scale * math.cos(math.radians(ang))
        ey = by - ln * S * scale * math.sin(math.radians(ang))
        d.line([(bx, by), (ex, ey)], fill=(255, 150, 30), width=max(1, int(2 * S * scale)))
    d.ellipse([bx - 3 * S * scale, by - 3 * S * scale,
               bx + 3 * S * scale, by + 3 * S * scale], fill=(255, 200, 60))


def badge(d, x1, y1, num, label, color=RED):
    """Number badge at bottom-right of a hero illustration box."""
    bx, by = x1 - 62 * S, y1 - 30 * S
    lw = d.textlength(label, font=F(SANS_B, 6.5))
    d.rectangle([bx + 56 * S - lw - 3 * S, by - 11 * S, bx + 56 * S, by - 1 * S],
                fill=PAPER)
    d.rectangle([bx, by, bx + 56 * S, by + 24 * S], fill=color)
    text(d, bx + 28 * S, by + 2 * S, num, F(SERIF_B, 16), fill=(255, 255, 255),
         anchor="ma")
    text(d, bx + 56 * S, by - 9 * S, label, F(SANS_B, 6.5), fill=color,
         anchor="ra")


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- top bar
f_top = F(SANS_B, 10.5)
y = 13 * S
text(d, M, y, "THE WORLD IN ONE DAY", f_top)
text(d, W // 2, y, "DAY 330 OF 2026", f_top, fill=RED, anchor="ma")
text(d, W - M, y, "THURSDAY 26 NOV", f_top, anchor="ra")
hline(d, M, W - M, 30 * S, width=1.2)

# ---------------------------------------------------------------- masthead
f_mast = F(SERIF_B, 56)
text(d, W // 2, 36 * S, "Thursday 26 November 2026", f_mast, anchor="ma")
hline(d, M, W - M, 96 * S, width=1)
f_sub = F(SANS_B, 12)
text(d, W // 2, 100 * S, "35 STORIES  \u00b7  7 REGIONS  \u00b7  EVERY ONE DATED THURSDAY 26 NOVEMBER 2026",
     f_sub, anchor="ma")
hline(d, M, W - M, 117 * S, width=2.2)

# ---------------------------------------------------------------- stat strip
stats = [
    ("113", "Russian drones\nlaunched overnight"),
    ("900k", "people without power\nin US storms"),
    ("12,000", "Ebola cases in\nDR Congo"),
    ("3.25%", "Bank of Korea\nkey rate"),
    ("77k", "UK net migration,\nlowest since 1997"),
]
f_stat_n = F(SERIF_B, 27)
f_stat_l = F(SANS, 9)
col_w = (W - 2 * M) // 5
for i, (num, lab) in enumerate(stats):
    x0 = M + i * col_w
    cx = x0 + col_w // 2
    text(d, cx, 122 * S, num, f_stat_n, fill=RED if i == 0 else INK, anchor="ma")
    for j, ln in enumerate(lab.split("\n")):
        text(d, cx, (148 + j * 11) * S, ln, f_stat_l, fill=MUTED, anchor="ma")
    if i:
        vline(d, x0, 124 * S, 168 * S)
hline(d, M, W - M, 172 * S, width=1)

# ---------------------------------------------------------------- hero illustrations
def hero_kuwait(box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(236, 224, 192), outline=INK, width=max(1, S // 2))
    w, h = x1 - x0, y1 - y0
    text(d, x0 + 8 * S, y0 + 6 * S, "KUWAIT", F(SANS_B, 8), fill=(120, 95, 50))
    # sand ground
    gy = y0 + 0.78 * h
    d.rectangle([x0, gy, x1, y1], fill=(216, 192, 140))
    # radar station: building + dish on mast
    bx, bw = x0 + 0.30 * w, 0.26 * w
    d.rectangle([bx, gy - 0.30 * h, bx + bw, gy], fill=(120, 112, 95),
                outline=INK)
    d.rectangle([bx + 0.05 * w, gy - 0.24 * h, bx + 0.10 * w, gy - 0.16 * h],
                fill=(60, 60, 60))
    d.rectangle([bx + 0.16 * w, gy - 0.24 * h, bx + 0.21 * w, gy - 0.16 * h],
                fill=(60, 60, 60))
    mx = bx + bw * 0.5
    d.line([(mx, gy - 0.30 * h), (mx, gy - 0.52 * h)], fill=INK, width=2 * S)
    d.pieslice([mx - 0.11 * w, gy - 0.72 * h, mx + 0.11 * w, gy - 0.40 * h],
               start=200, end=340, fill=(200, 205, 210), outline=INK)
    # explosion at the station
    burst(d, bx + bw * 0.72, gy - 0.34 * h, 1.15)
    # debris dots
    for dx, dy in ((0.62, 0.42), (0.68, 0.36), (0.58, 0.30), (0.72, 0.48)):
        px, py = x0 + dx * w, y0 + dy * h
        d.ellipse([px - 1.5 * S, py - 1.5 * S, px + 1.5 * S, py + 1.5 * S],
                  fill=(90, 80, 60))
    # quadcopter drone, top-left
    qx, qy = x0 + 0.16 * w, y0 + 0.30 * h
    arm = 9 * S
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        ex, ey = qx + sx * arm, qy + sy * arm * 0.7
        d.line([(qx, qy), (ex, ey)], fill=INK, width=max(1, S // 2))
        d.ellipse([ex - 4 * S, ey - 1.8 * S, ex + 4 * S, ey + 1.8 * S],
                  outline=INK, width=max(1, S // 2))
    d.rectangle([qx - 4 * S, qy - 3 * S, qx + 4 * S, qy + 3 * S], fill=INK)
    d.line([(qx + 4 * S, qy + 2 * S), (bx + bw * 0.72, gy - 0.34 * h)],
           fill=RED, width=max(1, S // 2))
    badge(d, x1, y1, "2", "KILLED")


def hero_kyiv(box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(196, 210, 228), outline=INK, width=max(1, S // 2))
    w, h = x1 - x0, y1 - y0
    text(d, x0 + 8 * S, y0 + 6 * S, "KYIV \u00b7 OVERNIGHT", F(SANS_B, 8),
         fill=(60, 80, 110))
    # skyline silhouette with onion domes
    gy = y1
    buildings = [(0.02, 0.34, 0.10), (0.13, 0.44, 0.09), (0.24, 0.30, 0.08),
                 (0.40, 0.40, 0.09), (0.58, 0.32, 0.08), (0.70, 0.46, 0.10),
                 (0.83, 0.36, 0.09), (0.93, 0.28, 0.07)]
    for bx, bh, bw in buildings:
        d.rectangle([x0 + bx * w, gy - bh * h, x0 + (bx + bw) * w, gy],
                    fill=(70, 78, 96))
    for dx, dh in ((0.175, 0.44), (0.445, 0.40), (0.75, 0.46)):
        cx = x0 + dx * w
        top = gy - dh * h
        d.polygon([(cx - 5 * S, top), (cx + 5 * S, top), (cx, top - 9 * S)],
                  fill=(70, 78, 96))
        d.ellipse([cx - 4 * S, top - 15 * S, cx + 4 * S, top - 7 * S],
                  fill=(70, 78, 96))
        d.line([(cx, top - 15 * S), (cx, top - 19 * S)], fill=(70, 78, 96),
               width=max(1, S // 2))
    # windows
    for wx, wy in ((0.05, 0.72), (0.16, 0.80), (0.27, 0.76), (0.43, 0.78),
                   (0.61, 0.80), (0.73, 0.72), (0.86, 0.78), (0.95, 0.84)):
        px, py = x0 + wx * w, y0 + wy * h
        d.rectangle([px - 1.2 * S, py - 1.2 * S, px + 1.2 * S, py + 1.2 * S],
                    fill=(255, 220, 130))
    # drones: small dark diamonds with red trails
    drones = [(0.12, 0.22), (0.26, 0.16), (0.38, 0.26), (0.50, 0.18),
              (0.62, 0.24), (0.74, 0.14), (0.86, 0.20), (0.32, 0.34)]
    for px, py in drones:
        dx, dy = x0 + px * w, y0 + py * h
        d.line([(dx, dy), (dx - 8 * S, dy - 3 * S)], fill=RED,
               width=max(1, S // 2))
        r = 2.4 * S
        d.polygon([(dx, dy - r), (dx + r, dy), (dx, dy + r), (dx - r, dy)],
                  fill=INK)
    # explosion over a building
    burst(d, x0 + 0.52 * w, y0 + 0.52 * h, 1.1)
    badge(d, x1, y1, "113", "DRONES")


def hero_storm(box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(172, 190, 208), outline=INK, width=max(1, S // 2))
    w, h = x1 - x0, y1 - y0
    text(d, x0 + 8 * S, y0 + 6 * S, "NEW YORK", F(SANS_B, 8), fill=(50, 70, 95))
    # rain: diagonal streaks
    for i in range(16):
        rx = x0 + (0.04 + i * 0.06) * w
        ry = y0 + (0.10 + (i % 4) * 0.09) * h
        d.line([(rx, ry), (rx - 5 * S, ry + 12 * S)], fill=(120, 150, 185),
               width=max(1, S // 2))
    # skyline at bottom
    gy = y1
    for bx, bh, bw in ((0.02, 0.30, 0.09), (0.12, 0.40, 0.08), (0.22, 0.26, 0.07),
                       (0.60, 0.36, 0.09), (0.71, 0.28, 0.08), (0.81, 0.42, 0.09),
                       (0.92, 0.30, 0.08)):
        d.rectangle([x0 + bx * w, gy - bh * h, x0 + (bx + bw) * w, gy],
                    fill=(58, 68, 88))
    # parade balloon, tilted by wind
    cx, cy = x0 + 0.42 * w, y0 + 0.36 * h
    bw, bh = 0.16 * w, 0.26 * h
    d.ellipse([cx - bw, cy - bh, cx + bw, cy + bh], fill=(222, 84, 60),
              outline=INK, width=max(1, S // 2))
    d.ellipse([cx - bw * 0.55, cy - bh * 0.8, cx - bw * 0.1, cy - bh * 0.3],
              fill=(240, 140, 110))
    d.polygon([(cx - 3 * S, cy + bh), (cx + 3 * S, cy + bh),
               (cx, cy + bh + 5 * S)], fill=(180, 60, 45))
    # wavy tether
    import math
    pts = []
    for t in range(9):
        px = cx + math.sin(t * 1.2) * 4 * S - t * 1.2 * S
        py = cy + bh + 5 * S + t * 3.4 * S
        pts.append((px, py))
    d.line(pts, fill=INK, width=max(1, S // 2))
    # wind gust arcs
    for gx, gy2 in ((0.68, 0.22), (0.76, 0.34), (0.62, 0.44)):
        px, py = x0 + gx * w, y0 + gy2 * h
        d.arc([px - 12 * S, py - 6 * S, px + 12 * S, py + 6 * S], start=200,
              end=340, fill=(255, 255, 255), width=max(1, S // 2))
    badge(d, x1, y1, "900k", "NO POWER", color=ORANGE)


# ---------------------------------------------------------------- hero row
heroes = [
    (1, "MIDDLE EAST \u00b7 WAR", DARKRED, hero_kuwait,
     "Drone attack in Kuwait kills two Italian technicians",
     "Kuwait and Italy blame Iran for the strike on an air-defence surveillance "
     "station; Tehran denies it and offers a joint probe. Two of four people "
     "wounded by falling debris died.",
     "REUTERS \u00b7 CNN"),
    (2, "EUROPE \u00b7 WAR", BLUE, hero_kyiv,
     "Russia launches 113 drones overnight; Kyiv mall hit",
     "87 were shot down or suppressed, 76 of them jet-powered; 7 people were "
     "wounded in Kyiv. Zelenskiy warns of a new mass strike in the coming days.",
     "REUTERS \u00b7 NYPOST"),
    (3, "AMERICAS \u00b7 WEATHER", ORANGE, hero_storm,
     "Thanksgiving storm: ~900,000 lose power; parade postponed",
     "70 mph gusts and coastal flooding hit the East Coast, with 400+ flights "
     "canceled. The 100th Macy's parade moves to Saturday \u2014 its first weather "
     "postponement.",
     "REUTERS \u00b7 WSJ"),
]
f_hkick = F(SANS_B, 10)
f_hhead = F(SERIF_B, 20)
f_hbody = F(SANS, 10.5)
f_hsrc = F(SANS_B, 8)
gap = 12 * S
hero_w = (W - 2 * M - 2 * gap) // 3
hero_y = 178 * S
ILL_H = 96 * S
for i, (num, kicker, kc, ill, head, body, src) in enumerate(heroes):
    x0 = M + i * (hero_w + gap)
    x1 = x0 + hero_w
    ill((x0, hero_y, x1, hero_y + ILL_H))
    ky = hero_y + ILL_H + 8 * S
    d.rectangle([x0, ky, x0 + 16 * S, ky + 13 * S], fill=kc)
    text(d, x0 + 8 * S, ky - 1 * S, str(num), F(SANS_B, 9.5),
         fill=(255, 255, 255), anchor="ma")
    text(d, x0 + 21 * S, ky, kicker, f_hkick, fill=kc)
    hy = ky + 17 * S
    for j, ln in enumerate(wrap(d, head, f_hhead, hero_w)):
        text(d, x0, hy + j * 22 * S, ln, f_hhead)
    by = hy + len(wrap(d, head, f_hhead, hero_w)) * 22 * S + 4 * S
    for j, ln in enumerate(wrap(d, body, f_hbody, hero_w)):
        text(d, x0, by + j * 13 * S, ln, f_hbody, fill=(50, 48, 42))
    sy = by + len(wrap(d, body, f_hbody, hero_w)) * 13 * S + 3 * S
    text(d, x0, sy, src, f_hsrc, fill=MUTED)
hline(d, M, W - M, 404 * S, width=1)


# ---------------------------------------------------------------- grid (12 stories)
grid = [
    (4, "EUROPE \u00b7 ECB", BLUE, "Feb 27", "LAGARDE STEPS DOWN",
     "De Cos picked to succeed Lagarde at ECB",
     "First Spaniard to lead the ECB; the Netherlands withdrew Klaas Knot.",
     "REUTERS"),
    (5, "MIDDLE EAST \u00b7 WAR", DARKRED, "~9", "KILLED",
     "Israeli strikes kill ~9 in Gaza",
     "Hamas deputy education minister among the dead; 19 killed in 48 hours.",
     "REUTERS"),
    (6, "MIDDLE EAST \u00b7 ENERGY", DARKRED, "400k", "BPD REFINERY HIT",
     "Projectile hits Aramco's Jazan refinery",
     "A Nepali worker was killed, some operations halted; coalition hit Hodeidah.",
     "REUTERS"),
    (7, "AFRICA \u00b7 HEALTH", GREEN, "12,000", "CASES, 5,900 DEAD",
     "DR Congo Ebola passes 12,000 cases",
     "Second-largest outbreak on record; fighting in Ituri hampers response.",
     "UN NEWS"),
    (8, "ASIA \u00b7 MARKETS", ORANGE, "3.25%", "KEY RATE",
     "Bank of Korea raises rate 25bp",
     "Highest in two years as inflation persists; the Kospi pared gains.",
     "CNBC"),
    (9, "GLOBAL \u00b7 TRADE", TEAL, "4", "CHOKEPOINTS",
     "UNCTAD: seaborne trade stagnates",
     "Hormuz, the Red Sea, the Black Sea and Panama all under pressure.",
     "UN NEWS"),
    (10, "AMERICAS \u00b7 AID", GREEN, "4.9m", "NEED HEALTH AID",
     "Haiti: 4.9m need health assistance",
     "WHO chief Tedros spoke from Haiti on the gang-violence crisis.",
     "UN NEWS"),
    (11, "ASIA \u00b7 LABOUR", PURPLE, "Tk17k", "NEW MINIMUM",
     "Garment workers reject new wage",
     "Police fired tear gas in Gazipur; workers want Tk18,000+, 30 factories shut.",
     "REUTERS"),
    (12, "ASIA \u00b7 DISASTER", PURPLE, "9", "INJURED, 3 CRITICAL",
     "Blast at Bangkok's Bangchak refinery",
     "All production units shut at the 120,000 bpd plant after the blast.",
     "REUTERS \u00b7 CNN"),
    (13, "EUROPE \u00b7 MIGRATION", BLUE, "77k", "NET MIGRATION",
     "UK net migration falls to 77,000",
     "Lowest since 1997 excl. pandemic, down 62% from 204,000.",
     "ONS \u00b7 REUTERS"),
    (14, "EUROPE \u00b7 MARKETS", ORANGE, "+1.8%", "STOXX 600",
     "European stocks rally on Thursday",
     "DAX +2.1%, CAC 40 +1.6%, FTSE 100 +1.8%, Milan +2.4%; US closed.",
     "REUTERS"),
    (15, "EUROPE \u00b7 SHIPPING", TEAL, "7,000t", "DIESEL ABOARD",
     "Tanker capsizes off Ibiza; 1 crew dies",
     "All 17 crew rescued, one later died in hospital; no big spill yet.",
     "REUTERS"),
]
f_gkick = F(SANS_B, 8.5)
f_gstat = F(SERIF_B, 19)
f_gstat_sm = F(SERIF_B, 16.5)
f_gstatl = F(SANS_B, 6.5)
f_ghead = F(SERIF_B, 13.5)
f_gbody = F(SANS, 9.5)
f_gsrc = F(SANS_B, 7.5)
GRID_Y = 410 * S
GRID_H = 96 * S
GRID_GAP = 5 * S
grid_w = (W - 2 * M - 3 * gap) // 4
for idx, (num, kicker, kc, stat, statl, head, body, src) in enumerate(grid):
    r, c = divmod(idx, 4)
    x0 = M + c * (grid_w + gap)
    y0 = GRID_Y + r * (GRID_H + GRID_GAP)
    x1 = x0 + grid_w
    d.line([(x0, y0), (x1, y0)], fill=kc, width=3 * S)
    ky = y0 + 5 * S
    d.rectangle([x0, ky, x0 + 13 * S, ky + 11 * S], fill=kc)
    text(d, x0 + 6.5 * S, ky - 1 * S, str(num), F(SANS_B, 8),
         fill=(255, 255, 255), anchor="ma")
    text(d, x0 + 17 * S, ky, kicker, f_gkick, fill=kc)
    # stat block (left) + headline/body (right)
    sw = 60 * S
    fs = f_gstat_sm if len(stat) > 5 else f_gstat
    text(d, x0, ky + 15 * S, stat, fs, fill=INK)
    for j, ln in enumerate(wrap(d, statl, f_gstatl, sw)[:2]):
        text(d, x0, ky + 36 * S + j * 8 * S, ln, f_gstatl, fill=MUTED)
    tx = x0 + sw + 4 * S
    tw = x1 - tx
    hl = wrap(d, head, f_ghead, tw)
    for j, ln in enumerate(hl):
        text(d, tx, ky + 15 * S + j * 16 * S, ln, f_ghead)
    by = ky + 15 * S + len(hl) * 16 * S + 2 * S
    bl = wrap(d, body, f_gbody, tw)
    for j, ln in enumerate(bl[:3]):
        text(d, tx, by + j * 11.5 * S, ln, f_gbody, fill=(50, 48, 42))
    text(d, tx, by + min(len(bl), 3) * 11.5 * S + 2 * S, src, f_gsrc, fill=MUTED)
hline(d, M, W - M, 712 * S, width=1)

# ---------------------------------------------------------------- world map (dotted)
MAP_Y = 716 * S
f_sect = F(SANS_B, 11)
text(d, M, MAP_Y, "WHERE IT HAPPENED", f_sect)
text(d, M + 150 * S, MAP_Y, "pins carry the story numbers", F(SANS, 9.5),
     fill=MUTED)
map_x0, map_y0 = M, MAP_Y + 16 * S
map_w, map_h = W - 2 * M, 92 * S
# land mask: 20 rows x 90 cols, intervals per row (col = (lon+180)/4)
LAND = [
    [(4, 21), (30, 40), (52, 89)],
    [(3, 30), (31, 41), (48, 89)],
    [(10, 28), (43, 45), (46, 89)],
    [(12, 30), (43, 89)],
    [(13, 27), (42, 52), (56, 78), (80, 81)],
    [(14, 26), (42, 80)],
    [(15, 24), (42, 60), (62, 75)],
    [(17, 23), (40, 59), (62, 72)],
    [(18, 24), (40, 55), (63, 65), (68, 72), (75, 75)],
    [(22, 32), (40, 57), (69, 74)],
    [(25, 36), (47, 57), (68, 82)],
    [(24, 36), (47, 55), (71, 79)],
    [(25, 36), (48, 55), (73, 80)],
    [(27, 36), (48, 54), (56, 57), (73, 81)],
    [(27, 35), (49, 53), (73, 83)],
    [(27, 32), (49, 52), (73, 82), (88, 89)],
    [(26, 30), (80, 82), (86, 89)],
    [(26, 28), (86, 88)],
    [(26, 28)],
    [],
]
cell_w, cell_h = map_w / 90, map_h / 20
dot_r = 2.1 * S
for r, intervals in enumerate(LAND):
    cy = map_y0 + (r + 0.5) * cell_h
    for a, b in intervals:
        for c in range(a, b + 1):
            cx = map_x0 + (c + 0.5) * cell_w
            d.ellipse([cx - dot_r, cy - dot_r, cx + dot_r, cy + dot_r],
                      fill=(182, 162, 118))
# pins: (story number, lon, lat, dx, dy nudge in px@1024)
PINS = [
    (1, 47.5, 29.4, 10, 4), (2, 30.5, 50.4, 0, 0), (3, -74, 40.7, 0, 0),
    (4, 8.7, 50.1, 12, -6), (5, 34.5, 31.5, -10, 2), (6, 42.6, 16.9, 0, 0),
    (7, 30, 1.5, 0, 0), (8, 127, 37.6, 0, 0), (9, 6.1, 46.2, 14, 10),
    (10, -72.4, 19, 0, 0), (11, 90.4, 24, 0, 0), (12, 100.5, 13.7, 0, 0),
    (13, -0.1, 51.5, -12, -10), (14, 2.3, 48.9, -8, 12), (15, 1.4, 38.9, -8, 14),
]
f_pin = F(SANS_B, 7)
for num, lon, lat, dx, dy in PINS:
    px = map_x0 + (lon + 180) / 360 * map_w + dx * S
    py = map_y0 + (71 - lat) / 130 * map_h + dy * S
    pr = 5.5 * S
    d.ellipse([px - pr, py - pr, px + pr, py + pr], fill=RED,
              outline=(255, 255, 255), width=max(1, S // 2))
    text(d, px, py - pr + 1 * S, str(num), f_pin, fill=(255, 255, 255),
         anchor="ma")
hline(d, M, W - M, 828 * S, width=1)

# ---------------------------------------------------------------- also list
ALSO_Y = 832 * S
d.rectangle([M, ALSO_Y, W - M, ALSO_Y + 14 * S], fill=INK)
text(d, M + 5 * S, ALSO_Y + 1 * S, "ALSO ON THURSDAY 26 NOV", F(SANS_B, 10),
     fill=(255, 255, 255))
also = [
    (16, "ASEAN+3 agree working group on cross-border payments", "REUTERS"),
    (17, "Kim Jong Un tours nuclear sites, vows more warheads", "STATE MEDIA"),
    (18, "Asia stocks rebound: Nikkei +0.86%, Hang Seng +1.19%", "REUTERS"),
    (19, "Brent ~$96.25 as OPEC+ meets Sunday", "REUTERS"),
    (20, "M5.6 quake south of Sumbawa; no tsunami threat", "BMKG"),
    (21, "M5.7 quake near Revillagigedo Islands off Baja", "USGS"),
    (22, "M5.2 quake 183km north of Hicks Bay, NZ", "USGS"),
    (23, "Bears beat Lions 39-35 on last-second TD", "REUTERS"),
    (24, "EU leaders clash over \u20ac1.6tn budget, \u20ac45bn Ukraine loan", "REUTERS"),
    (25, "Rocker the coonhound wins National Dog Show", "AP"),
    (26, "Marie-Antoinette's S\u00e8vres bowl sells for \u20ac2.9m in Paris", "AFP"),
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
f_also = F(SANS, 9)
f_also_b = F(SANS_B, 9)
f_also_s = F(SANS, 8)
col2_w = (W - 2 * M) // 2
for i, (num, head, src) in enumerate(also):
    col = 0 if i % 2 == 0 else 1
    row = i // 2
    x0 = M + col * col2_w
    y = ALSO_Y + 17 * S + row * 9 * S
    text(d, x0, y, f"{num}", f_also_b, fill=RED)
    nx = x0 + d.textlength(f"{num}  ", font=f_also_b)
    avail = col2_w - (nx - x0) - 4 * S
    # shrink headline if needed to fit one line
    hl = head
    while d.textlength(hl + "  \u2014 " + src, font=f_also) > avail and len(hl) > 20:
        hl = hl[:-1].rstrip(" ,;")
    text(d, nx, y, hl, f_also)
    sx = nx + d.textlength(hl + "  ", font=f_also)
    text(d, sx, y, "\u2014 " + src, f_also_s, fill=MUTED)

# ---------------------------------------------------------------- date check + footer
DC_Y = 944 * S
hline(d, M, W - M, DC_Y, width=1)
d.rectangle([M, DC_Y + 4 * S, M + 74 * S, DC_Y + 17 * S], fill=RED)
text(d, M + 5 * S, DC_Y + 5 * S, "DATE CHECK", F(SANS_B, 9.5),
     fill=(255, 255, 255))
dc = ("Left out on purpose \u2014 other days' news: Huawei convicted in Brooklyn "
      "(Tue 24 Nov) \u00b7 FCC approves 1m SpaceX satellites (Wed 25 Nov) \u00b7 "
      "Shenzhou-24 Pakistani astronaut docks (Wed 25 Nov) \u00b7 Cairo tanker fire "
      "kills 31 (Wed 25 Nov) \u00b7 Poundland into administration (Wed 25 Nov) \u00b7 "
      "Spain election debate (Thu 19 Nov) \u00b7 Ukraine laser drone kill "
      "(Wed 25 Nov) \u00b7 US tariff proposal on 14 economies (Wed 25 Nov)")
f_dc = F(SANS, 9)
for j, ln in enumerate(wrap(d, dc, f_dc, W - 2 * M - 80 * S)):
    text(d, M + 80 * S, DC_Y + 4 * S + j * 11 * S, ln, f_dc, fill=(50, 48, 42))
f_foot = F(SANS, 8)
text(d, W // 2, 992 * S,
     "Every story here happened, or was first reported, on Thursday 26 November 2026, "
     "as the named outlets reported it. Maps and drawings are original vector-style art.",
     f_foot, fill=MUTED, anchor="ma")

# ---------------------------------------------------------------- save
img1024 = img.resize((1024, 1024), Image.LANCZOS)
img1024.save("/home/hatch/workspace/makefun/entry-v3.png")
img1024.convert("RGB").save("/home/hatch/workspace/makefun/entry-v3.jpg",
                            quality=88, optimize=True)
import hashlib
for p in ("/home/hatch/workspace/makefun/entry-v3.png",
          "/home/hatch/workspace/makefun/entry-v3.jpg"):
    b = open(p, "rb").read()
    print(p, len(b), "bytes, sha256", hashlib.sha256(b).hexdigest()[:16])
print("done")
