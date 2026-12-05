[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/ansyahh/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/ansyahh/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

# The World Today — Saturday, 5 December 2026

One image summing up the world's news of Saturday 5 December 2026, built for
the [make.fun bounty "Sum up 5 December's world news in one image"](https://make.fun/bounty/news-image-20261205).

## What it shows

A newspaper front page drawn in code (`draw_poster.py`, Python + Pillow — no
photos, so every word stays legible):

- **Markets — crypto** — Bitcoin crashes below $50,000 on mounting
  encryption-security concerns; crypto fear hits a record low.
- **United States — justice** — Former Trump national security adviser John
  Bolton sentenced to six months in prison for mishandling classified
  information.
- **Lebanon — security** — Grenade attack injures Lebanese soldiers amid
  Hezbollah protests.
- **Indonesia — Papua** — Death toll in Papua unrest rises to 62 after the
  independence anniversary.
- **United Kingdom — AI** — King Charles III and tech leaders unveil
  principles on the existential risks of artificial intelligence.
- **India — economy** — India's central bank raises its key rate by 50 basis
  points to 6%.
- **China — technology** — Tesla's FSD officially launches in China as a
  Level 2 driver-assistance system.
- **Middle East — military** — US fighter jet crashes in the Strait of Hormuz;
  the pilot is rescued by a drone boat.
- **Chess — World Championship** — Gukesh draws game nine vs Sindarov in
  Geneva; Sindarov keeps the lead.

Every story was reported on 5 December 2026; sources are listed in
`news-notes.md`.

## How it runs

`main.ts` (Node 22, standard library only) checks `entry.png` against the
gate's limits — PNG, at most 1 MiB, at most 1024×1024 — and copies it to
`/output/entry.png`:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
