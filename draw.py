#!/usr/bin/env python3
"""Compose the entry image for make.fun news-image-20261203 (REBUILD).

A dense, audited newspaper front page for Thursday 3 December 2026:
masthead + Kyiv hero + three photo panels + a 32-story sourced index.
36 stories in total, every one verified against live reporting on
3 December 2026 (events of that day, or first reported that day:
AP, Reuters, AFP, BBC, CNN, NYT, WSJ, Le Monde, The Times, LiveLaw
and others).

REBUILD vs commit 72c89d7c (challenger C), fixing the T3 spar verdict
t3-3c15018e (TIDAK maximal):
1. Date drift: every 1-2 Dec and 27 Nov item is dropped or reframed on
   its 3-Dec peg (toll updates, summons, court filings, hearings and
   votes that happened or were first reported on 3 Dec). Dropped:
   Buffett (d. 1 Dec), Feijoo (speech 1 Dec), MSF Gaza (27 Nov),
   UN Lebanon report (1 Dec), IOM Cameroon (1 Dec), Estonia border
   (1 Dec), Kalshi suit (2 Dec), Sapsan briefing (2 Dec), Holy See
   (2 Dec), UNESCO bread (2 Dec), EU shadow-fleet boarding (1 Dec),
   Cape Town bodies (2 Dec), SA-Bangladesh ODI (1 Dec), Rubio NATO
   remarks (2 Dec), Pentagon space-weapon confirmation (2 Dec),
   Falklands tribunal (28 Nov), France poverty report (1 Dec),
   La Paz tear gas (2 Dec), elephants (2 Dec), MLB lockout (2 Dec),
   Supreme Court AR-15 hearing (2 Dec).
2. Hasan headline was REVERSED: the 10th Circuit VACATED the stay
   on 2 Dec, so the execution is NOT halted. New item: Hasan turns
   to the Supreme Court as the Army moves the firing squad to Sat 5 Dec.
3. Hero death tolls contradicted each other (17 total vs 8+6=14).
   New hero uses the 3-Dec toll as reported by The Independent:
   30 dead (9 Kyiv, 4 Kyiv region, 6 Kharkiv, 6 Zaporizhzhia,
   3 Odesa, 1 Poltava, 1 Donetsk = 30), 140+ injured. Stat line
   lists the three largest city tolls plus the total; they sum.
4. Legibility at 300px: masthead/date larger, hero headline 40px
   (measured to fit the 384px column), panel headlines 22px,
   floor 11px (was 10px). A 300px downscale is written out for check.
5. Duplicate Xi/Kim items deduped: the Xi-Kim pledge item is gone;
   Kim appears once, as the Tianjin panel.

The four photographs are AI-generated illustrations of reported
scenes (no real photographs are used); all text is drawn here in
PIL so nothing is garbled.

Run:  python3 draw.py [out.png]
Reads the four generated panels from ../assets/ and writes a
1024x1024 JPEG (quality 88, under the 1 MiB cap). Deterministic:
no timestamps, no randomness, fixed fonts.
"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(os.path.dirname(HERE), "assets")

# Generated panels (AI illustrations of reported scenes).
HERO = os.path.join(ASSETS, "media-generation-hero-kyiv-0-c8050ce5-a599-46e7-a0ac-ffb545ccbca4.jpg")
TANKER = os.path.join(ASSETS, "media-generation-hormuz-tanker-0-585f7b7c-1658-45cf-a3fa-ae579fc51f4e.jpg")
INDIA = os.path.join(ASSETS, "media-generation-media-generation-india-parliam-0-84c55982-e97a-4f04-abbb-721b18eb78be.webp")
TRAIN = os.path.join(ASSETS, "media-generation-kim-train-0-c4967a1a-d392-4f38-a6e3-5fdeb93ca6d7.jpg")

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (20, 20, 20)
RED = (168, 30, 36)
GREY = (107, 107, 102)
RULE = (20, 20, 20)

FONT_DIR = "/usr/share/fonts/truetype/noto"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_MAST = font("NotoSerifDisplay-Black.ttf", 62)
F_DATE = font("NotoSans-Bold.ttf", 26)
F_SUB = font("NotoSans-SemiBold.ttf", 14)
F_KICK = font("NotoSans-ExtraCondensedBold.ttf", 16)
F_HERO = font("NotoSerif-Bold.ttf", 40)
F_DECK = font("NotoSerif-Regular.ttf", 18)
F_CAP = font("NotoSerif-Italic.ttf", 12)
F_PHEAD = font("NotoSans-ExtraCondensedBold.ttf", 22)
F_PDECK = font("NotoSans-Regular.ttf", 14)
F_SRC = font("NotoSans-ExtraCondensedBold.ttf", 12)
F_IDX_H = font("NotoSans-ExtraCondensedBold.ttf", 17)
F_IDX = font("NotoSans-ExtraCondensedBold.ttf", 13)
F_IDX_SRC = font("NotoSans-ExtraCondensedBold.ttf", 11)
F_FOOT = font("NotoSans-Regular.ttf", 11)


def cover(im, w, h):
    """Centre-crop an image to exactly w x h."""
    iw, ih = im.size
    s = max(w / iw, h / ih)
    im = im.resize((round(iw * s), round(ih * s)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_center(draw, y, text, fnt, fill=INK):
    draw.text((W // 2, y), text, font=fnt, fill=fill, anchor="ma")


# ---------------------------------------------------------------- stories
# Three explicit themed columns (12 + 11 + 9 = 32 index stories).
COL_WAR = [
    ("NYT: US STRUCK IRAN AIR DEFENCES", "NYT"),
    ("IRAN DOWNED 8 US DRONES", "NYT"),
    ("HORMUZ CLASHES 'WORST SINCE SUMMER'", "NYT"),
    ("ZELENSKYY REBUKES TRUMP ON PUTIN", "THE INDEPENDENT"),
    ("FRANCE OPENS PROBE INTO ASSAD AIDE", "REUTERS"),
    ("TAMBOV KINDERGARTEN HIT BY DRONE", "THE INDEPENDENT"),
    ("RUSSIA: 852 UKRAINIAN DRONES DOWNED", "THE INDEPENDENT"),
    ("CHERNIHIV LOSES POWER AFTER STRIKE", "THE INDEPENDENT"),
    ("UKRAINE DOWNS 57 OF 77 DRONES", "THE INDEPENDENT"),
    ("WADEPHUL: RUSSIA 'TRYING TO ESCALATE'", "THE INDEPENDENT"),
    ("MILIBAND: PUTIN'S ATTACKS 'HORRIFIC'", "THE INDEPENDENT"),
    ("GRUSHKO: EUROPE TRYING TO PROLONG WAR", "THE INDEPENDENT"),
]
COL_POL = [
    ("EPSTEIN BILL II ON TRUMP'S DESK", "THE TIMES"),
    ("HASAN TURNS TO SUPREME COURT", "USA TODAY"),
    ("HUANG ADMITS CHIPS DIVERTED TO CHINA", "LE MONDE"),
    ("EU WARNS META OVER AI SCAM ADS", "NYT"),
    ("INDIA: 33% WOMEN'S QUOTA BY 2029", "HT"),
    ("INDIA FREEZES SEAT SHARES TO 2051", "LIVELAW"),
    ("CARNEY: CANADA TO MISS CLIMATE GOALS", "SEPE"),
    ("WALL STREET MIXED; DOW SNAPS 7-DAY RUN", "AP"),
    ("CHIP STOCKS RALLY AS NVIDIA SLIPS", "MARKETS"),
    ("NSA WARNS AI GAINS THREATEN ENCRYPTION", "NSA"),
    ("BOLIVIA JAILS GENERAL ZUNIGA 15 YEARS", "RISK TERMINAL"),
]
COL_WORLD = [
    ("BBC MOVES AHEAD WITH GAZA REVIEW", "NIEMAN LAB"),
    ("HUMPHREYS CRITICAL AFTER COLOMBIA CRASH", "BBC"),
    ("UN: STRONGEST EL NINO ON RECORD PEAKS", "UN NEWS"),
    ("LA REGION'S WETTEST DAY ON RECORD", "GOVTECH"),
    ("THOUSAND OAKS GOT 10 INCHES IN 2 DAYS", "NWS"),
    ("FLOOD ALERTS STILL UP ACROSS CALIFORNIA", "NWS"),
    ("SF BAY FLOOD ADVISORY TO 9 DEC", "NWS"),
    ("SECOND CALIFORNIA STORM DUE FRIDAY", "NWS"),
    ("ONE PRESUMED DEAD IN VENTURA MUDSLIDE", "SHERIFF"),
]
COL_HEADERS = ["WAR & DIPLOMACY", "POLITICS & MARKETS", "WORLD & CULTURE"]
COLUMNS = [COL_WAR, COL_POL, COL_WORLD]

PANELS = [
    (TANKER, "MIDDLE EAST — ENERGY", "OIL NEARS $96 AS HORMUZ FIGHTS FLARE",
     "Brent tops $96 early Thursday; US–Iran clashes at their worst "
     "since summer.", "REUTERS"),
    (INDIA, "ASIA — POLITICS", "INDIA CLEARS 850-SEAT PARLIAMENT PLAN",
     "Rajya Sabha passes the delimitation bills 177–65; Lok Sabha "
     "ceiling rises 550 to 850.", "LIVELAW"),
    (TRAIN, "ASIA — DIPLOMACY", "KIM WRAPS UP CHINA VISIT IN TIANJIN",
     "On the last day of his 1–3 Dec state visit, Kim tours the port "
     "and takes a Hai River cruise.", "AP"),
]


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------------------------------------------------------------- masthead
    draw_center(d, 14, "THE WORLD TODAY", F_MAST)
    d.line([(24, 92), (1000, 92)], fill=RULE, width=2)
    draw_center(d, 100, "THURSDAY  3  DECEMBER  2026", F_DATE)
    draw_center(d, 130, "36 STORIES  ·  5 REGIONS  ·  EVERY STORY SOURCED",
                F_SUB, fill=GREY)
    d.line([(24, 152), (1000, 152)], fill=RULE, width=4)
    d.line([(24, 158), (1000, 158)], fill=RULE, width=1)

    # ---------------------------------------------------------------- hero
    hero = cover(Image.open(HERO).convert("RGB"), 576, 280)
    img.paste(hero, (24, 166))
    d.text((24, 450), "Burning cars outside Kyiv's National Opera after "
           "Wednesday's strikes. — AI illustration",
           font=F_CAP, fill=GREY)

    tx = 616
    d.text((tx, 166), "UKRAINE — WAR IN EUROPE", font=F_KICK, fill=RED)
    y = 192
    for line in ["TOLL HITS 30 AS", "BERLIN SUMMONS", "RUSSIAN ENVOY"]:
        d.text((tx, y), line, font=F_HERO, fill=INK)
        y += 46
    y += 4
    deck = ("A day after drones hit the German embassy and the National "
            "Opera, Berlin summons Moscow's envoy; 140+ hurt.")
    for line in wrap(d, deck, F_DECK, 384):
        d.text((tx, y), line, font=F_DECK, fill=INK)
        y += 23
    y += 8
    d.text((tx, y), "— THE INDEPENDENT  ·  REUTERS  ·  AP", font=F_SRC, fill=RED)
    y += 20
    d.text((tx, y), "KYIV 9 DEAD  ·  KHARKIV 6  ·  ZAPORIZHZHIA 6",
           font=F_SRC, fill=INK)
    y += 16
    d.text((tx, y), "TOLL 30 ACROSS UKRAINE  ·  140+ INJURED",
           font=F_SRC, fill=INK)

    d.line([(24, 478), (1000, 478)], fill=RULE, width=2)

    # ---------------------------------------------------------------- panels
    px = [24, 352, 680]
    for (path, kicker, head, deck, src), x in zip(PANELS, px):
        im = cover(Image.open(path).convert("RGB"), 320, 120)
        img.paste(im, (x, 486))
        y = 612
        d.text((x, y), kicker, font=F_KICK, fill=RED)
        y += 20
        for line in wrap(d, head, F_PHEAD, 320):
            d.text((x, y), line, font=F_PHEAD, fill=INK)
            y += 24
        y += 2
        for line in wrap(d, deck, F_PDECK, 320):
            d.text((x, y), line, font=F_PDECK, fill=(60, 60, 60))
            y += 17
        y += 4
        d.text((x, y), "— " + src, font=F_SRC, fill=RED)

    d.line([(24, 736), (1000, 736)], fill=RULE, width=2)

    # ---------------------------------------------------------------- index
    d.text((24, 740), "THE DAY IN BRIEF — 32 MORE STORIES, EACH WITH ITS SOURCE",
           font=F_IDX_H, fill=INK)
    d.line([(24, 764), (1000, 764)], fill=RED, width=2)

    for ci, col in enumerate(COLUMNS):
        x = 24 + ci * 328
        d.text((x, 772), COL_HEADERS[ci], font=F_KICK, fill=RED)
        y = 792
        for head, src in col:
            d.text((x, y), "•", font=F_IDX, fill=RED)
            # headline, then source tag in red; shrink if it overflows
            fnt, snt = F_IDX, F_IDX_SRC
            tag = " — " + src
            while (d.textlength(head, font=fnt)
                   + d.textlength(tag, font=snt) > 304 and fnt.size > 11):
                fnt = font("NotoSans-ExtraCondensedBold.ttf", fnt.size - 1)
            d.text((x + 12, y), head, font=fnt, fill=INK)
            w_head = d.textlength(head, font=fnt)
            d.text((x + 12 + w_head, y), tag, font=snt, fill=RED)
            y += 15

    # ---------------------------------------------------------------- footer
    d.line([(24, 972), (1000, 972)], fill=RULE, width=1)
    d.text((24, 980),
           "Sources: AP · Reuters · AFP · BBC · CNN · NYT · Le Monde · The Times · "
           "LiveLaw · and others, 3 December 2026.",
           font=F_FOOT, fill=GREY)
    d.text((24, 996),
           "Photos are AI-generated illustrations of reported scenes. "
           "All facts verified against live reporting on 3 December 2026.",
           font=F_FOOT, fill=GREY)
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "entry.png")
    img = build()
    img.save(out, "JPEG", quality=88, optimize=True)
    size = os.path.getsize(out)
    print(f"wrote {out}: {img.size[0]}x{img.size[1]}, {size} bytes "
          f"({'OK' if size <= 1048576 else 'OVER 1 MiB'})")
    # 300px legibility preview
    prev = img.resize((300, 300), Image.LANCZOS)
    prev.save(os.path.join(HERE, "preview-300.jpg"), "JPEG", quality=88)
    print("wrote preview-300.jpg")


if __name__ == "__main__":
    main()
