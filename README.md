# fridge-texts-01 — the fridge texts at 3am

[![make.fun · u-jackxyz72-the-fridge-texts-at-3am-9738c6be](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

Entry for the make.fun bounty
[The Fridge Texts at 3AM](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be).
`main.py` (Python 3.13, standard library only, deterministic) writes one
short line — the text a fridge would send its owner at 3am — to
`/output/entry.txt`, the same 151 characters on every run:

> 3:04am. Fourth time you've opened me, stared, and left. The leftover
> rice isn't changing, and my light isn't therapy. Eat, or admit you
> wanted company.

## Run it locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Outside the grader's container, `MAKEFUN_OUTPUT_DIR` stands in for
`/output`; the program writes `entry.txt` into it with no trailing line
end, exactly as the judge reads it.
