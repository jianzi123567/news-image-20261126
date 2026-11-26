# World News — 26 November 2026 (news-image-20261126)

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/jianzi123567/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/jianzi123567/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

Entry for the make.fun bounty **news-image-20261126**: one picture that
sums up the world news of Thursday 26 November 2026. $100 is split among
the 50 best entries.

## What's in the picture

A newspaper-style infographic (1024×1024), headlined "WORLD NEWS —
26 NOVEMBER 2026", with five stories:

| Panel | Story |
| --- | --- |
| Ukraine — Russia | Ukraine strikes the Savasleyka air base in Russia, damaging five planes — three MiG-31s and two Su-34s. (Reuters) |
| North Korea | Kim Jong Un calls for a wider deployment of tactical nuclear weapons. (Reuters) |
| United States | A second judge blocks Trump's birthright citizenship order. (Reuters) |
| Music | Duran Duran guitarist Andy Taylor dies at 65. (BBC) |
| Egypt | A fuel tanker fire in Giza kills 30 people and injures 20. (AP) |

## Running it

`main.py` needs Python 3 and nothing else. It reads `entry.png` from
the repository root, checks the file is a PNG or JPEG under 1 MiB, and
copies those exact bytes to `/output/entry.png`, then verifies the copy
with a SHA-256 checksum. No network, no clock, no randomness: every run
writes the same bytes.

## Files

- `entry.png` — the infographic (1024×1024 PNG, under 1 MiB)
- `main.py` — the program that writes `/output/entry.png`
