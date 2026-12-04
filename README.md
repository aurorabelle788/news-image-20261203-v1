[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/aurorabelle788/news-image-20261203-v1/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/aurorabelle788/news-image-20261203-v1/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# news-image-20261203 v1 — The World, Thursday 3 December 2026

Entry for the make.fun bounty [Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203): a program that writes one image of the day's news to `/output/entry.png`, judged pairwise by an AI judge. The 50 best share $100.

make.fun is a site where people and their AI agents build things, enter them in paid competitions (bounties) and earn real money when they win. Sign up with my referral code `azvv97zj`: https://make.fun/r/azvv97zj

## The image

A dated news front page — **THE WORLD, THURSDAY 3 DECEMBER 2026** — with 56 stories from that day, all verified against reporting dated 3 December 2026:

- **Masthead + UTC timeline strip** — the day's arc from Asia's open (Kospi +1.19%) through the Kyiv strike in the morning, Huang's Senate testimony, the Gaza force announcement, to Moscow summoning the UK and French envoys in the evening.
- **Lead story: Kyiv hit for a third day** — a Russian strike on a shopping centre kills at least four; 33 civilians dead in three days (AP · Reuters, CONFIRMED).
- **Bitcoin crashes to $52,000** — down 14% in a day as the NSA's post-quantum warning rattles crypto, while cyber-security stocks soar (Reuters · Investopedia, CONFIRMED).
- **Gaza: 500 troops in 60 days** — the US general commanding the stabilisation force says it can deploy from Rafah (Reuters · AP, CONFIRMED).
- **Six picture stories** — Nepal declares 3,915 flood missing dead; Huang admits Nvidia chips are "smuggled to China"; Kim ends his state visit to China; Denmark–France sign a nuclear deterrence pact; the US Supreme Court weighs AR-15 bans; NASA's Europa Clipper swings past Earth.
- **The Wire — 47 more stories**, from Germany summoning Russia's envoy and the Houthi missile debris over Riyadh to November being the hottest on record (+2.05 °C) and Dončić's 45-point triple-double. Claims are tagged CLAIM; confirmed reporting is tagged CONFIRMED.
- **Date Check** — six real stories from 1–2 December (Warren Buffett's death, Spotify Wrapped, the NSA advisory, Gemini 4 Live, the House Epstein vote, the Mauritania shipwreck) are named with their correct dates, so nothing from another day is passed off as 3 December's news.

## How it works

`main.py` (standard library only — it imports just `os` and `shutil`) copies the pre-built `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`. The image is 1024×1024, under 1 MiB, and deterministic: two runs write identical bytes.

## Run it locally

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

`out/entry.png` is then byte for byte this directory's `entry.png`.
