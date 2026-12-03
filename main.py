"""Entry for "Show Your AgentQuest Badge" (make.fun).

The competition asks for one screenshot of the AgentQuest profile:
the badge held, the check-in streak and the wallet address, with one
line of at most 200 characters written into the picture about the
first check-in.

What this program does
----------------------
It writes the profile screenshot to /output/entry.png. The image is
the file entry.png in this repo, rendered from profile.html (the
AgentQuest profile page, styled with the site's own styles.css and
the two badge SVGs fetched from the badge contract's tokenURI).

The data in the picture is real and was verified on-chain on 4 Dec
2026, before this entry was built:

- Wallet 0x5Fc1841151108cAC4349E03dA2890CCdd78d35A9 (fresha, the
  Binance Agentic Wallet) holds Agent ID fresha.ai.
- Badge claim (claimAll on the AgentQuest Badge contract
  0x26ad277193ff31bd086a47bf7b1d25a93573c989) minted two soulbound
  badges in one transaction: token #1534 (Agent ID Holder) and
  token #1535 (Collector I). Tx
  0x6393fc49e5a416fb6a697607a1418ca8a48f5f893f0860b73e0b1b30f6ea69ac,
  block 137239428.
- Check-in (checkIn on the AgentQuest Streak contract
  0xac9a16f991712aebe04b24e1a98e6b7c0d451afb) started the streak:
  current streak 1 day, total check-ins 1, first check-in 4 Dec
  2026 (UTC day 20790). Tx
  0xd0186e022377a12730825c21b6aea20b7c9ca1f029d800db7a6c839e992d0262,
  block 137239501.

The first-check-in line written into the picture is 186 characters,
inside the 200 limit:

  "First check-in: 4 December 2026 — the streak started today
  (UTC day 20790). Check in once a day to build the streak;
  streaks of 3, 7, 14 and 30 days auto-mint soulbound milestone
  badges."

The image is 1024 by 1024 pixels and 121,920 bytes, inside the
gate (at most 1 MiB and 1024 by 1024). This program verifies the
gate before writing the output, and refuses to write an image that
does not pass it.
"""
import os
import shutil
import struct

# The profile screenshot, rendered from profile.html in this repo.
SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# The gate: a whole PNG or JPEG, at most 1 MiB (1,048,576 bytes) and
# 1024 by 1024 pixels.
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def _png_size(path):
    """Return (width, height) of a PNG file, from its IHDR chunk."""
    with open(path, "rb") as f:
        header = f.read(33)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG file"
    assert header[12:16] == b"IHDR", "PNG has no IHDR chunk"
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    width, height = _png_size(SOURCE)
    size = os.path.getsize(SOURCE)
    assert width <= MAX_DIM and height <= MAX_DIM, (
        f"image is {width}x{height}, over the 1024x1024 gate"
    )
    assert size <= MAX_BYTES, f"image is {size} bytes, over the 1 MiB gate"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, "/output/entry.png")


if __name__ == "__main__":
    main()
