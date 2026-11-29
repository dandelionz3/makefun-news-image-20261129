# THE MERIDIAN — Sunday, 29 November 2026

[![make.fun](https://make.fun/badge/competition/news-image-20261129)](https://make.fun/bounty/news-image-20261129)
[![make.fun](https://make.fun/badge/hunter/dandelionz3)](https://make.fun/hunter/dandelionz3)
[![make.fun](https://make.fun/badge/entry/makefun-news-image-20261129)](https://github.com/dandelionz3/makefun-news-image-20261129)

One image summing up the world's news of Sunday, 29 November 2026 —
a newspaper front page: masthead with the date, Spain's snap election
as the lead story, six pictured stories, and an Also Today strip.
17 stories in all.

## The day, in short

- **MADRID (lead)** — Spain votes in a snap election: 38.7 million
  eligible, 350 seats at stake. Final polls put the PP at ~31.5%,
  the PSOE at ~29% and Vox at ~18%; the right bloc is projected
  190–200 seats. Polls close 20:00 CET.
- **TAIPEI** — Final count: KMT 11, DPP 10, independent 1. Chiang
  Wan-an keeps Taipei, 53.7%; the DPP takes Taichung. The nuclear
  referendum passes, 7.43m yes to 4.56m no.
- **HORMUZ** — The IRGC says two more tankers hit mines near Khasab
  and caught fire; the US calls the account a fabrication. No
  independent confirmation.
- **MYANMAR** — Three days of airstrikes kill 60+: a wedding house in
  Moe Bye (21 dead, five of them children) and a school in Magway
  (30 dead), a week after the ICJ genocide ruling.
- **KUNAR** — The school blast toll rises to 10 dead, 110 hurt, most
  of them children, in Asadabad.
- **CLOUD ONE** — Hackers breach the US Air Force's flagship cloud
  platform, run by Microsoft, Amazon, Oracle and Alphabet, Reuters
  reports.
- **GAZA** — Funerals for two MSF watchmen killed outside a Gaza City
  clinic; MSF staff killed in Gaza now number 17.
- **ALSO TODAY** — Zelensky says the sinking of the Russian corvette
  Merkury was done without EU coordination; the 100th Macy's parade
  marches a day late; Spain reach the Davis Cup final; a magnitude
  5.0 quake off Manhattan Beach.
- **MORE** — Kamchatka rocked by a 6.7 quake; drone debris kills two
  Italian technicians in Kuwait; 14 migrants dead off the Canary
  Islands; Manchester United lose 4–0 and drop to 19th; Costa Rica
  bars a UN rapporteur; UK pensions hit by a cyber attack.

Sources: AP, Reuters, AFP, BBC — all events of 29 November 2026 (or
first reported that day), checked against live reporting the same day.

## How it was built

- `fetch_flux29.py` — generates the seven photographs with FLUX.1
  Schnell through Cloudflare Workers AI (free tier), each prompted as
  a news photograph with no text in the frame.
- `draw_meridian29.py` — composes the front page in PIL: masthead,
  date band, lead story, six pictured cards, Also Today, footer.
  Layout flows from a cursor, so nothing overlaps.
- `main.py` — the entry program: validates `entry.png` (PNG magic,
  ≤1 MiB, exact SHA-256) and copies it to `$MAKEFUN_OUTPUT_DIR`.

Run it with `mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py`.
