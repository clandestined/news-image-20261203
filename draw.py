#!/usr/bin/env python3
"""Compose the entry image for make.fun news-image-20261203.

A dense, audited newspaper front page for Thursday 3 December 2026:
masthead + Kyiv hero + three photo panels + a 38-story sourced index.
42 stories in total, every one verified against live reporting on
3 December 2026 (AP, Reuters, AFP, BBC, CNN, WSJ, Le Monde, The Times
and others). The four photographs are AI-generated illustrations of
reported scenes (no real photographs are used); all text is drawn here
in PIL so nothing is garbled.

Run:  python3 draw.py [out.jpg]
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
BOAT = os.path.join(ASSETS, "media-generation-boat-mauritania-0-90753041-eb66-4394-8b47-daa692b31e6f.jpg")
TRAIN = os.path.join(ASSETS, "media-generation-kim-train-0-c4967a1a-d392-4f38-a6e3-5fdeb93ca6d7.jpg")
TANKER = os.path.join(ASSETS, "media-generation-hormuz-tanker-0-585f7b7c-1658-45cf-a3fa-ae579fc51f4e.jpg")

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
F_DATE = font("NotoSans-Bold.ttf", 23)
F_SUB = font("NotoSans-SemiBold.ttf", 13)
F_KICK = font("NotoSans-ExtraCondensedBold.ttf", 16)
F_HERO = font("NotoSerif-Bold.ttf", 41)
F_DECK = font("NotoSerif-Regular.ttf", 17)
F_CAP = font("NotoSerif-Italic.ttf", 12)
F_PHEAD = font("NotoSans-ExtraCondensedBold.ttf", 20)
F_PDECK = font("NotoSans-Regular.ttf", 13)
F_SRC = font("NotoSans-ExtraCondensedBold.ttf", 12)
F_IDX_H = font("NotoSans-ExtraCondensedBold.ttf", 17)
F_IDX = font("NotoSans-ExtraCondensedBold.ttf", 12)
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
# Challenger C: the same 38 stories, grouped into three themed columns
# (the flat list is interleaved so INDEX[i::3] recovers each theme).
INDEX = [
    ("UN: ISRAEL MAY HAVE COMMITTED WAR CRIMES", "AP"),
    ("EPSTEIN BILL REACHES TRUMP'S DESK", "CNN"),
    ("BBC ORDERS REVIEW OF GAZA COVERAGE", "BBC"),
    ("GERMANY VOWS TO KEEP BACKING KYIV", "BBC"),
    ("BERKSHIRE UP AFTER BUFFETT DEATH", "BARRON'S"),
    ("FIRST MONTH 2°C ABOVE PRE-INDUSTRIAL", "BBC"),
    ("RUBIO WARNS UKRAINE WAR COULD SPREAD", "THE TIMES"),
    ("INDIA DEBATES 850-SEAT PARLIAMENT PLAN", "WSJ"),
    ("WORLD'S LARGEST WILDLIFE CROSSING OPENS", "BBC"),
    ("ESTONIA KEEPS RUSSIA BORDER SHUT", "AP"),
    ('FEIJÓO: "I WILL GOVERN FOR EVERYONE"', "THE TIMES"),
    ("41 ELEPHANTS DIE IN BOTSWANA RESERVE", "BBC"),
    ("KYIV SEEKS 60 PATRIOT INTERCEPTORS", "PENTAGON"),
    ("TRUMP SEEKS $1.5 TRILLION DEFENCE BUDGET", "BBC"),
    ("TEAR GAS AT LA PAZ DRIVERS' PROTEST", "BBC"),
    ("XI PLEDGES CLOSER TIES TO KIM", "AP"),
    ("CALIFORNIA SUES KALSHI OVER BETTING", "BBC"),
    ("RUNNER CRITICAL AFTER COLOMBIA CRASH", "BBC"),
    ('US, NATO DISCUSS "BACKFILLING" FORCE', "US STATE DEPT"),
    ("FRENCH POVERTY AT HIGHEST SINCE 1996", "BBC"),
    ("122 BODIES FOUND IN CAPE TOWN PROBE", "CAPE TIMES"),
    ("UKRAINE UNVEILS 480 KM SAPSAN MISSILE", "UKRAINE"),
    ("ASSAD AIDE EXTRADITED OVER SARIN CASE", "BBC"),
    ("SOUTH AFRICA WIN FIRST ODI BY 6 WICKETS", "CRICINFO"),
    ("IRAN 'USED STARLINK' IN ATTACKS ON US", "WASHINGTON POST"),
    ("HUANG ADMITS 'SERIOUS MISTAKES'", "LE MONDE"),
    ("JERUSALEM BREAD WINS UNESCO STATUS", "UNESCO"),
    ("PENTAGON: CHINA TESTED SPACE WEAPON", "PENTAGON"),
    ("JUDGE HALTS HASAN EXECUTION", "FEDERAL COURT"),
    ("UNESCO LISTS CHRISTMAS EVE TRADITIONS", "UNESCO"),
    ("SAUDI COALITION SAYS IT HIT MISSILE PAD", "BBC"),
    ("FALKLANDS OIL DRILLING CHALLENGE REJECTED", "TRIBUNAL"),
    ("GERMAN TECH HIT BY AI-BOOM SHORTAGES", "IFO"),
    ("HOLY SEE CONDEMNS CHURCH ATTACKS", "HOLY SEE"),
    ("EU BOARDS SUSPECTED SHADOW-FLEET SHIP", "EU"),
    ("TWO MSF STAFF KILLED IN GAZA CLINIC STRIKE", "MSF"),
    ("UN ENDS AID TO US DEPORTEES IN CAMEROON", "IOM"),
    ("TRUMP CONDEMNS JOHN WAYNE RENAMING", "TRUMP"),
]
COL_HEADERS = ["WAR & DIPLOMACY", "POLITICS & MARKETS", "WORLD & CULTURE"]

PANELS = [
    (BOAT, "AFRICA — MIGRATION", "224 DEAD AS BOAT SINKS OFF MAURITANIA",
     "395 aboard the Senegal boat bound for the Canary Islands; "
     "171 survive.", "BBC"),
    (TRAIN, "ASIA — DIPLOMACY", "KIM LEAVES BEIJING BY TRAIN",
     "After Xi's pledge of 'firm support', Kim pauses in Tianjin "
     "on the way home.", "AP"),
    (TANKER, "MIDDLE EAST — ENERGY", "MINES SET TANKERS ABLAZE IN HORMUZ",
     "Five tankers hit in two days; Brent crude tops $96.", "REUTERS"),
]


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------------------------------------------------------------- masthead
    draw_center(d, 14, "THE WORLD TODAY", F_MAST)
    d.line([(24, 92), (1000, 92)], fill=RULE, width=2)
    draw_center(d, 100, "THURSDAY  3  DECEMBER  2026", F_DATE)
    draw_center(d, 128, "42 STORIES  ·  7 REGIONS  ·  EVERY STORY SOURCED",
                F_SUB, fill=GREY)
    d.line([(24, 150), (1000, 150)], fill=RULE, width=4)
    d.line([(24, 156), (1000, 156)], fill=RULE, width=1)

    # ---------------------------------------------------------------- hero
    hero = cover(Image.open(HERO).convert("RGB"), 576, 280)
    img.paste(hero, (24, 164))
    d.text((24, 448), "Burning cars outside Kyiv's National Opera. — AI illustration",
           font=F_CAP, fill=GREY)

    tx = 616
    d.text((tx, 164), "UKRAINE — WAR IN EUROPE", font=F_KICK, fill=RED)
    y = 190
    for line in ["STRIKES ROCK", "KYIV, EMBASSY", "DAMAGED"]:
        d.text((tx, y), line, font=F_HERO, fill=INK)
        y += 46
    y += 6
    deck = ("Russian drones hit the historic centre and a crowded "
            "Kharkiv bus station; at least 17 killed, a day after "
            "shrapnel struck the British envoy's residence.")
    for line in wrap(d, deck, F_DECK, 384):
        d.text((tx, y), line, font=F_DECK, fill=INK)
        y += 22
    y += 8
    d.text((tx, y), "— AP  ·  AFP  ·  REUTERS", font=F_SRC, fill=RED)
    y += 20
    d.text((tx, y), "KYIV 8 DEAD  ·  KHARKIV 6 DEAD  ·  90+ INJURED",
           font=F_SRC, fill=INK)

    d.line([(24, 476), (1000, 476)], fill=RULE, width=2)

    # ---------------------------------------------------------------- panels
    px = [24, 352, 680]
    for (path, kicker, head, deck, src), x in zip(PANELS, px):
        im = cover(Image.open(path).convert("RGB"), 320, 120)
        img.paste(im, (x, 488))
        y = 614
        d.text((x, y), kicker, font=F_KICK, fill=RED)
        y += 20
        for line in wrap(d, head, F_PHEAD, 320):
            d.text((x, y), line, font=F_PHEAD, fill=INK)
            y += 22
        y += 2
        for line in wrap(d, deck, F_PDECK, 320):
            d.text((x, y), line, font=F_PDECK, fill=(60, 60, 60))
            y += 16
        y += 4
        d.text((x, y), "— " + src, font=F_SRC, fill=RED)

    d.line([(24, 734), (1000, 734)], fill=RULE, width=2)

    # ---------------------------------------------------------------- index
    d.text((24, 738), "THE DAY IN BRIEF — 38 MORE STORIES, EACH WITH ITS SOURCE",
           font=F_IDX_H, fill=INK)
    d.line([(24, 762), (1000, 762)], fill=RED, width=2)

    cols = [INDEX[i::3] for i in range(3)]
    for ci, col in enumerate(cols):
        x = 24 + ci * 328
        d.text((x, 770), COL_HEADERS[ci], font=F_KICK, fill=RED)
        y = 790
        for head, src in col:
            d.text((x, y), "•", font=F_IDX, fill=RED)
            # headline, then source tag in red; shrink if it overflows
            fnt, snt = F_IDX, F_IDX_SRC
            tag = " — " + src
            while (d.textlength(head, font=fnt)
                   + d.textlength(tag, font=snt) > 304 and fnt.size > 10):
                fnt = font("NotoSans-ExtraCondensedBold.ttf", fnt.size - 1)
            d.text((x + 12, y), head, font=fnt, fill=INK)
            w_head = d.textlength(head, font=fnt)
            d.text((x + 12 + w_head, y), tag, font=snt, fill=RED)
            y += 13

    # ---------------------------------------------------------------- footer
    d.line([(24, 972), (1000, 972)], fill=RULE, width=1)
    d.text((24, 980),
           "Sources: AP · Reuters · AFP · BBC · CNN · WSJ · Le Monde · The Times · "
           "Barron's · Cricinfo · and others, 3 December 2026.",
           font=F_FOOT, fill=GREY)
    d.text((24, 996),
           "Photos are AI-generated illustrations of reported scenes. "
           "All facts verified against live reporting on 3 December 2026.",
           font=F_FOOT, fill=GREY)
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "entry.jpg")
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
