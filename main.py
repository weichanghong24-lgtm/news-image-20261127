#!/usr/bin/env python3
"""Build the make.fun news-image entry for 27 November 2026.

Dashboard layout: header, lead-story banner, hand-drawn world-map strip
with numbered story markers, 2x3 story cards with small hand-drawn
illustrations, and a two-line news ticker at the bottom.

Only Python standard library + Pillow. No network, no downloaded assets.
Deterministic: no randomness, no timestamps, fixed fonts and geometry.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 16

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
F_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
F_REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")

# Palette
PAPER = (246, 241, 231)
NAVY = (18, 50, 79)
NAVY_DARK = (12, 36, 58)
INK = (32, 40, 48)
MUTED = (96, 104, 112)
WHITE = (255, 255, 255)
MAP_BG = (216, 230, 238)
LAND = (46, 107, 122)
LAND_LINE = (28, 74, 88)
AMBER = (232, 163, 23)
RED = (192, 57, 43)
CARD_BG = (255, 255, 255)
CARD_LINE = (214, 206, 192)

STORY_COLORS = [
    (192, 57, 43),    # 1 Gulf - red
    (36, 113, 163),   # 2 US storm - blue
    (202, 111, 30),   # 3 Drone war - orange
    (125, 60, 152),   # 4 Gaza - purple
    (30, 132, 73),    # 5 Ebola - green
    (183, 149, 11),   # 6 NZ election - ochre
]

STORIES = [
    {
        "num": 1,
        "title": "GULF TENSIONS FLARE",
        "body": "Drones hit a Kuwait base and a Saudi Aramco refinery; "
                "Brent crude near $97.71 a barrel.",
        "icon": "derrick",
        "lon": 47, "lat": 29,
    },
    {
        "num": 2,
        "title": "US THANKSGIVING STORM",
        "body": "Severe storms on Thanksgiving Day knock out power to "
                "more than 800,000 homes.",
        "icon": "storm",
        "lon": -96, "lat": 39,
    },
    {
        "num": 3,
        "title": "RUSSIA-UKRAINE DRONE WAR",
        "body": "Russia fires 155 drones at Ukraine overnight; 110 shot "
                "down, one killed in Zaporizhzhia.",
        "icon": "drone",
        "lon": 32, "lat": 49,
    },
    {
        "num": 4,
        "title": "GAZA STRIKES KILL 10",
        "body": "Israeli strikes kill 10 Palestinians, including senior "
                "Hamas official Khaled Abu Nada.",
        "icon": "building",
        "lon": 34.5, "lat": 31.5,
    },
    {
        "num": 5,
        "title": "EBOLA SURGE IN CONGO",
        "body": "Confirmed cases pass 12,000, with 5,904 deaths reported "
                "in the outbreak.",
        "icon": "virus",
        "lon": 23, "lat": -3,
    },
    {
        "num": 6,
        "title": "NZ ELECTION DEADLOCK",
        "body": "The ruling coalition wins 65 of 130 seats - one short; "
                "the Opportunity Party holds the balance.",
        "icon": "ballot",
        "lon": 172, "lat": -41,
    },
]

TICKER_LINES = [
    "CAIRO TANKER FIRE KILLS 31  \u2022  KARACHI COLLAPSE: 7 DEAD, 14 MISSING",
    "SPAIN VOTES SUNDAY, CONSERVATIVES LEAD  \u2022  OPENAI SUES APPLE",
    "PIZZA HUT CO-FOUNDER DAN CARNEY, 95, DIES",
]

LEAD_HEADLINE = "EU SUMMIT ENDS WITHOUT A DEAL"
LEAD_BODY = ("After 12+ hours in Brussels, leaders fail to agree the "
             "2028-2034 budget and a \u20ac45bn Ukraine loan; "
             "the decision is delayed to December.")

# Simplified continent outlines as (lon, lat) points.
NORTH_AMERICA = [(-168, 66), (-156, 71), (-140, 70), (-128, 71), (-115, 69),
                 (-105, 68), (-95, 69), (-88, 66), (-82, 66), (-76, 62),
                 (-68, 58), (-60, 55), (-55, 47), (-60, 44), (-65, 44),
                 (-70, 42), (-74, 39), (-76, 35), (-80, 32), (-81, 26),
                 (-84, 30), (-89, 29), (-90, 21), (-94, 19), (-97, 16),
                 (-92, 15), (-88, 13), (-83, 9), (-79, 9), (-80, 7),
                 (-83, 9), (-86, 12), (-90, 14), (-95, 16), (-97, 16),
                 (-102, 18), (-105, 20), (-110, 23), (-114, 29),
                 (-117, 33), (-122, 37), (-124, 42), (-124, 48),
                 (-128, 51), (-132, 54), (-140, 60), (-148, 59),
                 (-158, 58), (-162, 55), (-165, 60), (-168, 66)]
GREENLAND = [(-58, 64), (-45, 60), (-40, 64), (-32, 68), (-25, 70),
             (-20, 74), (-30, 76), (-45, 76), (-55, 74), (-58, 70)]
SOUTH_AMERICA = [(-77, 7), (-72, 12), (-66, 11), (-62, 9), (-57, 6),
                 (-52, 5), (-50, 0), (-44, -3), (-35, -8), (-37, -13),
                 (-39, -17), (-41, -23), (-46, -24), (-49, -29),
                 (-53, -33), (-58, -38), (-62, -41), (-65, -45),
                 (-67, -50), (-69, -52), (-71, -54), (-74, -50),
                 (-74, -44), (-73, -37), (-71, -30), (-70, -22),
                 (-72, -18), (-77, -12), (-80, -6), (-81, -1),
                 (-80, 4), (-77, 7)]
EUROPE = [(-10, 37), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (2, 51),
          (5, 53), (8, 55), (8, 57), (11, 58), (10, 60), (6, 62),
          (10, 64), (14, 67), (19, 70), (24, 71), (30, 70), (32, 68),
          (38, 66), (44, 68), (50, 68), (55, 68), (60, 69), (65, 69),
          (68, 73), (72, 73), (70, 71), (66, 69), (60, 68), (54, 66),
          (50, 64), (48, 60), (45, 56), (42, 52), (40, 48), (38, 46),
          (35, 45), (33, 44), (30, 46), (28, 45), (26, 44), (23, 40),
          (22, 38), (20, 40), (18, 42), (15, 44), (12, 44), (8, 44),
          (4, 43), (3, 42), (0, 39), (-2, 37), (-6, 36), (-10, 37)]
AFRICA = [(-6, 35), (-10, 31), (-14, 28), (-17, 25), (-17, 21),
          (-17, 15), (-15, 11), (-13, 8), (-8, 5), (-4, 5), (0, 6),
          (6, 4), (9, 4), (12, 0), (13, -4), (12, -8), (13, -12),
          (12, -17), (13, -22), (15, -27), (17, -29), (19, -34),
          (25, -34), (30, -31), (33, -27), (36, -22), (38, -18),
          (40, -14), (41, -10), (43, -5), (46, -2), (51, 1), (51, 10),
          (47, 11), (43, 12), (40, 15), (38, 19), (37, 22), (35, 26),
          (33, 29), (31, 31), (28, 32), (24, 32), (20, 32), (16, 32),
          (12, 33), (10, 37), (6, 37), (0, 36), (-6, 35)]
ASIA = [(32, 36), (35, 36), (36, 33), (40, 38), (43, 41), (47, 39),
        (50, 37), (52, 31), (54, 27), (57, 26), (60, 25), (63, 25),
        (66, 25), (69, 24), (72, 21), (74, 20), (76, 15), (77, 8),
        (80, 8), (80, 13), (83, 17), (86, 20), (89, 22), (91, 22),
        (92, 18), (94, 17), (97, 16), (99, 12), (100, 8), (103, 2),
        (104, 2), (106, 9), (109, 12), (109, 17), (108, 21), (106, 20),
        (109, 19), (111, 21), (114, 22), (117, 23), (120, 25),
        (121, 28), (122, 31), (120, 34), (122, 37), (124, 40),
        (127, 40), (129, 38), (130, 42), (132, 43), (135, 44),
        (137, 45), (140, 41), (141, 44), (142, 49), (141, 53),
        (139, 56), (137, 59), (134, 60), (130, 61), (127, 63),
        (124, 65), (121, 68), (118, 71), (115, 73), (112, 74),
        (108, 75), (104, 76), (100, 76), (96, 76), (92, 75), (88, 75),
        (84, 74), (80, 73), (76, 72), (72, 71), (68, 69), (64, 69),
        (60, 69), (56, 68), (52, 68), (48, 68), (44, 68), (40, 67),
        (36, 66), (34, 64), (32, 61), (30, 59), (32, 56), (34, 52),
        (36, 48), (38, 46), (40, 44), (41, 42), (38, 40), (35, 38),
        (33, 36), (32, 36)]
AUSTRALIA = [(113, -22), (114, -28), (115, -33), (118, -35), (122, -34),
             (126, -32), (129, -32), (132, -32), (135, -35), (138, -35),
             (140, -38), (144, -38), (147, -39), (150, -37), (153, -32),
             (153, -27), (151, -24), (148, -20), (146, -19), (142, -15),
             (142, -11), (139, -14), (136, -12), (134, -12), (131, -12),
             (128, -14), (125, -16), (122, -17), (119, -20), (115, -21),
             (113, -22)]
NEW_ZEALAND = [(167, -45), (169, -43), (172, -41), (174, -39), (176, -38),
               (178, -38), (176, -40), (173, -42), (170, -44), (167, -45)]
UNITED_KINGDOM = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57),
                  (0, 53), (-1, 51), (-5, 50)]
JAPAN = [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37),
         (140, 39), (141, 41), (143, 42), (145, 44), (142, 44),
         (140, 42), (138, 38), (136, 36), (133, 34), (131, 32),
         (130, 31)]


def font(size, bold=False):
    return ImageFont.truetype(F_BOLD if bold else F_REG, size)


def wrap_text(draw, text, fnt, max_width):
    """Greedy word wrap using measured widths."""
    lines = []
    for para in text.split("\n"):
        words = para.split(" ")
        cur = ""
        for word in words:
            trial = (cur + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= max_width or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def draw_centered(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)


# ---------------------------------------------------------------- icons
def icon_derrick(d, cx, cy):
    # Oil derrick with flame.
    d.line([(cx - 24, cy + 28), (cx, cy - 26), (cx + 24, cy + 28)],
           fill=(70, 70, 70), width=4)
    d.line([(cx - 24, cy + 28), (cx + 24, cy + 28)], fill=(70, 70, 70), width=4)
    d.line([(cx - 13, cy + 6), (cx + 13, cy + 6)], fill=(70, 70, 70), width=3)
    d.line([(cx - 7, cy - 10), (cx + 7, cy - 10)], fill=(70, 70, 70), width=3)
    d.line([(cx - 34, cy + 28), (cx + 34, cy + 28)], fill=(120, 110, 95), width=3)
    flame = [(cx - 7, cy - 28), (cx - 2, cy - 44), (cx + 3, cy - 34),
             (cx + 8, cy - 28), (cx + 3, cy - 22), (cx - 3, cy - 22)]
    d.polygon(flame, fill=(230, 126, 34))
    d.polygon([(cx - 3, cy - 28), (cx, cy - 36), (cx + 3, cy - 28),
               (cx, cy - 24)], fill=(241, 196, 15))


def icon_storm(d, cx, cy):
    # Cloud, lightning bolt, rain.
    d.ellipse([cx - 30, cy - 16, cx - 2, cy + 12], fill=(93, 109, 126))
    d.ellipse([cx - 16, cy - 26, cx + 14, cy + 4], fill=(93, 109, 126))
    d.ellipse([cx + 4, cy - 14, cx + 30, cy + 12], fill=(93, 109, 126))
    d.rectangle([cx - 28, cy - 2, cx + 28, cy + 12], fill=(93, 109, 126))
    bolt = [(cx + 4, cy + 8), (cx - 6, cy + 28), (cx + 1, cy + 28),
            (cx - 4, cy + 44), (cx + 12, cy + 20), (cx + 4, cy + 20)]
    d.polygon(bolt, fill=(241, 196, 15))
    for rx in (-24, 22):
        d.line([(cx + rx, cy + 22), (cx + rx - 3, cy + 32)],
               fill=(52, 152, 219), width=3)


def icon_drone(d, cx, cy):
    # Quadcopter drone.
    for dx, dy in ((-26, -14), (26, -14), (-26, 14), (26, 14)):
        d.line([(cx, cy), (cx + dx, cy + dy)], fill=(70, 70, 70), width=3)
        d.ellipse([cx + dx - 13, cy + dy - 3, cx + dx + 13, cy + dy + 3],
                  fill=(93, 109, 126))
    d.rounded_rectangle([cx - 13, cy - 8, cx + 13, cy + 8], radius=5,
                        fill=(44, 62, 80))
    d.ellipse([cx - 4, cy - 3, cx + 4, cy + 5], fill=(52, 152, 219))
    star = [(cx + 30, cy - 34), (cx + 33, cy - 27), (cx + 40, cy - 27),
            (cx + 35, cy - 22), (cx + 37, cy - 15), (cx + 30, cy - 19),
            (cx + 23, cy - 15), (cx + 25, cy - 22), (cx + 20, cy - 27),
            (cx + 27, cy - 27)]
    d.polygon(star, fill=(241, 196, 15))


def icon_building(d, cx, cy):
    # Damaged building with rubble.
    d.rectangle([cx - 20, cy - 24, cx + 20, cy + 28], fill=(171, 183, 184),
                outline=(93, 109, 126), width=2)
    for wy in (-14, 0, 14):
        for wx in (-12, 2):
            d.rectangle([cx + wx, cy + wy, cx + wx + 8, cy + wy + 8],
                        fill=(44, 62, 80))
    crack = [(cx + 4, cy - 24), (cx - 2, cy - 12), (cx + 6, cy - 2),
             (cx - 2, cy + 10), (cx + 4, cy + 20)]
    d.line(crack, fill=(44, 62, 80), width=2)
    d.polygon([(cx - 26, cy + 28), (cx - 14, cy + 16), (cx - 4, cy + 28)],
              fill=(127, 140, 141))
    d.polygon([(cx + 2, cy + 28), (cx + 14, cy + 18), (cx + 26, cy + 28)],
              fill=(127, 140, 141))


def icon_virus(d, cx, cy):
    # Virus: spiked circle.
    for k in range(8):
        ang = k * 3.141592653589793 / 4.0
        x1 = cx + 20 * _cos(ang)
        y1 = cy + 20 * _sin(ang)
        x2 = cx + 29 * _cos(ang)
        y2 = cy + 29 * _sin(ang)
        d.line([(x1, y1), (x2, y2)], fill=(192, 57, 43), width=3)
        d.ellipse([x2 - 3, y2 - 3, x2 + 3, y2 + 3], fill=(192, 57, 43))
    d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=(192, 57, 43))
    d.ellipse([cx - 11, cy - 8, cx - 3, cy + 0], fill=(255, 255, 255))
    d.ellipse([cx + 4, cy + 3, cx + 12, cy + 11], fill=(255, 255, 255))
    d.ellipse([cx + 2, cy - 12, cx + 8, cy - 6], fill=(255, 255, 255))


def _cos(a):
    import math
    return math.cos(a)


def _sin(a):
    import math
    return math.sin(a)


def icon_ballot(d, cx, cy):
    # Ballot box with a checked paper slip.
    d.polygon([(cx - 14, cy - 30), (cx + 8, cy - 36), (cx + 14, cy - 18),
               (cx - 6, cy - 12)], fill=(255, 255, 255),
              outline=(44, 62, 80))
    d.line([(cx - 10, cy - 24), (cx - 4, cy - 18), (cx + 8, cy - 30)],
           fill=(30, 132, 73), width=3)
    d.rectangle([cx - 24, cy - 8, cx + 24, cy + 28], fill=(36, 113, 163),
                outline=(18, 50, 79), width=2)
    d.line([(cx - 12, cy - 8), (cx + 12, cy - 8)], fill=(18, 50, 79), width=4)
    d.line([(cx - 16, cy + 8), (cx + 16, cy + 8)], fill=(255, 255, 255), width=3)
    d.line([(cx - 16, cy + 18), (cx + 8, cy + 18)], fill=(255, 255, 255), width=3)


ICONS = {
    "derrick": icon_derrick,
    "storm": icon_storm,
    "drone": icon_drone,
    "building": icon_building,
    "virus": icon_virus,
    "ballot": icon_ballot,
}


# ---------------------------------------------------------------- render
def render_image():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header band
    d.rounded_rectangle([MARGIN, MARGIN, W - MARGIN, 96], radius=10, fill=NAVY)
    d.text((MARGIN + 20, 30), "THE WORLD IN ONE IMAGE",
           font=font(36, bold=True), fill=WHITE)
    date_text = "FRIDAY 27 NOVEMBER 2026"
    dw = d.textlength(date_text, font=font(21, bold=True))
    d.text((W - MARGIN - 20 - dw, 28), date_text,
           font=font(21, bold=True), fill=AMBER)
    sub = "MAKE.FUN  \u00b7  NEWS IMAGE"
    sw = d.textlength(sub, font=font(14, bold=True))
    d.text((W - MARGIN - 20 - sw, 58), sub, font=font(14, bold=True),
           fill=(180, 200, 215))

    # ---- lead story banner
    d.rounded_rectangle([MARGIN, 104, W - MARGIN, 184], radius=10, fill=CARD_BG,
                        outline=CARD_LINE, width=1)
    d.rounded_rectangle([MARGIN, 104, MARGIN + 10, 184], radius=10, fill=RED)
    d.rectangle([MARGIN + 5, 104, MARGIN + 10, 184], fill=RED)
    d.text((MARGIN + 26, 114), LEAD_HEADLINE, font=font(27, bold=True), fill=NAVY)
    lead_lines = wrap_text(d, LEAD_BODY, font(17), W - 2 * MARGIN - 52)
    ly = 148
    for line in lead_lines:
        d.text((MARGIN + 26, ly), line, font=font(17), fill=INK)
        ly += 21

    # ---- world map strip
    map_x, map_y, map_w, map_h = MARGIN, 192, W - 2 * MARGIN, 184
    d.rounded_rectangle([map_x, map_y, map_x + map_w, map_y + map_h],
                        radius=10, fill=MAP_BG)

    def project(lon, lat):
        x = map_x + (lon + 180.0) / 360.0 * map_w
        y = map_y + (78.0 - lat) / 136.0 * map_h
        return (x, y)

    # Graticule
    for lon in range(-150, 181, 30):
        x = map_x + (lon + 180.0) / 360.0 * map_w
        d.line([(x, map_y + 4), (x, map_y + map_h - 4)], fill=(196, 214, 224),
               width=1)
    for lat in (60, 30, 0, -30):
        y = map_y + (78.0 - lat) / 136.0 * map_h
        d.line([(map_x + 4, y), (map_x + map_w - 4, y)], fill=(196, 214, 224),
               width=1)

    for poly in (ASIA, NORTH_AMERICA, SOUTH_AMERICA, AFRICA, EUROPE,
                 AUSTRALIA, GREENLAND, NEW_ZEALAND, UNITED_KINGDOM, JAPAN):
        pts = [project(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_LINE)

    # Continent labels (placed over ocean so they stay readable)
    labels = [("NORTH AMERICA", -155, 30), ("SOUTH AMERICA", -20, -30),
              ("AFRICA", 15, -42), ("ASIA", 95, -5), ("AUSTRALIA", 135, -45)]
    for text, lon, lat in labels:
        x, y = project(lon, lat)
        fnt = font(11, bold=True)
        tw = d.textlength(text, font=fnt)
        d.text((x - tw / 2, y - 6), text, font=fnt, fill=(70, 92, 104))

    # Brussels star for the lead story
    bx, by = project(4.4, 50.9)
    star = [(bx, by - 11), (bx + 3, by - 4), (bx + 11, by - 4),
            (bx + 5, by + 1), (bx + 7, by + 9), (bx, by + 4),
            (bx - 7, by + 9), (bx - 5, by + 1), (bx - 11, by - 4),
            (bx - 3, by - 4)]
    d.polygon(star, fill=AMBER, outline=(150, 100, 10))
    blabel = "BRUSSELS"
    bfnt = font(11, bold=True)
    btw = d.textlength(blabel, font=bfnt)
    d.rounded_rectangle([bx - 16 - btw - 10, by - 19, bx - 16, by - 2],
                        radius=4, fill=MAP_BG)
    d.text((bx - 16 - btw - 5, by - 16), blabel, font=bfnt, fill=NAVY_DARK)

    # Numbered story markers
    for s in STORIES:
        x, y = project(s["lon"], s["lat"])
        color = STORY_COLORS[s["num"] - 1]
        d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=color,
                  outline=WHITE, width=2)
        num = str(s["num"])
        nw = d.textlength(num, font=font(14, bold=True))
        d.text((x - nw / 2, y - 9), num, font=font(14, bold=True), fill=WHITE)

    # Map caption, bottom-left over empty Pacific
    d.text((map_x + 14, map_y + map_h - 26), "WHERE THE NEWS HAPPENED",
           font=font(13, bold=True), fill=(90, 110, 122))

    # ---- story cards: 2 columns x 3 rows
    card_w = (W - 2 * MARGIN - 12) // 2
    card_h = 172
    card_y0 = 384
    for idx, s in enumerate(STORIES):
        row, col = divmod(idx, 2)
        cx0 = MARGIN + col * (card_w + 12)
        cy0 = card_y0 + row * (card_h + 8)
        color = STORY_COLORS[idx]
        d.rounded_rectangle([cx0, cy0, cx0 + card_w, cy0 + card_h], radius=10,
                            fill=CARD_BG, outline=CARD_LINE, width=1)
        # Icon panel
        d.rounded_rectangle([cx0, cy0, cx0 + 108, cy0 + card_h], radius=10,
                            fill=(238, 240, 236))
        d.rectangle([cx0 + 88, cy0, cx0 + 108, cy0 + card_h],
                    fill=(238, 240, 236))
        ICONS[s["icon"]](d, cx0 + 54, cy0 + card_h // 2)
        # Number badge
        bx0, by0 = cx0 + card_w - 18, cy0 + 18
        d.ellipse([bx0 - 13, by0 - 13, bx0 + 13, by0 + 13], fill=color,
                  outline=WHITE, width=2)
        num = str(s["num"])
        nw = d.textlength(num, font=font(14, bold=True))
        d.text((bx0 - nw / 2, by0 - 9), num, font=font(14, bold=True),
               fill=WHITE)
        # Text
        tx = cx0 + 122
        tw = card_w - 122 - 18
        title_lines = wrap_text(d, s["title"], font(20, bold=True), tw)
        ty = cy0 + 14
        for line in title_lines:
            d.text((tx, ty), line, font=font(20, bold=True), fill=NAVY)
            ty += 25
        body_lines = wrap_text(d, s["body"], font(16), tw)
        ty += 4
        for line in body_lines:
            d.text((tx, ty), line, font=font(16), fill=INK)
            ty += 21

    # ---- ticker band
    tick_y0, tick_y1 = 924, 1008
    d.rounded_rectangle([MARGIN, tick_y0, W - MARGIN, tick_y1], radius=10,
                        fill=NAVY_DARK)
    ty = tick_y0 + 8
    for line in TICKER_LINES:
        draw_centered(d, W // 2, ty, line, font(17, bold=True), AMBER)
        ty += 25

    return img


def save_entry(path):
    img = render_image()
    img.save(path, "PNG")


if __name__ == "__main__":
    import sys
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        sys.stderr.write("MAKEFUN_OUTPUT_DIR is not set\n")
        sys.exit(1)
    os.makedirs(out_dir, exist_ok=True)
    save_entry(os.path.join(out_dir, "entry.png"))
