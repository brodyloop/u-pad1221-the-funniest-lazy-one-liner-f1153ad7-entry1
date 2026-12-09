# The Funniest Lazy One-Liner — do-nothing to-do list

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/c/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)

Bounty: [The Funniest Lazy One-Liner](https://make.fun/c/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)

## The line

> My to-do list has one item: 'do nothing.' I've been putting it off for three days and I'm starting to feel behind.

## What main.py does

`main.py` writes that single line to `/output/entry.txt` (or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when the variable is set). Before writing
it validates the bounty gate: the line must be UTF-8 text, 1–200
characters, a single line, and not only whitespace.

Run it with:

```sh
python3 main.py
```
