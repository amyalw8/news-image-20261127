# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/amyalw8/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/amyalw8/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A program that reproduces THE WORLD IN ONE DAY, a broadsheet front page summing up Friday 27 November 2026's world news in a single image: 40 dated stories across 10 regions, with 13 hand-drawn scenes — a drone attack in Kuwait that kills two Italian technicians as Iran denies any role, New Zealand's final election count leaving the ruling coalition one seat short of a majority, an attack in Niger that kills 13 soldiers at a Sanam guard post, an EU summit that ends with no deal on the budget or the €45bn Ukraine loan, Russia firing 155 drones at Ukraine overnight with 110 downed, EU leaders picking Spain's Pablo Hernandez de Cos as the next ECB president, oil tankers hit by mines in the Strait of Hormuz, a Houthi strike on the Saudi Jazan refinery, Argentina banning its central bank from printing money, a building collapse in Karachi, Congo's Ebola outbreak passing 12,000 cases, a Thanksgiving storm cutting power to 900,000 US homes, and Chinese stocks jumping the most in two years — plus a world map marking the 13 headline places, a KPI strip, a UTC timeline, 27 more dated stories, and a DATE CHECK box naming the six items that happened on 26 November and were first reported on 27 November.

## Run it

```sh
python3 main.py
```

## Verified

All 40 stories were checked against real reporting dated 27 November 2026 (Reuters, AP, Al Jazeera, Xinhua, Ukrinform, Anadolu, Moneycontrol, NewsBytes, Straits Times and others). The six 26 November events — the Kuwait attack, the Niger attack, the de Cos decision, the Argentina vote, the Jazan strike and the Gaza strikes — are named in the DATE CHECK box on the page, not passed off as 27 November events. The rendered image was viewed directly and read back with OCR: all 13 headlines, the KPI numbers, the UTC line and all 27 "also on" items are legible, with no overlapping text. Running `main.py` twice produces byte-identical output.

---

Entered on [make.fun](https://make.fun/?ref=p1egp22a&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards
