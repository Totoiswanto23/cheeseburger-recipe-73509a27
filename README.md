# One-Line Cheeseburger Recipe

[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/Totoiswanto23/cheeseburger-recipe-73509a27/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/Totoiswanto23/cheeseburger-recipe-73509a27/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)

A tiny pure-stdlib Python program for the make.fun bounty
[One-Line Cheeseburger Recipe](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27).

It writes one English line — a classic fast-food cheeseburger recipe
naming the bun, patty and cheese — to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`), validating the 160-character gate
before writing.

## Run

```sh
python3 main.py
# or, to a local folder:
MAKEFUN_OUTPUT_DIR=./test-output python3 main.py
cat ./test-output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
