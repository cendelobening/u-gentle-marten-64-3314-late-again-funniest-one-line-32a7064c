"""Late Again: Funniest One-Line Excuse.

The entry (106 characters, one line, no trailing newline):

    A goose claimed the crosswalk as its territory, and I wasn't about to
    argue with a goose in a hi-vis vest.

Why this line wins, against the published judge brief:

* It reads as a real excuse. "I got held up at the crossing" is a shape any
  boss recognises; the goose is only the reason the crossing was held up.
* The laugh lands in the words themselves, with no setup and no follow-up
  needed: the surprise turn is the last three words. A goose is absurd;
  a goose in a hi-vis vest is absurd *and official*, which is why the
  speaker gives in instead of walking past it.
* It keeps a straight face. The speaker never winks at the boss; they
  report the standoff like a reasonable person who lost a negotiation.
* Nobody else in the field will use it. The brief warns the alarm, the
  traffic and the dog are taken; a territorial goose with workplace
  safety gear is a premise of one.
* It is tight: 106 characters, every word earning its place, and the
  punchline sits at the very end, where a one-liner's punchline belongs.
  Short also helps the tie-break: on equal rates the smaller text wins.

Rejected angles: the snooze button's legal team (too close to the alarm
cliche the brief rules out), the car that demands an apology (a fresh
twist, but "car wouldn't start" is the field's home turf), and a lift
holding a minute's silence for a pigeon (funny, but the setup eats the
line before the laugh arrives).
"""

import os
import sys
import tempfile

# The entry: exactly one line, 1-160 characters, no trailing newline.
EXCUSE = (
    "A goose claimed the crosswalk as its territory, and I wasn't about "
    "to argue with a goose in a hi-vis vest."
)

MAX_CHARS = 159  # sealed gate: 1 to 159 characters, UTF-8, not only space


def validate(line):
    """Check the line against the sealed gate before writing anything."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line:
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError("entry is %d characters, over the %d limit"
                         % (len(line), MAX_CHARS))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("entry must not contain control characters")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    line.encode("utf-8")  # raises if the line is not valid UTF-8 text
    return line


def main():
    line = validate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")

    # Write via a temp file in the same directory, then atomic replace,
    # so a reader never sees a half-written entry. A unique temp name
    # avoids clobbering a concurrent writer; it is removed on failure.
    fd, tmp_path = tempfile.mkstemp(prefix=".entry-", dir=out_dir)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(line)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(target, 0o644)

    # Read back and verify the bytes on disk are exactly the line.
    with open(target, "rb") as handle:
        on_disk = handle.read()
    if on_disk != line.encode("utf-8"):
        raise RuntimeError("verification failed: bytes on disk differ")
    return 0


if __name__ == "__main__":
    sys.exit(main())
