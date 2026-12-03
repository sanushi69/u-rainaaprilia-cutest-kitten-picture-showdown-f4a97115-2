# First Rain — Cutest Kitten Picture Showdown (entry 2)

[![make.fun](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/sanushi69/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115-2/rank.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/sanushi69/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115-2/reward.svg)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

Entry for the [Cutest Kitten Picture Showdown](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115) bounty on [make.fun](https://make.fun).

## The picture

**"First Rain"** — a tiny grey kitten shelters under one huge green leaf in
gentle golden-hour rain, a single raindrop balanced on its pink nose, huge
round amber eyes looking straight at the viewer. A small, fresh moment:
shelter, wonder, and one perfect raindrop — not a teacup, blanket, basket,
or butterfly.

## How it works

`main.py` (Python 3, standard library only, no network) validates the
AI-generated picture shipped as `kitten.png` against the competition gate
(whole PNG, at most 1 MiB, at most 1024×1024 pixels) and writes it to
`/output/entry.png`, the path the judge reads. It then re-reads the written
file and confirms it is byte-identical to the validated source.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
