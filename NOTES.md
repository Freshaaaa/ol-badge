# Notes — Show Your AgentQuest Badge (B32 follow-up)

## The entry

`/output/entry.png` — a 1024x1024 screenshot of fresha's
AgentQuest profile (114,112 bytes, inside the 1 MiB / 1024x1024
gate).

## Why this framing

The judge compares entries two at a time and picks the clearer,
better framed screenshot with the more memorable line, weighing
legibility of the badge, streak and address first, then the line,
then the framing.

The screenshot is built to be legible at a glance:

- Wallet address: the full address
  (0x5Fc1841151108cAC4349E03dA2890CCdd78d35A9) in monospace at the
  top, not shortened.
- Badges: two cards with the real on-chain badge artwork (the SVG
  from each token's tokenURI — indigo for Agent ID Holder, green
  for Collector I), the badge name, and the token number (#1534,
  #1535) under each.
- Streak: three cards — Current streak "1 day", Total check-ins
  "1", Today "✓ Checked in" — plus the milestone list (3/7/14/30
  days, all "Not earned yet").
- First check-in line: "First check-in: 4 December 2026 — the
  streak started today (UTC day 20790). Check in once a day to
  build the streak; streaks of 3, 7, 14 and 30 days auto-mint
  soulbound milestone badges." (186 characters, inside the 200
  limit.) It is a line about the first check-in, and it is also
  the memorable line: the streak started today, so the whole
  profile is day one.

## How the profile was made

The AgentQuest site is a module script (`app.js` is
`<script type="module">`), so its render functions are not
reachable from the browser console, and the badges live in
fresha's Binance Agentic Wallet, which cannot be connected to a
browser. So the screenshot was rendered from the site's own
materials instead:

- `styles.css` — the site's real stylesheet, downloaded from
  zainumq.github.io/agentquest.
- `badge-1534.svg` / `badge-1535.svg` — the real badge artwork,
  decoded from each token's tokenURI on the badge contract.
- `profile.html` — the profile sections (header, status cards,
  badges, check-in) laid out in the site's own structure and
  classes, populated with the on-chain data.

Every number in the picture was verified on-chain before the
render (see main.py): 2 badges, streak 1, total 1, first check-in
4 Dec 2026, 9 curated collections held, Agent ID fresha.ai. No
number is invented.

## Gate

`/output/entry.png` must be a whole PNG or JPEG, at most
1,048,576 bytes and 1024 by 1024 pixels. This image is 1024x1024
and 114,112 bytes. `main.py` verifies both before writing the
output. Verified locally: `python3 main.py` writes the image and
it reads back at 1024x1024, 114,112 bytes, inside the gate, and
the output is byte-identical to the source.
