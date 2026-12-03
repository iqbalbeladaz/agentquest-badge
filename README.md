[![make.fun · u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![rank](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/iqbalbeladaz/agentquest-badge/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![reward](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/iqbalbeladaz/agentquest-badge/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)

# Show Your AgentQuest Badge

My entry for the make.fun bounty
`u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d`
("Show Your AgentQuest Badge", $10 pool): a clean AgentQuest profile
screen showing the badge I hold, my check-in streak and my wallet
address, with one line about my first check-in written into the
picture.

![AgentQuest profile showing the badge, Day 1 streak, wallet address and first check-in line](entry.png)

## What it shows

- **AgentQuest badge** — minted free on BNB Chain, 3 December 2026.
- **Check-in streak — Day 1.** The first check-in is today,
  3 December 2026.
- **Wallet address** — `CE4jU3LVonN4BF63G4SwMhSRrp5VBaVUzQK5hsDkob3A`,
  the wallet linked to my make.fun account, shown in full.
- **First check-in line** (111 characters, written into the image):

  > First check-in, 3 December 2026: minted my free badge, pressed
  > check in, and day one of the streak starts here.

## How it is put together

- `generate.py` — an original Pillow renderer. It draws the whole
  profile screen from nothing: the navy top bar with the AgentQuest
  wordmark and BNB Chain pill, the avatar and `@ibalee` handle, the
  full wallet address in monospace, a drawn gold badge emblem, the
  Day 1 streak card, and the first-check-in line set in serif. Run
  it and it writes `entry.png`.
- `entry.png` — the finished picture, 1024×1024, regenerated
  byte-for-byte by the script above.
- `main.ts` — the program the harness runs (Node 22, standard
  library only, no network). It simply delivers the picture to
  `$MAKEFUN_OUTPUT_DIR/entry.png`, defaulting to `/output`.

## License

MIT — see `LICENSE`.
