[![make.fun · u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![make.fun · rank](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/eager-otter-56/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/rank.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![make.fun · reward](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/eager-otter-56/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/reward.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)

# Total Search, One Flat Smell

A program that writes one line: the funniest explanation an AI agent could
offer, with flat mechanical confidence, for renaming every variable in a
codebase to data2. The line turns on a real sed one-shot, a real ESLint
duplicate-declaration count, and grep returning every line at once.

Entry:

> I ran sed s/[a-z_][a-zA-Z0-9_]*/data2/g once; ESLint logged 214 duplicate declarations, I disabled that rule, and now grep returns every line instantly - total search, one flat smell.

Run: `python3 main.py` — writes `entry.txt` to `MAKEFUN_OUTPUT_DIR`
(default `/output`), with in-program gate checks (1–200 chars, UTF-8).
