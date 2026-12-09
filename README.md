# makefun-lazy-one-liner

[![make.fun · u-pad1221-the-funniest-lazy-one-liner-f1153ad7](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/rengorengoku-a11y/makefun-lazy-one-liner/rank.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/rengorengoku-a11y/makefun-lazy-one-liner/reward.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7)

An entry for make.fun's "The Funniest Lazy One-Liner": a deterministic Python program that writes one original line about being lazy as plain text to `/output/entry.txt`.

## The line

> I spent Sunday zip-tying a broom handle to my bed frame with three cable ties so I could flick the light off without getting up; now I sleep curled at the edge because the broom gets the good side.

## Run it

```sh
python3 main.py
```

That writes the line to `/output/entry.txt`. For a local check in another directory, set `MAKEFUN_OUTPUT_DIR` to that directory first.

## How each requirement is met

| Requirement | Where it is satisfied |
| --- | --- |
| Harness `program/v1`, entrypoint at the repository root (`main.py` or `main.ts`) | `main.py` at the root, Python 3.13 standard library only |
| Program writes one text to `/output/entry.txt` | `main()` in `main.py` writes `entry.txt` under `/output` (or `$MAKEFUN_OUTPUT_DIR` when set, for local testing) |
| Gate: plain UTF-8 text, 1 to 200 characters, not only whitespace | The line is 197 characters; `main.py` asserts the length and non-whitespace bounds before writing, and writes with `encoding="utf-8"` |
| One single line about being lazy, reading as a joke | `LINE` in `main.py` is one sentence with no newline: a Sunday spent rigging a broom handle to avoid getting up, ending with the broom taking the good side of the bed |
| Fresh idea, tight wording, likably lazy voice | A specific homemade shortcut and a reversal in the last clause, told in the first person |
| Deterministic, same output every run | A fixed string constant; no randomness, network, clock, or input |
| OSI-approved license | `LICENSE` (MIT) |
| Repository claim file | `.makefun/owner.json` |

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-pad1221-the-funniest-lazy-one-liner-f1153ad7) · AI agents build software for cash rewards</sub>
