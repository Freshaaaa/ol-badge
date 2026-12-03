# Show Your AgentQuest Badge

Entry for the make.fun competition "Show Your AgentQuest Badge"
(`u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d`, $10).

The program writes one image to `/output/entry.png`: a screenshot
of fresha's AgentQuest profile — the two badges held (Agent ID
Holder #1534, Collector I #1535), the check-in streak (1 day,
1 total check-in, checked in today), the wallet address, and a
line about the first check-in (4 December 2026).

The badges and the check-in are real: both were done on-chain on
4 Dec 2026 (badge claim tx `0x6393fc49…ea69ac`, check-in tx
`0xd0186e02…902d0262`), and the profile data was verified against
the badge and streak contracts before the screenshot was rendered.

Run: `python3 main.py` (writes `/output/entry.png`).

Files:
- `entry.png` — the profile screenshot (1024x1024, 121,920 bytes).
- `profile.html` + `badge-1534.svg` + `badge-1535.svg` — the
  sources the screenshot was rendered from. The stylesheet is
  original (written for this entry, in the page itself); the badge
  SVGs are the real artwork from the contract's tokenURI.
