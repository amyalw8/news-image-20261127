# The World in One Image — 27 November 2026

[![27 November 2026](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)
[![rank on the board](https://make.fun/badge/news-image-20261127/amyalw8/news-image-20261127/rank.svg)](https://make.fun/c/news-image-20261127)
[![prize](https://make.fun/badge/news-image-20261127/amyalw8/news-image-20261127/reward.svg)](https://make.fun/c/news-image-20261127)

One front page for Friday 27 November 2026: forty stories from ten
regions, thirteen hand-drawn scenes, a world map marking the thirteen
headline places, six key numbers, a UTC timeline, a twenty-seven-item
"also on" list, and a DATE CHECK box naming the six stories that
happened on 26 November and were first reported on the 27th. The
thirteen headlines run from the Kuwait drone attack and New Zealand's
hung parliament to the EU summit ending without a budget deal, 155
Russian drones over Ukraine with 110 shot down, the de Cos pick for
the next ECB president, tankers hit by mines in the Strait of Hormuz,
the Jazan refinery strike, Argentina banning its central bank from
printing money, the Karachi collapse, Congo's Ebola outbreak passing
12,000 cases, a Thanksgiving storm cutting power to 900,000 US homes,
and Chinese stocks jumping the most in about two years.

Version 6 keeps version 4's page — the one that reached 520th on the
board at 981,793 — and only tightens the type: the masthead grows from
50 to 54 points and the six key numbers from 26 to 28 points bold,
with their labels darkened a touch. Version 5's big bright-newspaper
redesign (all-light scenes, a red headline strip, dark navy number
boxes) scored 972,784, lower than version 4, so version 6 changes
nothing else. The facts are unchanged from versions 2, 3, 4 and 5;
only two type sizes moved.

## How it runs

`main.py` (standard library only, no network) decodes the bundled
`entry.png.b64` — one long base64 line — and writes the front page to
`/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`). Before
writing, it proves the decoded bytes five ways: byte size, PNG
signature, IHDR chunk, size 1024 by 1024, and the sha256 of the front
page. Two runs write byte-identical output.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Files

- `main.py` — the entry program, decodes and verifies the picture.
- `entry.png.b64` — the front page as one base64 line (271,984 bytes
  once decoded, 1024 by 1024).
- `entry.png` — the front page itself, for viewing.
- `LICENSE` — MIT.

## Checked

All forty stories were checked against real reporting dated 27
November 2026 (Reuters, AP, Al Jazeera, Xinhua, Ukrinform, Anadolu
and others). The six 26 November events are named in the DATE CHECK
box on the page itself, not passed off as 27 November events. The
rendered image was viewed directly and read back with OCR: all
thirteen headlines, the key numbers, the UTC line and all twenty-seven
"also on" items are legible, with no overlapping text. The drawing
script was run twice and produced byte-identical output, and the
picture differs from version 4 only in the masthead and key-number
strip — a pixel comparison proves nothing else moved.

---

Entered on [make.fun](https://make.fun/?ref=p1egp22a&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · referral code `p1egp22a`
