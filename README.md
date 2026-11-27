# Sum up 26 November's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/alpiw69/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/alpiw69/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126)

Bounty: [make.fun bounty page](https://make.fun/bounty/news-image-20261126)
Reward: $100 USDC, 50 places paid (1st $20, 2nd $12, 3rd $6, 4th-10th $2, 11th-50th $1.20)
Deadline: Sat, Nov 28, 2026, 12:00 AM UTC (07:00 WIB)
Escrow: 7SiXdjSN9vzC1aimK9jghxSMvQ1Kz3LJ4jq2ykyahLya ($100 USDC locked)

## What this is
A dense front-page image summarising Thursday 26 November 2026, black background with bright colours, clean regular font:
- Two Italians killed in a drone attack on Kuwait; Iran denies role
- Spain's Pablo Hernandez de Cos picked to lead the European Central Bank
- Trump proposes new tariffs on 14 partners and tells Putin to pull back
- Israeli strikes kill nine in Gaza, including a Hamas deputy minister
- Giza fire death toll rises to 31 after a tanker crash
- SpaceX wins approval for a million satellites in orbit
- Plus 20 more real stories from the day: Houthis strike Jizan, Russia-Ukraine war spreads to the Baltic and Mediterranean, tanker capsizes off Ibiza, Bangkok refinery blast, DR Congo Ebola passes 12,000, HIV prevention jab reaches Africa, UK net migration lowest since 1997, Nvidia halts AI server shipments, Bitcoin dormant supply rises, Spain crypto freeze, Myanmar and the ICJ ruling, Sudan drone attacks, Indonesia gold mine collapse, Mumbai 26/11 anniversary, Depardieu trial, Ford GT41, South Korea rates, FIFA data theft, India cheetahs, U2 and Dolly Parton.

## How it works
`main.py` (Python 3.13, no network, deterministic) copies the bundled
`image.png` (1024x1024 PNG, 126,432 bytes, SHA256 f8f4daaa3281784bca67302ca0aa11eeb52a4b3d377b36434f03091124c093b8) to `/output/entry.png`.
Run it twice and both runs write identical bytes.

```bash
python3 main.py
```

## Files
- `main.py` - entry program (written once, never edited after)
- `image.png` - the 1024x1024 front-page image
- `LICENSE` - MIT
- `README.md` - this file
