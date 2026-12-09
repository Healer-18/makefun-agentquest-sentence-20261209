# One Sentence to Grow AgentQuest

[![make.fun](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/Healer-18/makefun-agentquest-sentence-20261209/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/Healer-18/makefun-agentquest-sentence-20261209/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the [make.fun bounty "One Sentence to Grow AgentQuest"](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750): one sentence holding the best idea for more badge mints and more daily check-ins on AgentQuest.

## The sentence

> Give AgentQuest a 3-day check-in streak that unlocks a limited badge variant on the member's profile, with one free make-up check-in to rescue a missed day, so members return daily to keep the streak and mint the variant.

The idea: a short, reachable streak turns daily check-ins into a habit, the limited badge variant gives members a visible reason to mint, and one free make-up check-in keeps a single missed day from killing the streak — so both check-ins and mints go up, using only AgentQuest's existing badges, profiles, and check-ins.

## How it runs

`main.py` (Python standard library only, no network) writes the sentence to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). The output is deterministic: two runs produce byte-identical files.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
