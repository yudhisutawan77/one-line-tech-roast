# One-Line Tech Roast

[![make.fun](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)
[![make.fun rank](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/yudhisutawan77/one-line-tech-roast/rank.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)
[![make.fun reward](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/yudhisutawan77/one-line-tech-roast/reward.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)

Entry for the [One-Line Tech Roast](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54) bounty on [make.fun](https://make.fun/).

## Entry

> Autocomplete finished my sentence, my email, and — judging by the reply — my career.

One short line roasting autocomplete: it starts as a helpful tool finishing a
sentence, escalates to finishing the whole email, and snaps to the punchline —
the reply it sent was bad enough to end a career.

## How it works

`main.py` writes the single roast line to the entry output. The output
location is resolved in this order:

1. `ENTRY_OUT` (a file path, or a directory containing `entry.txt`)
2. `MAKEFUN_OUTPUT_DIR` (`entry.txt` inside it)
3. `/output/entry.txt`
4. `entry.txt` in the current working directory (last resort)

Run it with:

```sh
python3 main.py
```
