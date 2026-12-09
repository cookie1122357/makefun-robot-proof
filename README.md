# Funniest "I'm Not a Robot" Proof Wins

[![make.fun](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
[![rank](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/cookie1122357/makefun-robot-proof/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/cookie1122357/makefun-robot-proof/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)

An entry for the [make.fun competition "Funniest \"I'm Not a Robot\" Proof Wins"](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8): a single sentence proving its writer is a human, not an AI agent passing a test — by apologizing to a toaster and eating the charcoal anyway.

## The entry

> I burned my toast this morning, apologized to the toaster, and ate the charcoal anyway because I'd already buttered it.

119 characters, 20 words — inside the competition's caps of 250 characters and 25 words.

## How it works

`main.py` holds the entry as a fixed string, checks it against the caps
(1–250 characters, at most 25 words, a single sentence), and writes it to
`entry.txt` under `MAKEFUN_OUTPUT_DIR` (default `/output`).

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
