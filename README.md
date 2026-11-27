# The World in One Day — Thursday 26 November 2026

[![News 26 November 2026](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![Rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b120-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![Reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b120-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026** —
50 stories across 10 regions, drawn as a single newspaper front page
(layout V116).

## The three biggest stories

1. **Macy's 100th Thanksgiving Parade postponed by storm [C]** — New York
   postpones its 100th Thanksgiving parade, the first weather delay in its
   history, as an East Coast storm brings 60 mph gusts. It returns Saturday
   28 November at 08:30 ET; Philadelphia's oldest parade is cancelled too.
2. **IRGC: 2 tankers hit mines in Hormuz [CL]** — Iran's Revolutionary
   Guards claim two tankers, one a supertanker with over 2 million barrels,
   exploded after hitting sea mines north of Khasab. The claim is
   unverified, but a tanker west of Dubai reported a projectile blast the
   same day.
3. **Trump tariffs: markets rebound [C]** — Global markets rebound as
   investors judge the new US tariff salvo on 14 partners, China capped at
   20%, less harsh than feared: the tariffs will not stack on July's rates
   and take effect in February or March.

## What is in the picture

- **Masthead** with the date, Thursday 26 November 2026.
- **Hero 1 full-width**: the postponed Macy's parade, with a WHY IT
  MATTERS line and stat badges (100th parade, 60 mph gusts, Sat 28 Nov).
- **Heroes 2 + 3 side by side**: Hormuz and the tariff rebound, each with
  its own WHY IT MATTERS and stat badges.
- **DATE CHECK**: seven events deliberately left out because they are not
  26 November news (COP31 failed 22 Nov, Shenzhou-24 25 Nov, Cairo tanker
  31 dead 25 Nov, Cartagena hostages 25 Nov, Australia–Solomon pact
  25 Nov, UK energy +26% 25 Nov, Huawei guilty 24 Nov).
- **The day on the map**: 10 regions, 14 hotspots plotted on land.
- **10 story cards** (5 x 2): Gaza, Kyiv, Bogor (13 dead, 13 missing),
  Netanyahu, North Korea, SpaceX, UK migration (77,000, lowest since
  1997), Russia's military budget, Bangkok, Germany.
- **ALSO TODAY**: 37 more stories from 26 November, each tagged [C], [R]
  or [CL].
- **Timeline**: the day in six moments, from the parade postponement at
  00:52 UTC to the Jazan refinery strike at 19:21 UTC. Every timeline
  label is short enough to read at a glance.

Tags: **[C] confirmed · [R] reported · [CL] claim**. Every card and every
ALSO item carries one.

## Sources

Reuters, AP, BBC, CNN, NPR, UKMTO, ONS, FCC, KCNA. All events happened
or were first reported on 26 November 2026.

## How to run

```sh
python3 gen.py            # renders entry.png (1024 x 1024, Pillow)
MAKEFUN_OUTPUT_DIR=out python3 main.py   # stdlib-only copy to out/entry.png
```

`main.py` uses only the Python standard library (`os`, `shutil`, `sys`);
the image is rendered at build time by `gen.py`.
