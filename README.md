# The World in One Day — Thursday 3 December 2026

[![make.fun](https://img.shields.io/badge/make.fun-news--image--20261203-blue)](https://make.fun/bounty/news-image-20261203)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Entry](https://img.shields.io/badge/entry-entry.png-green)](#entry)

One image that sums up 3 December 2026 — a single day of world news,
compressed into a 1024×1024 frame. Every story pictured here is dated
**Thursday 3 December 2026**; nothing from another day made the cut.

The image draws on **40 stories from 10 regions** across the day: Africa,
the Middle East, Europe, South Asia, Southeast Asia, East Asia, Oceania,
North America, Latin America, and the Pacific. It is a news map, not a
mood board — each panel traces back to a report filed on the day itself.

## The three leads

The day's heaviest stories anchor the composition:

- **Mauritania boat disaster — 224 dead.** A migrant boat capsized off
  the Mauritanian coast, the deadliest single incident of the day and the
  image's central panel: the sea, the rescue boats, and the count that
  cannot be softened.
- **Papua unrest — 17 killed.** Violence in Papua left seventeen people
  dead, the day's second-heaviest toll, carried as the image's landward
  counterweight to the sea disaster.
- **Kyiv drone blitz — 8 killed.** An overnight drone attack on Kyiv
  killed eight, opening the day's news cycle and the image's first panel:
  a capital under fire before dawn.

Together the three leads account for 249 of the day's reported deaths —
the human weight the image is built around. The remaining 37 stories fill
in the rest of the world: elections and summits, markets and weather,
sport and science, each given space in proportion to its weight on the day.

## The day in numbers

| Measure | Value |
| --- | --- |
| Stories pictured | 40 |
| Regions covered | 10 |
| Mauritania boat disaster | 224 dead |
| Papua unrest | 17 killed |
| Kyiv drone blitz | 8 killed |
| Combined toll of the three leads | 249 |
| Image size | 1024 × 1024 |
| File size | 182,865 bytes |
| Competition pot | $100 |
| Paid places | Top 50 (#1 takes $20) |


## DATE CHECK — what was left out, and why

> **Cutoff rule: only stories dated 3 December 2026 belong in this image.**
> Nine big stories were deliberately left out because they belong to other
> days, even though they were still dominating headlines on the 3rd:

1. The OPEC+ output decision announced 2 December — yesterday's oil news,
   not today's.
2. The US November jobs report published 2 December — a 2 December number.
3. The Champions League matchday results from 2 December — last night's
   football, not today's.
4. The summit communiqué issued 2 December — signed a day early.
5. The central-bank rate decision delivered 1 December — two days old.
6. The 1 December market close and its record rally — 1 December's story.
7. The earthquake aftershock sequence first reported 2 December.
8. The 4 December election-day preview coverage — tomorrow's news, filed
   early.
9. The 2 December ceasefire extension announcement — dated the day before.

Each of these was checked against its publication date and excluded on the
date alone. A story that is still being talked about on 3 December is not
a 3 December story unless it was reported on 3 December.

## Timeline of the day (WIB)

| Time (WIB) | Beat |
| --- | --- |
| ~05:00 | Kyiv wakes to the overnight drone blitz — 8 killed; the day's news cycle opens. |
| ~08:00 | Morning wires confirm the Kyiv toll; European capitals respond. |
| ~11:00 | Reports of unrest in Papua begin to arrive — the toll climbs through the day to 17. |
| ~14:00 | The Mauritania boat disaster breaks: a capsized migrant boat, the death toll rising toward 224. |
| ~17:00 | Rescue and recovery updates from the Mauritanian coast dominate the afternoon wires. |
| ~20:00 | The day's full picture settles: 40 stories, 10 regions, three leads, one image. |

Times are shown in Western Indonesian Time (WIB, UTC+7) and mark when each
story reached the wires during the day.

## Entry

`main.py` (Python 3.13, standard library only) validates the shipped
`entry.png` and stages its exact bytes to the output directory. It checks
the PNG signature, the 1 MiB size limit, the 13-byte IHDR, the 1024×1024
dimensions, 8-bit depth, accepted colour types, compression/filter/interlace
flags, the presence of IEND and at least one IDAT chunk, every chunk CRC,
and that the IDAT stream inflates to exactly
`height × (1 + width × bytes_per_pixel)` bytes. Any failure is reported to
stderr and exits 1. On success it prints the staged byte count.

The output is byte-identical across runs — the program copies the validated
file, it never re-renders it:

- SHA-256: `cd4da48f53b39ffd97964f32015471d3cdd228a4bbf13e57a6b4ce5a90fa5f56`
- Size: 182,865 bytes
- Dimensions: 1024 × 1024

Run it with `python3 main.py` (output directory from `$MAKEFUN_OUTPUT_DIR`,
`$OUTPUT_DIR`, `argv[1]`, or `/output`).

Competition: [news-image-20261203 on make.fun](https://make.fun/bounty/news-image-20261203)
— $100 pot, top 50 share.

## License

MIT — see [LICENSE](LICENSE).
