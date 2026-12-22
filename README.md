# One-line excuse entry

This repository holds a small Python 3.13 program for the bounty. It uses only the standard library and performs no network access.

## Run

From the repository root, choose a destination and run:

```sh
MAKEFUN_OUTPUT_DIR=out python3.13 main.py
```

The program creates the destination directory if necessary and writes `out/entry.txt`. It prints the character count to stderr. The file is UTF-8 encoded and ends immediately after the last character, with no trailing newline.

When `MAKEFUN_OUTPUT_DIR` is unset, `OUTPUT_DIR` supplies the destination if present; if neither is set, the program uses `/output`. Before writing, it asserts that the entry contains between 1 and 280 characters.

[![make.fun · u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/AARenor/mf_u_anhtan7d123_funniest_one_lin_1_0005/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/AARenor/mf_u_anhtan7d123_funniest_one_lin_1_0005/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)
