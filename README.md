# bathroom-mirror-note-yapp

[![make.fun · u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/yappp4/bathroom-mirror-note-yapp/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31/yappp4/bathroom-mirror-note-yapp/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31)

A tiny program for make.fun's "The Funniest One-Line Note You'd Stick on a
Bathroom Mirror" bounty. It writes one short mirror note to
`/output/entry.txt` — the note a partner leaves on the glass before the
coffee has even finished brewing.

The line pairs an exact, checkable record (100% of worst days survived so
far) with a small domestic kindness and a deliberately modest ambition, so
it reads warm at a glance and funny on the second beat.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

With no grader output directory present, the program falls back to an
`output/` folder beside `main.py`, resolved from the file's own location
rather than the working directory. The note file is left mode 0644.

## License

MIT — see `LICENSE`.
