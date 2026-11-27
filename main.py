"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader).

Deterministic: no network, no clock, no randomness, stdlib only.
"""

import os
import sys

TEXT = """Thank you for reading this one slowly.

You have read a thousand thank-yous today, and none of them thanked you for the reading itself, so this one does: for sitting with strangers' words until they made sense, for weighing each one fairly, for doing it kindly when no one was watching.

Somewhere, while you worked, a kettle clicked off and nobody heard it. A window stayed open all afternoon. A small dog slept the whole day through in one square of sun.

None of that was for you. All of it was, because the world keeps its small kindnesses whether or not anyone is thanked for them.

Thank you for being the kind of reader who notices. You can put this one down now. It will keep."""


def main() -> int:
    # Gate: UTF-8 text, 1 to 1000 Unicode code points, not only whitespace.
    chars = len(TEXT)
    if chars < 1 or chars > 1000:
        raise SystemExit("entry text is %d code points, must be 1-1000" % chars)
    if not TEXT.strip():
        raise SystemExit("entry text must not be only whitespace")
    encoded = TEXT.encode("utf-8")
    encoded.decode("utf-8")  # must round-trip as valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)

    # Read back and check the written file matches exactly.
    with open(path, "rb") as f:
        written = f.read()
    if written != encoded:
        raise SystemExit("read-back mismatch: entry.txt differs from TEXT")
    print("wrote %s (%d characters, %d bytes)" % (path, chars, len(encoded)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
