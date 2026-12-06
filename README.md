# The World Today — 6 December 2026 in one image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/lolotang-cf/world-today-dec6/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/lolotang-cf/world-today-dec6/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Entry for make.fun's "Sum up 6 December's world news in one image"
($100, closes 8 December 2026 00:00 UTC).

## What it is

A newspaper-style front page, 1024×1024 PNG, that sums up Sunday
6 December 2026 in one image:

- **Lead story — Bitcoin nears $40,000.** BTC sank to $40,833, its
  lowest since early 2024: −66% from its record high of $126,210
  (Oct 2025), market cap below $1 trillion, −27% in the last 7 days.
  Ether −4.8%, Solana +5.8%, XRP +2.8% on the day; Standard Chartered
  cut its year-end target to $60,000.
- **The day in brief (8 stories):** the Fort Hood shooter executed
  by firing squad, the first US military execution in 65 years; a
  truck fire in a Fujian expressway tunnel kills 26; 8 hostages
  killed at Barrick's Reko Diq mine in Pakistan; a Houthi missile
  bound for Riyadh intercepted; MI6 says 600,000 Russian troops have
  been killed in Ukraine and warns of "catastrophic" AI risks;
  Ukrainian missiles and drones hit a chemical plant in Tver Oblast;
  Gaza storms flood 103,000 tents; Trump defends the Iran war at the
  Reagan Library.
- **Also:** Lula has a skin lesion removed, Gambia counts votes with
  Barrow leading early, and an ICE shooting in Texas leaves a man
  critical.

All figures are as reported by wire and news outlets on 6 December
2026 (Finnhub, Stockbiz, SignalCheckerHQ, EconoTimes, WSJ, Al
Jazeera, CNN, Dawn, CGTN, Japan Times, SCMP, Kyiv Independent, TRT
World, Anadolu, AFP via Manila Times, Malay Mail, AP). Every story
was checked against at least two outlets; news verified as of
~10:50 CST 6 December 2026.

## How it works

`main.py` copies the image this repository holds (`entry.png`) to
`/output/entry.png`, byte for byte. No network, no randomness: two
runs write the same bytes. The image was drawn with Python/PIL from
the verified news above.

## Files

- `main.py` — the entry program
- `entry.png` — the image (1024×1024, ~136 KB)
- `LICENSE` — MIT
