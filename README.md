# The World in One Day — Friday 4 December 2026

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/news-image-20261204)

**Bounty:** [Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204)
**GitHub repo:** https://github.com/moraclem/news-image-20261204-makefun

## What the image shows

A dense broadsheet front page, 1024×1024, summing up the world's news of
**Friday 4 December 2026** — the day named in the masthead, in the date-check
box, and in every story.

- **Masthead** naming the day: Friday 4 December 2026.
- **Three hero stories**, each with a drawn scene:
  1. Blast at Russia's Sarov nuclear arms research centre — 5 killed, no radiation leak.
  2. The AI trade cracks — Nvidia −7.8% to $138.81, Nasdaq −2.37%, Bitcoin down ~15%.
  3. Papua unrest — toll 62, 11,111 displaced.
- **A numbered world map** (1 Sarov, 2 Kyiv, 3 Gaza, 4 Papua, 5 Sydney, 6 Washington, 7 Banjul, 8 Congo).
- **By the Numbers** strip: 62 / 5 / −7.8% / −6,000 / 39°C / $45,200.
- **The day in five moments (UTC)**: 13:30 US jobs shock, 15:00 Sarov blast reported, 18:30 Gaza force, 21:30 Nvidia late filing, 22:00 Bitcoin near $45,200.
- **41 stories in total**, grouped by region: Europe, Middle East, Asia, Africa, the Americas, Climate & Tech.

## Date check

Every story is dated Friday 4 December 2026, or was first reported that day.
One figure is older and is flagged in the image itself: the Congo Ebola toll
(12,550 cases, 6,209 deaths) is the WHO update of 2 December 2026, reported
again in the 4 December briefings.

## How it is built

`draw.py` draws `entry.png` with PIL (no network, no external assets).
`main.py` copies `entry.png` to `$MAKEFUN_OUTPUT_DIR` (default `/output`),
resolving the image path relative to the script file.

## Stories and sources

All stories were verified against reporting dated 4 December 2026.

### Heroes
| Story | Source |
|---|---|
| Blast at Russia's Sarov nuclear arms research centre kills 5; officials say no radiation leaked | AP, 4 Dec 2026 |
| Nvidia −7.8% to $138.81 after late SEC filing and Senate hearing; Nasdaq −2.37%; Bitcoin ~15% to $45,200 | Motley Fool / MarketFlux / Black Coffee Brief, 4 Dec 2026 |
| Papua unrest toll 62 (39 in Wamena), 69 injured, 11,111 displaced | AP, 4 Dec 2026 |

### Europe
| Story | Source |
|---|---|
| Kremlin 'Burnham–Macron call' transcript is fake, say London and Paris | AP / Reuters, 4 Dec 2026 |
| EU releases €1.79bn for Ukraine defence | Open Chronicle, 4 Dec 2026 |
| Rubio: Russia 'isn't serious' about peace talks | Wall Street Journal via Just Security, 4 Dec 2026 |
| Europe vows tougher clampdown on Russia's shadow fleet | AP, 4 Dec 2026 |
| France: 5.6m in poverty, worst in 20 years | AP, 4 Dec 2026 |
| Kyiv hit again as Russian drone raids grow | New York Times, 4 Dec 2026 |
| Italy hit by nationwide strike | Open Chronicle, 4 Dec 2026 |

### Middle East
| Story | Source |
|---|---|
| Houthi strike on Saudi base kills Syria navy chief | AP via Just Security, 4 Dec 2026 |
| Gaza stabilisation force could enter within 30–60 days | AP, 4 Dec 2026 |
| Hezbollah backers block Beirut roads | AP, 4 Dec 2026 |
| Iran hosts neighbours' summit, seeks sanctions relief | Just Security / AP, 4 Dec 2026 |
| Eisenkot still trying to form Israeli government | AP, 4 Dec 2026 |
| US blockade has redirected 163 ships (CENTCOM) | Black Coffee Brief, 4 Dec 2026 |

### Asia
| Story | Source |
|---|---|
| Kim Jong Un returns home from China state visit | reported 4 Dec 2026 |
| Philippine VP testifies at impeachment trial | AP, 4 Dec 2026 |
| Nepal declares August flood missing dead | AP, 4 Dec 2026 |
| Senegal asks TikTok to curb boat-crossing posts | Reuters via Just Security, 4 Dec 2026 |
| Mexico tech exports surge, central bank says | Semafor, 4 Dec 2026 |
| Rayong 5–1 Sukhothai; Joao Felipe treble | Stadiro, 4 Dec 2026 |

### Africa
| Story | Source |
|---|---|
| Gambia votes Sat: 1.15m voters, 1,773 booths | reported 4 Dec 2026 |
| Congo Ebola: 12,550 cases, 6,209 dead (WHO update of 2 Dec) | WHO via 4 Dec briefing |
| Congo rebel violence rages on, a year after Trump claim | AP, 4 Dec 2026 |
| South Sudan, Sudan conclude oil talks | SSBC, 4 Dec 2026 |
| S. Sudan voter sign-up ends 5 Dec; polls 11 Feb 2027 | SSBC, 4 Dec 2026 |
| Gambia's Barrow seeks a third term | reported 4 Dec 2026 |

### The Americas
| Story | Source |
|---|---|
| Bitcoin falls ~15% to about $45,200 | Black Coffee Brief, 4 Dec 2026 |
| US jobs: payrolls −6,000 vs +90,000 expected; jobless rate 4.0% | Bureau of Labor Statistics, 4 Dec 2026 |
| Trump backs Nvidia chief Huang | Motley Fool, 4 Dec 2026 |
| Bolton jailed 6 months in documents case | Black Coffee Brief, 4 Dec 2026 |
| California–Tijuana storm kills at least 3 | AP, 4 Dec 2026 |
| Gonzalez returns to Venezuela from exile | AP, 4 Dec 2026 |
| Canadian pilot drops leaflets over Havana | AP, 4 Dec 2026 |

### Climate & Tech
| Story | Source |
|---|---|
| Sydney bakes at 39°C in first summer heatwave | reported 4 Dec 2026 |
| UN: keep humans in control of nuclear arms | AP, 4 Dec 2026 |
| TSMC lifts Arizona chip bet to $365bn | Black Coffee Brief, 4 Dec 2026 |
| OECD lifts 2026 growth forecast to 3.2% | Black Coffee Brief, 4 Dec 2026 |
| Gold $3,785; Brent crude $90.50 | Black Coffee Brief, 4 Dec 2026 |
| Fed hike on 9 Dec seen ~91% likely | Black Coffee Brief, 4 Dec 2026 |
