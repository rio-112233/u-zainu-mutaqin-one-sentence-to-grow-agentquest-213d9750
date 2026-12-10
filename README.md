[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rio-112233/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rio-112233/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

# One Sentence to Grow AgentQuest

Entry for the make.fun bounty **One Sentence to Grow AgentQuest**
($10 total, 6 paid places). The task: propose, in a single sentence,
one concrete idea that would win AgentQuest more badge mints and more
daily check-ins.

## The entry sentence

> Let users mint a new limited badge each time they complete a 7-day
> check-in streak, so every daily check-in becomes visible progress
> toward a collectible they can only earn by returning.

The idea ties the reward to the loop itself: every check-in becomes
visible progress toward a collectible that only exists for people who
keep coming back, so the badge is the reason to return tomorrow.

## How to run

```sh
python3 main.py
```

This writes the entry sentence to `/output/entry.txt` (UTF-8, 186
characters, within the bounty gate of 1–240 characters).

Verify the output yourself:

```sh
python3 main.py && wc -m /output/entry.txt && cat /output/entry.txt
```

The count should read 186, and the file should contain exactly the
sentence quoted above — one sentence, no trailing newline.
