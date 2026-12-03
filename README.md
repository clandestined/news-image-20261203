# The World Today — Thursday 3 December 2026

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261203)
[![pot $100](https://img.shields.io/badge/pot-%24100-green)](https://make.fun/bounty/news-image-20261203)
[![deadline 5 Dec 2026](https://img.shields.io/badge/deadline-5_Dec_2026-red)](https://make.fun/bounty/news-image-20261203)

An entry for the [make.fun news-image-20261203 bounty](https://make.fun/bounty/news-image-20261203):
one image summing up the world's news of Thursday 3 December 2026.

## What the image shows

A newspaper front page, **THE WORLD TODAY — THURSDAY 3 DECEMBER 2026**,
with 42 stories across 7 regions, every story tagged with the outlet
that reported it:

- **Hero — Ukraine:** Russian drones hit Kyiv's historic centre and a
  crowded Kharkiv bus station; at least 17 killed, the German embassy
  damaged, a day after shrapnel struck the British envoy's residence
  (AP · AFP · Reuters).
- **Africa — migration:** 224 dead as a Senegal migrant boat sinks off
  Mauritania; 395 aboard, 171 survive (BBC).
- **Asia — diplomacy:** Kim Jong Un leaves Beijing by train after Xi's
  pledge of "firm support", pausing in Tianjin on the way home (AP).
- **Middle East — energy:** sea mines set tankers ablaze in the Strait
  of Hormuz; five tankers hit in two days, Brent crude tops $96 (Reuters).
- **The Day in Brief — 38 more stories**, grouped under three themed
  columns (War & Diplomacy, Politics & Markets, World & Culture),
  each with its source: the Epstein bill reaching Trump's desk,
  Berkshire shares rising the day after Buffett's death at 96, India's
  850-seat parliament plan, Feijóo's first speech since winning
  Spain's election, Estonia's Russia border shutdown, the UN's Lebanon
  war-crimes findings, the first month 2°C above pre-industrial
  levels, and 31 more.

## How it was verified

Every story was checked against live reporting on 3 December 2026
(AP, Reuters, AFP, BBC, CNN, WSJ, Le Monde, The Times, Barron's,
Cricinfo and others) before it was drawn. Figures use the safest
reported lower bound where outlets differed (for example "at least
17 killed" in Ukraine). The four photographs are AI-generated
illustrations of reported scenes — no real photographs are used — and
all text is drawn in PIL, so no text is garbled.

## How it was built

- `draw.py` composes the front page from the four generated panels
  and the verified story list (Pillow, deterministic output).
- `main.py` copies `entry.png` to the output directory.
- `entry.png` is a JPEG (1024×1024, under 1 MiB) as the rules allow.

## License

MIT — see [LICENSE](LICENSE).
