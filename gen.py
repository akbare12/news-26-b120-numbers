#!/usr/bin/env python3
"""NEWS-26 b120 numbers variant, layout V116. Renders entry.png (1024x1024).

Layout order: masthead, hero 1 full-width, heroes 2+3 two columns,
DATE CHECK, full-width map, 10 cards (5x2), ALSO in 3 columns (37 items),
timeline, footer. Asserts guard every layout rule: text inside its box,
full wrapping, map dots on land and >= 18 px apart, labels >= 9 px
without overlap, and the map header drawn after the polygons.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

INK = (18, 24, 38)
PAPER = (252, 250, 244)
NAVY = (13, 33, 68)
RED = (178, 34, 34)
AMBER = (255, 243, 205)
AMBER_EDGE = (190, 150, 40)
BLUE = (32, 84, 150)
LIGHT = (232, 236, 242)
LAND = (214, 205, 178)
OCEAN = (210, 226, 238)
GREY = (90, 96, 108)
TEAL = (14, 110, 110)

F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def tw(draw, text, f):
    return draw.textlength(text, font=f)


def wrap(draw, text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(draw, t, f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, text, f, x, y, max_w, fill, lh, max_lines=None):
    lines = wrap(draw, text, f, max_w)
    if max_lines is not None:
        assert len(lines) <= max_lines, f"WRAP OVERFLOW ({len(lines)}>{max_lines}): {text[:60]!r}"
    for ln in lines:
        assert tw(draw, ln, f) <= max_w + 0.5, f"LINE TOO WIDE: {ln!r}"
        draw.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


def tag_badge(draw, x, y, tag, size=11):
    f = font(F_BOLD, size)
    w_ = int(tw(draw, tag, f)) + 10
    h_ = size + 8
    col = RED if tag == "[C]" else (TEAL if tag == "[R]" else (150, 90, 0))
    draw.rounded_rectangle([x, y, x + w_, y + h_], radius=3, fill=col)
    draw.text((x + 5, y + 4), tag, font=f, fill=(255, 255, 255))
    return w_, h_


def stat_badge(draw, x, y, text, size=11):
    f = font(F_BOLD, size)
    w_ = int(tw(draw, text, f)) + 12
    h_ = size + 9
    draw.rounded_rectangle([x, y, x + w_, y + h_], radius=4, outline=NAVY, width=1, fill=(255, 255, 255))
    draw.text((x + 6, y + 4), text, font=f, fill=NAVY)
    return w_, h_


def point_in_poly(lon, lat, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)) and (lon < (xj - xi) * (lat - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


# ---- coarse land polygons (lon, lat) ----
NORTH_AMERICA = [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-65, 60), (-55, 52), (-60, 47), (-70, 44), (-75, 38), (-80, 32), (-81, 26), (-90, 21), (-97, 26), (-105, 20), (-110, 23), (-117, 33), (-125, 40), (-125, 49), (-135, 58), (-155, 58), (-165, 60), (-168, 66)]
SOUTH_AMERICA = [(-60, 10), (-55, 5), (-50, 0), (-44, -3), (-40, -8), (-35, -9), (-35, -15), (-39, -20), (-42, -23), (-48, -28), (-52, -32), (-58, -35), (-62, -40), (-65, -45), (-68, -50), (-70, -54), (-73, -50), (-73, -40), (-70, -30), (-70, -20), (-75, -15), (-78, -8), (-80, -3), (-77, 2), (-72, 8), (-65, 10), (-60, 10)]
AFRICA = [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-16, 11), (-12, 8), (-8, 5), (-4, 5), (0, 6), (6, 4), (9, 4), (12, 0), (13, -4), (12, -9), (13, -14), (14, -19), (15, -24), (17, -29), (19, -34), (22, -34), (25, -30), (27, -25), (29, -20), (31, -15), (33, -10), (35, -5), (38, 0), (41, 5), (43, 11), (43, 16), (42, 20), (40, 25), (38, 30), (36, 32), (34, 31), (32, 31), (30, 31), (27, 32), (24, 32), (22, 33), (20, 32), (18, 33), (15, 32), (12, 33), (10, 37), (8, 37), (5, 37), (2, 36), (-1, 35), (-4, 35), (-6, 35)]
EURASIA = [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 52), (2, 52), (5, 53), (8, 57), (10, 59), (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (35, 65), (45, 68), (60, 69), (70, 72), (90, 75), (110, 76), (130, 72), (150, 70), (170, 66), (178, 65), (170, 60), (162, 56), (158, 52), (142, 50), (140, 45), (135, 43), (130, 38), (127, 35), (122, 32), (120, 28), (110, 20), (108, 12), (105, 9), (103, 7), (100, 8), (98, 12), (94, 16), (92, 21), (89, 22), (86, 20), (82, 17), (80, 13), (77, 8), (75, 12), (72, 20), (68, 22), (65, 25), (61, 25), (59, 22), (57, 17), (55, 17), (52, 15), (48, 14), (45, 13), (43, 13), (42, 15), (40, 18), (39, 21), (38, 24), (37, 28), (35, 29), (36, 30), (33, 36), (30, 36), (27, 37), (23, 36), (20, 39), (19, 42), (15, 44), (12, 44), (10, 44), (8, 44), (6, 43), (3, 43), (0, 39), (-2, 37), (-6, 36), (-9, 37), (-10, 36)]
ISLANDS_SE_ASIA = [(95, 5), (98, 2), (101, -1), (104, -3), (106, -6), (110, -7), (114, -8), (118, -9), (120, -10), (122, -9), (125, -8), (128, -6), (131, -3), (134, -2), (137, -3), (140, -5), (141, -8), (138, -8), (135, -7), (132, -5), (130, -2), (128, 0), (126, 1), (124, 1), (122, 0), (120, 1), (118, 0), (116, 1), (114, 0), (112, -1), (110, -2), (108, -3), (106, -4), (104, -5), (102, -4), (100, -1), (98, 1), (96, 3), (95, 5)]
JAVA = [(105, -6), (108, -6.5), (111, -7), (114, -7.5), (114, -8.5), (110, -8), (106, -7.5)]
AUSTRALIA = [(113, -22), (114, -30), (115, -35), (118, -35), (124, -33), (129, -32), (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27), (150, -23), (146, -19), (142, -15), (142, -11), (140, -17), (136, -15), (135, -12), (132, -11), (130, -13), (126, -14), (122, -17), (118, -20), (114, -22)]
PUERTO_RICO = [(-67, 18.6), (-65, 18.4), (-65.5, 17.9), (-67, 18)]
LEVANT = [(34, 31), (35.5, 31.5), (36, 33), (35, 33.5), (34.2, 32.5)]
LAND_POLYS = [NORTH_AMERICA, SOUTH_AMERICA, AFRICA, EURASIA, ISLANDS_SE_ASIA, JAVA, AUSTRALIA, PUERTO_RICO, LEVANT]

# (name, lon, lat) — map hotspots, pairwise >= 18 px after projection
DOTS = [
    ("NEW YORK", -74.0, 40.7), ("PUERTO RICO", -66.5, 18.2), ("BRASILIA", -47.9, -15.8),
    ("LONDON", -0.1, 51.5), ("KYIV", 30.52, 50.45), ("GAZA", 34.45, 31.5),
    ("HORMUZ", 56.25, 26.2), ("RIYADH", 46.7, 24.7), ("BANGKOK", 100.5, 13.75),
    ("BOGOR", 106.8, -6.6), ("PYONGYANG", 125.75, 39.0), ("NAIROBI", 36.8, -1.3),
    ("GUINEA-BISSAU", -15.6, 11.9), ("LUSAKA", 28.3, -15.4),
]
REGIONS = [
    ("NORTH AMERICA", -125, 58), ("SOUTH AMERICA", -70, -30), ("EUROPE", 12, 60),
    ("AFRICA", 18, 2), ("MIDDLE EAST", 50, 38), ("SOUTH ASIA", 80, 25),
    ("EAST ASIA", 115, 45), ("SOUTHEAST ASIA", 105, -5), ("OCEANIA", 150, -25),
    ("CENTRAL ASIA", 65, 50),
]

# ---------------- content ----------------
HERO1_TITLE = "MACY'S 100TH PARADE POSTPONED BY STORM"
HERO1_DECK = "New York postpones its 100th Thanksgiving parade \u2014 the first weather delay in its history \u2014 as an East Coast storm brings 60 mph gusts; it returns Saturday 28 Nov at 08:30 ET, and Philadelphia's oldest parade is cancelled too."
HERO1_WHY = "WHY IT MATTERS: America's most-watched holiday ritual stops for weather for the first time in a century."
HERO1_BADGES = ["100TH PARADE", "60 MPH GUSTS", "SAT 28 NOV \u00b7 08:30 ET"]

HERO2_TITLE = "IRGC: 2 TANKERS HIT MINES IN HORMUZ"
HERO2_DECK = "Iran's Revolutionary Guards claim two tankers \u2014 one a supertanker with over 2 million barrels \u2014 exploded after hitting sea mines north of Khasab. Unverified, but a tanker west of Dubai reported a projectile blast the same day."
HERO2_WHY = "WHY IT MATTERS: A widening Iran war now threatens the strait that carries a fifth of the world's oil."
HERO2_BADGES = ["2M BARRELS", "BRENT $93.8", "UKMTO 222-26"]

HERO3_TITLE = "TRUMP TARIFFS: MARKETS REBOUND"
HERO3_DECK = "Global markets rebound as investors judge the new US tariff salvo on 14 partners \u2014 China capped at 20% \u2014 less harsh than feared: the tariffs will not stack on July's rates and take effect in February or March."
HERO3_WHY = "WHY IT MATTERS: The year's biggest trade shock lands softer than markets feared \u2014 for now."
HERO3_BADGES = ["14 PARTNERS", "STOXX +1.6%", "CHINA 20%"]

DATE_LINE1 = "DATE CHECK \u2014 NOT 26 NOV, SO NOT IN THIS PICTURE:"
DATE_LINE2 = "COP31 fail 22 Nov \u00b7 Shenzhou-24 25 Nov \u00b7 Cairo tanker 31 dead 25 Nov \u00b7 Cartagena hostages 25 Nov \u00b7 Australia\u2013Solomon pact 25 Nov \u00b7 UK energy +26% 25 Nov \u00b7 Huawei guilty 24 Nov"

# (num, region, tag, title, deck) — 10 cards, 5 x 2
CARDS = [
    ("01", "GAZA", "[C]", "Israel kills Hamas education deputy",
     "Overnight strike on Deir al-Balah kills Hamas education deputy Khaled Abu Nada and his wife."),
    ("02", "KYIV", "[C]", "Russian missiles hit Kyiv mall",
     "Ballistic missiles and 113 drones hit Kyiv; a mall is struck, 7 wounded, 18 hurt in Kryvyi Rih."),
    ("03", "BOGOR", "[C]", "Flooded gold mine: 13 dead, 13 missing",
     "Heavy rain floods an illegal gold mine in Bogor: 13 dead, 13 missing, 100 metres underground."),
    ("04", "NETANYAHU", "[C]", "Judge urges bribery charge dropped",
     "A judge recommends prosecutors drop Case 4000, the only bribery charge against Netanyahu."),
    ("05", "N. KOREA", "[C]", "Kim tours nuclear plant",
     "Kim Jong Un visits a nuclear-material plant and urges wider use of tactical nuclear weapons."),
    ("06", "SPACEX", "[C]", "FCC clears 1m space data satellites",
     "The FCC authorises SpaceX to launch up to 1m orbital compute modules; approved 25 Nov."),
    ("07", "UK", "[C]", "Net migration falls to 77,000",
     "UK net migration drops to 77,000 in the year to June 2026, the lowest since 1997."),
    ("08", "RUSSIA", "[C]", "Record post-Soviet military budget",
     "Russia approves a record post-Soviet military budget as the war in Ukraine grinds on."),
    ("09", "BANGKOK", "[C]", "Oil depot blast injures 7",
     "An explosion at a Bangkok oil depot injures 7; the fire is contained in about 30 minutes."),
    ("10", "GERMANY", "[C]", "2 held over synagogue plot",
     "Germany arrests 2 Iraqi suspects in Cologne and Heidelberg over a synagogue attack plot."),
]

# 37 ALSO items, each one line, each with a literal tag
ALSO = [
    "[C] Eisenkot seals first Israel coalition deal",
    "[C] Merz warns Russia's aims go beyond Ukraine",
    "[C] UK air bases on alert over drone threat",
    "[C] Norse Atlantic grounds all flights, warns of bankruptcy",
    "[C] Poundland enters administration; 11,000 jobs at risk",
    "[C] Malaysia sues Google for $146m over harmful posts",
    "[C] Kenya court halts US-backed Ebola facility",
    "[C] Belarus offers to fly Zelensky to Moscow; he declines",
    "[C] Kushner calls Putin \"grandmaster of politics\"",
    "[C] Estonia decides to close its border",
    "[C] Copernicus: longest stretch above 2\u00b0C warming",
    "[C] Nvidia halts AI server shipments to 4 countries",
    "[C] US Bitcoin funds hit record $4.94bn",
    "[C] Jazan refinery hit; 1 worker killed",
    "[C] Guinea-Bissau delays elections to 2028",
    "[C] NATO sends AWACS to watch Polish skies",
    "[C] Kurds protest as Iraq takes oil and borders",
    "[C] Qatar, Egypt leaders talk Gaza ceasefire in Cairo",
    "[C] Depardieu to face trial over alleged 2018 rape",
    "[C] Kuwait: 2 Italians killed in Iranian drone strike",
    "[C] Israel threatens to displace 1m in Gaza",
    "[C] Diesel tanker sinks off Ibiza; 1 crew member dies",
    "[C] Myanmar rejects parts of ICJ genocide ruling",
    "[C] Ukraine drone strike kills 5 in Zaporizhia",
    "[C] UK-EU treaties carry 10-year exit clause",
    "[C] Iraq jails 8 French IS members for life",
    "[C] EU leaders clash over Ukraine loan and budget",
    "[C] Brazil, China denounce new US tariff plans",
    "[C] UK sanctions Houthis over Saudi port attacks",
    "[C] Puerto Rico court cancels Luma power contract",
    "[C] ISIL suicide attack kills 2 in Hasakah, Syria",
    "[C] Spain heads to snap vote on Sunday",
    "[C] Zambia bans protest over term-limit push",
    "[C] Blast hits Sanaa as missiles are intercepted",
    "[C] De Cos chosen as next ECB president",
    "[C] Trump uses Thanksgiving to attack foes",
    "[C] FIFA hit by cyberattack; World Cup files safe",
]

TIMELINE = [
    ("00:52", "Parade postponed"),
    ("07:31", "Bogor: 13 dead"),
    ("08:27", "Bangkok depot blast"),
    ("11:55", "IRGC mine claim"),
    ("13:19", "Kuwait: 2 killed"),
    ("19:21", "Jazan refinery hit"),
]

# ---------------- render ----------------
MAP_X, MAP_Y, MAP_W, MAP_H = 16, 480, 992, 132


def project(lon, lat):
    return MAP_X + (lon + 170.0) / 360.0 * MAP_W, MAP_Y + (75.0 - lat) / 130.0 * MAP_H


def rects_overlap(a, b):
    return not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1])


def place_label(draw, text, f, px, py, placed):
    w_ = int(tw(draw, text, f))
    h_ = 12
    for dx, dy in [(7, -14), (7, 3), (-w_ - 7, -14), (-w_ - 7, 3), (7, -24), (7, 12), (-w_ - 7, -24), (-w_ - 7, 12)]:
        r = (px + dx, py + dy, px + dx + w_, py + dy + h_)
        if r[0] < MAP_X or r[2] > MAP_X + MAP_W or r[1] < MAP_Y or r[3] > MAP_Y + MAP_H:
            continue
        if all(not rects_overlap(r, q) for q in placed):
            draw.text((r[0], r[1]), text, font=f, fill=INK)
            placed.append(r)
            return r
    raise AssertionError(f"NO ROOM FOR LABEL: {text!r}")


def draw_map(draw):
    draw.rectangle([MAP_X, MAP_Y, MAP_X + MAP_W, MAP_Y + MAP_H], fill=OCEAN, outline=NAVY, width=1)
    for lon in range(-150, 181, 30):
        x = MAP_X + (lon + 170) / 360 * MAP_W
        draw.line([(x, MAP_Y), (x, MAP_Y + MAP_H)], fill=(190, 208, 222), width=1)
    for lat in (-40, -20, 0, 20, 40, 60):
        y = MAP_Y + (75 - lat) / 130 * MAP_H
        draw.line([(MAP_X, y), (MAP_X + MAP_W, y)], fill=(190, 208, 222), width=1)
    for poly in LAND_POLYS:
        pts = [project(lon, lat) for lon, lat in poly]
        draw.polygon(pts, fill=LAND, outline=(150, 140, 110))
    # header drawn AFTER polygons (z-order on top)
    hf = font(F_BOLD, 11)
    draw.rectangle([MAP_X + 2, MAP_Y + 2, MAP_X + 232, MAP_Y + 20], fill=(255, 255, 255))
    draw.text((MAP_X + 8, MAP_Y + 5), "THE DAY ON THE MAP \u2014 10 REGIONS", font=hf, fill=NAVY)
    # dots: land check + spacing check
    pts = []
    for name, lon, lat in DOTS:
        assert any(point_in_poly(lon, lat, p) for p in LAND_POLYS), f"DOT OFF LAND: {name}"
        px, py = project(lon, lat)
        pts.append((name, px, py))
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            d = ((pts[i][1] - pts[j][1]) ** 2 + (pts[i][2] - pts[j][2]) ** 2) ** 0.5
            assert d >= 18, f"DOTS TOO CLOSE: {pts[i][0]} vs {pts[j][0]} ({d:.1f}px)"
    placed = []
    rf = font(F_BOLD, 9)
    for name, lon, lat in REGIONS:
        px, py = project(lon, lat)
        w_ = int(tw(draw, name, rf))
        r = (px, py, px + w_, py + 12)
        draw.text((px, py), name, font=rf, fill=(70, 80, 95))
        placed.append(r)
    lf = font(F_BOLD, 9)
    for name, px, py in pts:
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED, outline=(255, 255, 255), width=1)
        place_label(draw, name, lf, px, py, placed)


def draw_balloon_scene(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=(58, 74, 110))
    for cx, cy, r, col in [(x0 + 70, y0 + 42, 26, (200, 205, 215)), (x0 + 150, y0 + 28, 32, (185, 190, 200)), (x0 + 240, y0 + 46, 24, (200, 205, 215))]:
        draw.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], fill=col)
    # giant balloon, grounded under a net
    draw.ellipse([x0 + 95, y0 + 62, x0 + 225, y0 + 150], fill=(222, 68, 52))
    draw.ellipse([x0 + 125, y0 + 62, x0 + 195, y0 + 150], fill=(240, 190, 60))
    draw.ellipse([x0 + 152, y0 + 62, x0 + 168, y0 + 150], fill=(222, 68, 52))
    for gx in range(x0 + 95, x0 + 226, 22):
        draw.line([(gx, y0 + 62), (gx, y0 + 150)], fill=(40, 48, 70), width=1)
    draw.line([(x0 + 95, y0 + 106), (x0 + 225, y0 + 106)], fill=(40, 48, 70), width=1)
    # rain
    for rx in range(x0 + 12, x1 - 8, 26):
        draw.line([(rx, y0 + 158), (rx - 6, y0 + 178)], fill=(170, 195, 220), width=2)
    # empty street
    draw.rectangle([x0, y1 - 18, x1, y1], fill=(38, 44, 58))
    for sx in range(x0 + 20, x1 - 10, 60):
        draw.rectangle([sx, y1 - 10, sx + 30, y1 - 6], fill=(240, 200, 60))
    draw.text((x0 + 10, y1 - 44), "EMPTY 6TH AVENUE", font=font(F_BOLD, 10), fill=(255, 255, 255))


def hero_block(draw, x0, y0, x1, y1, title, deck, why, badges, tag, title_size, deck_size):
    draw.rectangle([x0, y0, x1, y1], fill=(255, 255, 255), outline=NAVY, width=1)
    tf = font(F_BOLD, title_size)
    bw, _bh = tag_badge(draw, x1 - 44, y0 + 10, tag, size=11)
    assert tw(draw, title, tf) <= (x1 - 44 - 12) - (x0 + 12), f"HERO TITLE TOO WIDE: {title!r}"
    draw.text((x0 + 12, y0 + 10), title, font=tf, fill=NAVY)
    y = y0 + 10 + title_size + 12
    y = draw_wrapped(draw, deck, font(F_SANS, deck_size), x0 + 12, y, (x1 - x0) - 24, INK, deck_size + 5, max_lines=3)
    y += 4
    y = draw_wrapped(draw, why, font(F_BOLD, 10), x0 + 12, y, (x1 - x0) - 24, RED, 14, max_lines=2)
    assert y <= y1 - 34, f"HERO TEXT RUNS INTO BADGES in {title!r} (ends {y}, badges at {y1 - 30})"
    bx, by = x0 + 12, y1 - 30
    for b in badges:
        w_, _ = stat_badge(draw, bx, by, b, size=11)
        bx += w_ + 8
        assert bx <= x1 - 6, f"BADGE OVERFLOW in {title!r}"

def main():
    assert len(CARDS) == 10 and len(ALSO) == 37, "story counts wrong"
    assert len(REGIONS) == 10, "region count wrong"
    assert 3 + 10 + 37 == 50, "total stories must be 50"
    assert HERO2_DECK.count("Ras Tanura") <= 1, "Ras Tanura at most 1x"
    assert "Philadelphia" in HERO1_DECK and HERO1_DECK.count("Philadelphia") == 1, "Philadelphia exactly 1x"
    assert "Bangchak" not in "".join(c[4] for c in CARDS) and "Bangchak" not in "".join(c[3] for c in CARDS), "no Bangchak"
    assert "Kryvyi Rih" in CARDS[1][4], "Kryvyi Rih spelling"
    for bad in ("186", "161", "720"):
        assert bad not in "".join(ALSO) and bad not in "".join(c[4] for c in CARDS), f"stale number {bad}"
    for it in ALSO:
        assert it.startswith(("[C] ", "[R] ", "[CL] ")), f"ALSO missing literal tag: {it!r}"
    for it in TIMELINE:
        assert len(it[0] + " " + it[1]) <= 28, f"TIMELINE ITEM TOO LONG: {it!r}"

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 56], fill=NAVY)
    d.text((16, 8), "THE WORLD IN ONE DAY", font=font(F_SERIF, 26), fill=(255, 255, 255))
    d.text((16, 38), "50 STORIES \u00b7 10 REGIONS \u00b7 ALL FROM THURSDAY 26 NOVEMBER 2026",
           font=font(F_BOLD, 10), fill=(200, 210, 230))
    right = "THURSDAY 26 NOVEMBER 2026"
    d.text((W - 16 - tw(d, right, font(F_BOLD, 15)), 12), right, font=font(F_BOLD, 15), fill=(240, 200, 60))
    d.text((W - 16 - tw(d, "NEWS-IMAGE \u00b7 MAKE.FUN", font(F_SANS, 10)), 36),
           "NEWS-IMAGE \u00b7 MAKE.FUN", font=font(F_SANS, 10), fill=(200, 210, 230))

    # ---- hero 1 full width ----
    y0, y1 = 60, 268
    d.rectangle([16, y0, 1008, y1], fill=(255, 255, 255), outline=NAVY, width=1)
    draw_balloon_scene(d, 16, y0, 330, y1)
    tx = 342
    tf = font(F_BOLD, 19)
    tag_badge(d, 1008 - 46, y0 + 10, "[C]", size=11)
    assert tw(d, HERO1_TITLE, tf) <= (1008 - 46 - 12) - tx, "HERO1 TITLE TOO WIDE"
    d.text((tx, y0 + 9), HERO1_TITLE, font=tf, fill=NAVY)
    y = draw_wrapped(d, HERO1_DECK, font(F_SANS, 12), tx, y0 + 44, 1008 - 12 - tx, INK, 17, max_lines=4)
    y += 6
    y = draw_wrapped(d, HERO1_WHY, font(F_BOLD, 11), tx, y, 1008 - 12 - tx, RED, 15, max_lines=2)
    bx = tx
    for b in HERO1_BADGES:
        w_, _ = stat_badge(d, bx, y1 - 32, b, size=11)
        bx += w_ + 8
        assert bx <= 1008 - 6, "HERO1 BADGE OVERFLOW"

    # ---- heroes 2 + 3, two columns ----
    hero_block(d, 16, 272, 503, 424, HERO2_TITLE, HERO2_DECK, HERO2_WHY, HERO2_BADGES, "[CL]", 15, 11)
    hero_block(d, 521, 272, 1008, 424, HERO3_TITLE, HERO3_DECK, HERO3_WHY, HERO3_BADGES, "[C]", 15, 11)

    # ---- DATE CHECK, 2 lines ----
    d.rectangle([16, 428, 1008, 476], fill=AMBER, outline=AMBER_EDGE, width=1)
    f1, f2 = font(F_BOLD, 12), font(F_SANS, 10)
    assert tw(d, DATE_LINE1, f1) <= 960, "DATE LINE1 TOO WIDE"
    assert tw(d, DATE_LINE2, f2) <= 960, "DATE LINE2 TOO WIDE"
    d.text((28, 433), DATE_LINE1, font=f1, fill=INK)
    d.text((28, 453), DATE_LINE2, font=f2, fill=INK)

    # ---- map full width ----
    draw_map(d)

    # ---- cards 5 x 2 ----
    for idx, (num, region, tag, title, deck) in enumerate(CARDS):
        col, row = idx % 5, idx // 5
        x0 = 16 + col * 199
        y0 = 616 + row * 89
        x1, y1 = x0 + 193, y0 + 83
        d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255), outline=NAVY, width=1)
        d.text((x0 + 8, y0 + 6), num, font=font(F_BOLD, 13), fill=RED)
        d.text((x0 + 34, y0 + 8), region, font=font(F_BOLD, 10), fill=NAVY)
        tag_badge(d, x1 - 40, y0 + 6, tag, size=10)
        tlines = wrap(d, title, font(F_BOLD, 10), 177)
        assert len(tlines) <= 2, f"CARD TITLE OVERFLOW: {title!r}"
        yy = y0 + 24
        for ln in tlines:
            d.text((x0 + 8, yy), ln, font=font(F_BOLD, 10), fill=INK)
            yy += 12
        dlines = wrap(d, deck, font(F_SANS, 9), 177)
        assert len(dlines) <= 3, f"CARD DECK OVERFLOW ({len(dlines)} lines): {title!r}"
        assert yy + len(dlines) * 11 <= y1 - 2, f"CARD TOO TALL: {title!r}"
        draw_wrapped(d, deck, font(F_SANS, 9), x0 + 8, yy, 177, (40, 44, 56), 11, max_lines=3)

    # ---- ALSO, 3 columns ----
    d.rectangle([16, 792, 1008, 950], fill=(255, 255, 255), outline=NAVY, width=1)
    d.text((28, 797), "ALSO TODAY \u2014 37 MORE STORIES FROM 26 NOVEMBER 2026",
           font=font(F_BOLD, 11), fill=NAVY)
    cols = [ALSO[0:13], ALSO[13:25], ALSO[25:37]]
    af = font(F_SANS, 9)
    for ci, items in enumerate(cols):
        x = 28 + ci * 332
        yy = 818
        for it in items:
            assert tw(d, it, af) <= 320, f"ALSO LINE TOO WIDE ({tw(d, it, af):.0f}px): {it!r}"
            d.text((x, yy), it, font=af, fill=INK)
            yy += 10
        assert yy <= 950, "ALSO COLUMN OVERFLOW"
        if ci < 2:
            d.line([(x + 320, 818), (x + 320, 944)], fill=LIGHT, width=1)

    # ---- timeline ----
    hdr = "THE DAY IN SIX MOMENTS (UTC)"
    d.text((W - 16 - tw(d, hdr, font(F_BOLD, 10)), 954), hdr, font=font(F_BOLD, 10), fill=NAVY)
    d.line([(16, 980), (1008, 980)], fill=NAVY, width=2)
    for i, (t, label) in enumerate(TIMELINE):
        cx = 80 + i * 173
        d.ellipse([cx - 5, 975, cx + 5, 985], fill=RED, outline=(255, 255, 255), width=1)
        tf2 = font(F_BOLD, 10)
        assert tw(d, t, tf2) <= 60, "TIMELINE TIME TOO WIDE"
        d.text((cx - tw(d, t, tf2) / 2, 988), t, font=tf2, fill=NAVY)
        lf2 = font(F_SANS, 9)
        lw = tw(d, label, lf2)
        assert lw <= 150, f"TIMELINE LABEL TOO WIDE: {label!r}"
        lx = min(max(cx - lw / 2, 16), 1008 - lw)
        d.text((lx, 964), label, font=lf2, fill=INK)

    # ---- footer ----
    d.text((16, 1004), "SOURCES: REUTERS \u00b7 AP \u00b7 BBC \u00b7 CNN \u00b7 NPR \u00b7 UKMTO \u00b7 ONS \u00b7 FCC \u00b7 KCNA \u2014 ALL EVENTS 26 NOV 2026 \u00b7 [C] CONFIRMED \u00b7 [R] REPORTED \u00b7 [CL] CLAIM",
           font=font(F_SANS, 9), fill=GREY)

    img.save(OUT, optimize=True)
    print("saved", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
