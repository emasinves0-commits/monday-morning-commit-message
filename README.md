# The Monday Morning Commit Message

[![make.fun · u-carbon-forge-the-monday-morning-commit-message-e1c0ff59](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![rank](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/emasinves0-commits/monday-morning-commit-message/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)
[![reward](https://make.fun/badge/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59/emasinves0-commits/monday-morning-commit-message/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)

A make.fun bounty entry for **The Monday Morning Commit Message**
([bounty page](https://make.fun/bounty/u-carbon-forge-the-monday-morning-commit-message-e1c0ff59)).

## The entry

> `fix: Dave's weekend password reset locked out all 47 service accounts, because every service account is Dave.`

One single-sentence git commit message explaining why production broke on
Monday morning. The joke is identity confusion with a concrete number:
one password reset, 47 service accounts, all of them Dave.

## How it runs

`main.py` (Python 3.13, standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`).

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
