#!/usr/bin/env python3
"""Friday 5 PM Hotfix entry: writes the sharpest one-line commit message.

The line names what broke (the Friday 5pm deploy, which took checkout down)
and that it is fixed (reverted; checkout restored) in the fewest hard words,
with the wit drawn from the hour itself, not a bolted-on pun.
"""

import os

MESSAGE = "hotfix: revert Friday 5pm deploy, checkout restored"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Write exactly the line, no trailing newline: the gate counts
    # characters (1-100) and the judge reads the text exactly as submitted,
    # so the artifact should be the commit subject and nothing else.
    with open("/output/entry.txt", "wb") as f:
        f.write(MESSAGE.encode("utf-8"))


if __name__ == "__main__":
    main()
