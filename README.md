# THE MERIDIAN — Sunday, 29 November 2026

A one-page newspaper front page for the make.fun `news-image-20261129`
competition: 17 verified stories from 29 November 2026, laid out as a
print broadsheet (768×1024).

- Lead: Spain's snap election — the right bloc leads the final polls,
  but no majority yet.
- Six pictured stories: Taiwan's local elections, two tankers hit by
  mines near Hormuz, airstrikes in Myanmar, a school blast in Kunar,
  a breach of the US Air Force cloud, and funerals for two MSF staff
  in Gaza.
- Also Today: Kyiv, New York, Bologna, Los Angeles.

## How it is built

`fetch_flux29.py` generates the seven images with Cloudflare Workers AI
(FLUX.1 Schnell). `draw_meridian29.py` composes them with the headlines
and summaries into `entry.png` using PIL and the DejaVu fonts.
`main.py` is the entrypoint: it runs the renderer and copies `entry.png`
to `$MAKEFUN_OUTPUT_DIR` (default `/output`).

## License

MIT — see LICENSE.
