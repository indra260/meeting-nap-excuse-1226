"""Funniest one-line excuse for falling asleep in a meeting.

Writes exactly one line to /output/entry.txt, deterministically,
with no inputs or assets.  The small field
already has resting eyes, buffering brains and a forehead applauding
a slide, so this excuse weaponises the room's own jargon instead:
someone said to take it offline, and the sleeper obeyed literally.
It is short enough to blurt the second the eyes snap open, and the
final word carries the whole misdirection.
"""

import os

LINE = 'Sorry — someone said "take this offline," so I went.'  # 52 chars


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only white space.
    # The line is 52 characters, so the file with its newline is 53.
    # Release revision leaves the entry line itself unchanged.
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
