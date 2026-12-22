"""The mosquito's 3 a.m. alibi, in one line.

The joke is a rent collection, not a random bite: the mosquito arrives
through a specific flaw in the room (the cracked screen), takes payment
from a specific spot (the left ankle), and leaves the victim with no
proof it was ever there. Time, room detail, and bite spot are all named
in the mosquito's own deadpan voice.
"""

import os

LINE = (
    "3:07 a.m., rent due. In through the cracked screen, "
    "collected from your left ankle. No receipt."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 100, f"line is {len(LINE)} chars, limit is 100"
    # The brief requires all three: exact time, place in the room, bite spot.
    for required in ("3:07 a.m.", "cracked screen", "left ankle"):
        assert required in LINE, f"line is missing {required!r}"

    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
