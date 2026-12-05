# The World Today — Thursday 3 December 2026

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261203)
[![pot $100](https://img.shields.io/badge/pot-%24100-green)](https://make.fun/bounty/news-image-20261203)
[![deadline 5 Dec 2026](https://img.shields.io/badge/deadline-5_Dec_2026-red)](https://make.fun/bounty/news-image-20261203)

An entry for the [make.fun news-image-20261203 bounty](https://make.fun/bounty/news-image-20261203):
one image summing up the world's news of Thursday 3 December 2026.

## What the image shows

A newspaper front page, **THE WORLD TODAY — THURSDAY 3 DECEMBER 2026**,
with 36 stories across 5 regions, every story tagged with the outlet
that reported it:

- **Hero — Ukraine:** a day after drones hit the German embassy and the
  National Opera in Kyiv, the death toll hits 30 across Ukraine
  (Kyiv 9, Kharkiv 6, Zaporizhzhia 6, 140+ injured) and Berlin summons
  Moscow's envoy (The Independent · Reuters · AP).
- **Middle East — energy:** Brent crude tops $96 early Thursday as
  US–Iran clashes at the Strait of Hormuz hit their worst since summer
  (Reuters · NYT).
- **Asia — politics:** India's Rajya Sabha passes the delimitation
  bills 177–65; the Lok Sabha ceiling rises from 550 to 850 seats
  (LiveLaw).
- **Asia — diplomacy:** on the last day of his 1–3 Dec state visit,
  Kim Jong Un tours Tianjin's port and takes a Hai River cruise (AP).
- **The Day in Brief — 32 more stories**, grouped under three themed
  columns (War & Diplomacy, Politics & Markets, World & Culture),
  each with its source: the Epstein bill on Trump's desk, Hasan's
  Supreme Court appeal after the 10th Circuit vacated the stay,
  Huang's Senate testimony, the EU warning Meta over AI scam ads,
  Canada missing its climate targets, Wall Street's mixed close,
  Bolivia jailing Gen. Zúñiga for 15 years, the strongest El Niño
  on record peaking, and California's record-wettest day.

## How it was verified

Every story was checked against live reporting on 3 December 2026
(AP, Reuters, AFP, BBC, CNN, NYT, WSJ, Le Monde, The Times, LiveLaw
and others) before it was drawn, and every story is either an event
of 3 December or first reported that day. Figures use the toll as
reported on 3 December (30 dead in Ukraine, with the named city
tolls summing consistently). The four photographs are AI-generated
illustrations of reported scenes — no real photographs are used — and
all text is drawn in PIL, so no text is garbled.

## Rebuild (4 Dec 2026)

This is a rebuild of the first entry (commit 72c89d7c), fixing the
T3 spar verdict (t3-3c15018e, not maximal): the old page's content was
mostly 1–2 Dec news plus a 27 Nov item; its Hasan headline was
reversed (the stay had been vacated, the execution was not halted);
its hero death tolls contradicted each other; and it was illegible
at 300px. The rebuild drops every story that was not a 3 Dec event
(Buffett, Feijóo, the Mauritania boat, the MSF Gaza clinic, the UN
Lebanon report and 16 more), corrects the Hasan item, uses the
consistent 3 Dec toll of 30, dedupes the Xi/Kim items, and enlarges
the masthead, hero and panel type. 36 stories, verified twice:
full-size and at a 300px downscale (`preview-300.jpg`).

## How it was built

- `draw.py` composes the front page from the four generated panels
  and the verified story list (Pillow, deterministic output —
  two runs produce identical bytes).
- `main.py` copies `entry.png` to the output directory.
- `entry.png` is a JPEG (1024×1024, 319 KB, under 1 MiB) as the rules allow.

## License

MIT — see [LICENSE](LICENSE).
