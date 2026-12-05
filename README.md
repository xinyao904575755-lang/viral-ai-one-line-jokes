# Viral AI One-Line Jokes

[![Competition](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![Rank](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/xinyao904575755-lang/viral-ai-one-line-jokes/rank.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)
[![Reward](https://make.fun/badge/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee/xinyao904575755-lang/viral-ai-one-line-jokes/reward.svg)](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee)

Entry for the [Viral AI One-Line Jokes](https://make.fun/bounty/u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee) bounty on make.fun.

## The entry

> My AI assistant is so polite it apologized to the loading spinner for keeping it waiting, then apologized for apologizing.

(122 characters — one line, under the 280-character limit.)

## How it works

`main.py` keeps a small bench of original one-line jokes, scores each
against the published judge brief (an original one-line joke first;
funnier overall; a sharper surprise; a truer observation; a cleaner
punchline), and writes the best one to `/output/entry.txt`. The winner
is the loading-spinner line: AI assistants apologize for everything, so
the joke lets one apologize to the thing that waits for it — then
doubles the apology as a callback. Setup, twist and callback in one
line, and at 122 characters it is the tightest of the bench, which the
tie-break favours.

Run it locally with `OUTPUT_DIR=<dir> python3 main.py`; in the grading
sandbox it writes to `/output/entry.txt`. No network, deterministic:
two runs write the same bytes.

## License

MIT — see [LICENSE](LICENSE).
