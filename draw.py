#!/usr/bin/env python3
"""Draw the news-image-20261204 broadsheet: one image summing up the world
news of Friday 4 December 2026. 1024x1024 PNG, drawn with PIL.

Every story below was verified against reporting dated 4 Dec 2026 (see
README.md for the source list). Nothing is invented.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

INK = (18, 18, 18)
PAPER = (250, 247, 238)
RED = (178, 34, 28)
BLUE = (24, 68, 128)
GREY = (110, 108, 100)
LIGHT = (232, 228, 218)
GOLD = (176, 132, 20)

FONT_DIRS = ["/usr/share/fonts/truetype/dejavu",
              "/usr/share/fonts/truetype/liberation"]


def font(name, size):
    for d in FONT_DIRS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


F_SERIF = "DejaVuSerif-Bold.ttf"
F_SANS = "DejaVuSans.ttf"
F_SANSB = "DejaVuSans-Bold.ttf"
F_SERIFR = "DejaVuSerif.ttf"


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def wrap(draw, s, f, max_w):
    """Greedy word wrap into lines fitting max_w pixels."""
    words = s.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_w(draw, t, f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, s, f, max_w, fill=INK, leading=None):
    lh = leading or int(f.size * 1.28)
    for ln in wrap(draw, s, f, max_w):
        draw.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


def rule(draw, x0, y, x1, wdt=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=wdt)


# ---------------------------------------------------------------- stories
HEROES = [
    ("1  BLAST AT RUSSIA'S NUCLEAR HEART",
     "Sarov: 5 killed, no radiation leak",
     "An explosion at the Sarov nuclear arms research centre killed five "
     "staff. Officials said radiation levels were normal and there was no "
     "threat to the public.",
     "sarov"),
    ("2  THE AI TRADE CRACKS",
     "Nvidia -7.8% as Wall St slides",
     "Nvidia fell 7.8% to $138.81 after a late SEC filing and a bruising "
     "Senate hearing for chief Jensen Huang. The Nasdaq fell 2.37% and "
     "Bitcoin slid about 15% to $45,200.",
     "nvidia"),
    ("3  PAPUA UNREST: TOLL 62",
     "11,111 displaced as violence spreads",
     "Police in Indonesia said at least 62 people have died in days of "
     "unrest across Papua, 39 of them in Wamena, with 69 injured and "
     "11,111 people displaced.",
     "papua"),
]

REGIONS = [
    ("EUROPE", RED, [
        "Kremlin 'Burnham-Macron call' transcript is fake, say London and Paris",
        "EU releases \u20ac1.79bn for Ukraine defence",
        "Rubio: Russia 'isn't serious' about peace talks",
        "Europe vows tougher clampdown on shadow fleet",
        "France: 5.6m in poverty, worst in 20 years",
        "Kyiv hit again as Russian drone raids grow",
        "Italy hit by nationwide strike",
    ]),
    ("MIDDLE EAST", BLUE, [
        "Houthi strike on Saudi base kills Syria navy chief",
        "Gaza force could enter within 30-60 days",
        "Hezbollah backers block Beirut roads",
        "Iran hosts neighbours' summit, seeks relief",
        "Eisenkot still trying to form Israeli govt",
        "US blockade has redirected 163 ships",
    ]),
    ("ASIA", (20, 110, 70), [
        "Kim Jong Un returns home from China visit",
        "Philippine VP testifies at impeachment trial",
        "Nepal declares Aug flood missing dead",
        "Senegal asks TikTok to curb boat-crossing posts",
        "Mexico tech exports surge, central bank says",
        "Rayong 5-1 Sukhothai; Joao Felipe treble",
    ]),
    ("AFRICA", (140, 90, 10), [
        "Gambia votes Sat: 1.15m voters, 1,773 booths",
        "Congo Ebola: 12,550 cases, 6,209 dead (WHO)",
        "Congo rebel violence rages on, a year after Trump claim",
        "South Sudan, Sudan conclude oil talks",
        "S. Sudan voter sign-up ends 5 Dec; polls 11 Feb",
        "Gambia's Barrow seeks a third term",
    ]),
    ("THE AMERICAS", (110, 40, 110), [
        "Bitcoin falls ~15% to about $45,200",
        "US jobs: payrolls -6,000; jobless rate 4.0%",
        "Trump backs Nvidia chief Huang",
        "Bolton jailed 6 months in documents case",
        "California-Tijuana storm kills at least 3",
        "Gonzalez returns to Venezuela from exile",
        "Canadian pilot drops leaflets over Havana",
    ]),
    ("CLIMATE & TECH", (10, 110, 120), [
        "Sydney bakes at 39C in first summer heatwave",
        "UN: keep humans in control of nuclear arms",
        "TSMC lifts Arizona chip bet to $365bn",
        "OECD lifts 2026 growth forecast to 3.2%",
        "Gold $3,785; Brent crude $90.50",
        "Fed hike on 9 Dec seen ~91% likely",
    ]),
]

NUMBERS = [
    ("62", "dead in Papua unrest"),
    ("5", "killed in Sarov blast"),
    ("-7.8%", "Nvidia shares"),
    ("-6,000", "US jobs in Nov"),
    ("39\u00b0C", "Sydney heatwave"),
    ("$45,200", "Bitcoin, down ~15%"),
]

TIMELINE = [
    ("13:30", "US jobs shock:\npayrolls -6,000"),
    ("15:00", "Sarov blast\nreported: 5 dead"),
    ("18:30", "Gaza force could\nenter in 30-60 days"),
    ("21:30", "Nvidia late SEC\nfiling; shares -7.8%"),
    ("22:00", "Bitcoin near\n$45,200, down ~15%"),
]

# lon/lat polygons for a stylised world map
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
     (-75, 62), (-60, 55), (-55, 47), (-65, 45), (-75, 35), (-80, 25),
     (-85, 30), (-95, 20), (-105, 20), (-115, 30), (-125, 40), (-125, 50),
     (-140, 60), (-155, 58), (-165, 60)],
    [(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-22, 70), (-25, 76),
     (-40, 80), (-55, 76), (-60, 70)],
    [(-80, 10), (-75, 5), (-70, 10), (-60, 5), (-50, 0), (-40, -5),
     (-35, -10), (-40, -20), (-48, -28), (-55, -35), (-65, -40), (-70, -50),
     (-73, -53), (-70, -40), (-72, -30), (-75, -20), (-80, -10)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
     (40, 15), (48, 11), (51, 10), (44, 0), (40, -10), (35, -18), (32, -28),
     (25, -34), (18, -32), (12, -18), (9, 4), (-8, 5)],
    [(0, 37), (10, 37), (20, 40), (30, 36), (35, 36), (40, 40), (45, 42),
     (50, 45), (60, 50), (70, 55), (80, 60), (90, 65), (100, 70), (110, 73),
     (130, 72), (150, 70), (170, 66), (178, 65), (170, 60), (160, 55),
     (150, 60), (140, 50), (135, 45), (127, 40), (122, 38), (115, 30),
     (108, 20), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20), (80, 15),
     (77, 8), (72, 20), (65, 25), (60, 25), (55, 26), (50, 29), (48, 30),
     (44, 29), (40, 35), (35, 36), (30, 36), (25, 40), (20, 40), (10, 44),
     (0, 44)],
    [(113, -22), (114, -30), (115, -35), (125, -32), (130, -32), (135, -35),
     (140, -38), (145, -38), (150, -37), (153, -27), (150, -22), (145, -15),
     (140, -17), (135, -12), (130, -12), (125, -14), (120, -20)],
]

DOTS = [  # (number, lon, lat, label)
    (1, 43, 55, "Sarov"), (2, 30, 50, "Kyiv"), (3, 35, 31, "Gaza"),
    (4, 141, -4, "Papua"), (5, 151, -34, "Sydney"), (6, -77, 39, "Washington"),
    (7, -16, 13, "Banjul"), (8, 25, -2, "Congo"),
]


def project(lon, lat, x0, y0, x1, y1):
    x = x0 + (lon + 180.0) / 360.0 * (x1 - x0)
    y = y0 + (80.0 - lat) / 160.0 * (y1 - y0)
    return x, y


# ---------------------------------------------------------------- scenes
def scene_sarov(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 44, 58))
    # ground + facility blocks
    d.rectangle([x, y + h - 42, x + w, y + h], fill=(24, 28, 36))
    d.rectangle([x + 18, y + h - 78, x + 78, y + h - 42], fill=(120, 124, 132))
    d.rectangle([x + 88, y + h - 66, x + 150, y + h - 42], fill=(96, 100, 110))
    d.rectangle([x + 160, y + h - 88, x + 215, y + h - 42], fill=(120, 124, 132))
    # dome
    d.pieslice([x + 160, y + h - 108, x + 215, y + h - 66], 180, 360,
               fill=(150, 154, 162))
    # explosion burst
    cx, cy = x + w - 78, y + 52
    for r, col in [(46, (255, 140, 30)), (34, (255, 190, 60)),
                   (22, (255, 230, 140))]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    for ang in range(0, 360, 30):
        import math
        a = math.radians(ang)
        d.line([(cx + 40 * math.cos(a), cy + 40 * math.sin(a)),
                (cx + 58 * math.cos(a), cy + 58 * math.sin(a))],
               fill=(255, 140, 30), width=4)
    # smoke
    for sx, sy, sr in [(x + 60, y + 34, 16), (x + 90, y + 24, 20),
                       (x + 122, y + 34, 14)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(90, 92, 98))
    d.rectangle([x + 8, y + h - 30, x + 96, y + h - 8], fill=RED)
    d.text((x + 14, y + h - 28), "5 KILLED", font=font(F_SANSB, 15),
           fill=(255, 255, 255))


def scene_nvidia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 22, 34))
    # falling chart (right side, clear of the chip)
    pts = [(x + 108, y + 26), (x + 145, y + 34), (x + 182, y + 32),
           (x + 219, y + 50), (x + 256, y + 48), (x + 285, y + 66)]
    d.line(pts, fill=(255, 70, 60), width=5, joint="curve")
    for px, py in pts:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 200, 190))
    # chip
    cx, cy = x + 52, y + h - 48
    d.rectangle([cx - 26, cy - 26, cx + 26, cy + 26], fill=(30, 60, 90),
                outline=(120, 180, 255), width=2)
    d.rectangle([cx - 12, cy - 12, cx + 12, cy + 12], fill=(60, 120, 180))
    for k in range(-1, 2):
        d.line([(cx + k * 14, cy - 34), (cx + k * 14, cy - 26)],
               fill=(120, 180, 255), width=3)
        d.line([(cx + k * 14, cy + 26), (cx + k * 14, cy + 34)],
               fill=(120, 180, 255), width=3)
    d.text((x + 92, y + h - 66), "-7.8%", font=font(F_SANSB, 34),
           fill=(255, 70, 60))
    d.text((x + 92, y + h - 30), "NVDA  $138.81", font=font(F_SANSB, 15),
           fill=(220, 220, 220))


def scene_papua(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 225, 200))
    # hills
    d.polygon([(x, y + h), (x, y + 96), (x + 110, y + 52), (x + 210, y + 96),
               (x + w, y + 70), (x + w, y + h)], fill=(90, 140, 80))
    d.polygon([(x, y + h), (x, y + 118), (x + 140, y + 84), (x + w, y + 118),
               (x + w, y + h)], fill=(60, 110, 60))
    # sun
    d.ellipse([x + w - 62, y + 14, x + w - 22, y + 54], fill=(240, 200, 60))
    # houses
    for hx in (x + 26, x + 96, x + 176):
        d.polygon([(hx, y + 108), (hx + 18, y + 92), (hx + 36, y + 108)],
                  fill=(150, 60, 40))
        d.rectangle([hx + 4, y + 108, hx + 32, y + 128], fill=(230, 220, 200))
    # people dots + red markers
    for px, py in [(x + 240, y + 118), (x + 258, y + 124), (x + 226, y + 128)]:
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(30, 30, 30))
    d.rectangle([x + 8, y + h - 30, x + 108, y + h - 8], fill=RED)
    d.text((x + 14, y + h - 28), "TOLL: 62", font=font(F_SANSB, 15),
           fill=(255, 255, 255))


SCENES = {"sarov": scene_sarov, "nvidia": scene_nvidia, "papua": scene_papua}


# ---------------------------------------------------------------- build
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 24  # margin
    CW = W - 2 * M

    # ---- masthead
    y = 14
    d.text((M, y), "THE WORLD IN ONE DAY",
           font=font(F_SERIF, 46), fill=INK)
    tw = text_w(d, "THE WORLD IN ONE DAY", font(F_SERIF, 46))
    d.text((M + tw + 18, y + 22), "A BROADSHEET IN ONE IMAGE",
           font=font(F_SANSB, 13), fill=GREY)
    y += 56
    rule(d, M, y, W - M, 3)
    y += 8
    d.text((M, y), "FRIDAY  4  DECEMBER  2026",
           font=font(F_SERIF, 40), fill=RED)
    y += 52
    d.text((M, y), "One day. Every region. Every story checked against the reporting of that day.",
           font=font(F_SANS, 15), fill=INK)
    y += 20
    rule(d, M, y, W - M, 2)

    # ---- date check box
    y += 6
    d.rectangle([M, y, W - M, y + 28], outline=RED, width=2)
    d.text((M + 10, y + 5),
           "DATE CHECK: every story below is dated Friday 4 December 2026. "
           "One figure is older: the Congo Ebola toll is the WHO update of 2 Dec.",
           font=font(F_SANSB, 12), fill=RED)
    y += 34

    # ---- heroes
    col_w = (CW - 2 * 12) // 3
    hy = y
    for i, (kick, head, body, kind) in enumerate(HEROES):
        x = M + i * (col_w + 12)
        d.text((x, hy), kick, font=font(F_SANSB, 12), fill=RED)
        SCENES[kind](d, x, hy + 20, col_w, 118)
        yy = hy + 146
        yy = draw_wrapped(d, x, yy, head, font(F_SERIF, 19), col_w, leading=23)
        yy = draw_wrapped(d, x, yy + 2, body, font(F_SANS, 13), col_w,
                          leading=15)
    y = hy + 252
    rule(d, M, y, W - M, 2)

    # ---- map + by the numbers
    y += 10
    map_x0, map_y0, map_x1, map_y1 = M, y, M + 620, y + 128
    d.text((M, y), "WHERE IT HAPPENED", font=font(F_SANSB, 12), fill=INK)
    my = y + 16
    for poly in CONTINENTS:
        pts = [project(lon, lat, map_x0, my, map_x1, my + 96) for lon, lat in poly]
        d.polygon(pts, fill=(196, 200, 190), outline=(120, 120, 112))
    # Indonesia + UK + Japan dots of land
    for lon, lat, r in [(110, -2, 4), (120, -4, 3), (135, -6, 3), (-2, 54, 3),
                        (138, 37, 3)]:
        px, py = project(lon, lat, map_x0, my, map_x1, my + 96)
        d.ellipse([px - r, py - r, px + r, py + r], fill=(196, 200, 190))
    for num, lon, lat, label in DOTS:
        px, py = project(lon, lat, map_x0, my, map_x1, my + 96)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((px - 3, py - 7), str(num), font=font(F_SANSB, 10),
               fill=(255, 255, 255))
    d.text((M, my + 100),
           "1 Sarov  2 Kyiv  3 Gaza  4 Papua  5 Sydney  6 Washington  "
           "7 Banjul  8 Congo",
           font=font(F_SANS, 11), fill=GREY)
    # numbers column
    nx = M + 640
    d.text((nx, y), "BY THE NUMBERS", font=font(F_SANSB, 12), fill=INK)
    ny = y + 20
    for i, (num, lab) in enumerate(NUMBERS):
        col = i % 2
        row = i // 2
        bx = nx + col * 168
        by = ny + row * 40
        d.text((bx, by), num, font=font(F_SANSB, 20), fill=RED)
        d.text((bx, by + 22), lab, font=font(F_SANS, 11), fill=INK)
    y = my + 118
    rule(d, M, y, W - M, 2)

    # ---- timeline
    y += 8
    d.text((M, y), "THE DAY IN FIVE MOMENTS  (UTC)",
           font=font(F_SANSB, 12), fill=INK)
    ty = y + 22
    rule(d, M, ty + 6, W - M, 1, fill=GREY)
    seg = CW // 5
    for i, (t, lab) in enumerate(TIMELINE):
        cx = M + seg * i + seg // 2
        d.ellipse([cx - 6, ty, cx + 6, ty + 12], fill=BLUE)
        d.text((cx - 20, ty + 16), t, font=font(F_SANSB, 12), fill=BLUE)
        lines = lab.split("\n")
        ly = ty + 32
        for ln in lines:
            lw = text_w(d, ln, font(F_SANS, 11))
            d.text((cx - lw / 2, ly), ln, font=font(F_SANS, 11), fill=INK)
            ly += 12
    y = ty + 58
    rule(d, M, y, W - M, 2)

    # ---- region stories: 3 columns x 2 rows
    y += 8
    rcol_w = (CW - 2 * 12) // 3
    rrow_h = 150
    for i, (name, color, stories) in enumerate(REGIONS):
        col = i % 3
        row = i // 3
        x = M + col * (rcol_w + 12)
        ry = y + row * (rrow_h + 6)
        d.rectangle([x, ry, x + rcol_w, ry + 20], fill=color)
        d.text((x + 6, ry + 3), name, font=font(F_SANSB, 12),
               fill=(255, 255, 255))
        sy = ry + 25
        for s in stories:
            sy = draw_wrapped(d, x, sy, "\u2022  " + s, font(F_SANS, 12),
                              rcol_w - 4, leading=13)
            sy += 1
    y = y + 2 * rrow_h + 6

    # ---- footer
    rule(d, M, y + 2, W - M, 2)
    d.text((M, y + 8),
           "All 41 stories dated Friday 4 December 2026  \u2022  Sources: AP, Reuters, "
           "BLS, WSJ, NYT, Semafor, SSBC  \u2022  Full source list in README.md",
           font=font(F_SANS, 11), fill=GREY)

    img.save(OUT, optimize=True)
    print("saved", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()
