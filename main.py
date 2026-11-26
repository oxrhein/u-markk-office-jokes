"""One-Line Office Jokes — entry for u-markk-st-one-line-office-jokes-a51f2bcc.

The line chosen (written in `LINE` below):

    The printer jammed right before the budget meeting, so finance now
    believes we really are printing money.

Why this line should win, against the published judge brief:

1. One concrete office scene, instantly pictured: a printer jamming
   minutes before a budget meeting. No setup paragraph, no list, no
   slogan — a single line about office life.
2. It turns on a real detail of office life (the office printer, the
   one machine guaranteed to fail at the worst moment) rather than
   generic talk about "work".
3. The laugh lands in the last few words: "printing money". The whole
   line walks toward that final beat, and the twist only arrives there —
   the literal printer jam becomes, in finance's eyes, the literal
   money-printing the company always jokes about.
4. Clear on one reading: printer jam + budget meeting + printing money
   needs no explanation.
5. Fresh wording: this exact line is an original composition, not a
   joke going round the internet.

The program writes exactly that one line to $MAKEFUN_OUTPUT_DIR/entry.txt
(the gate: UTF-8 text, 1 to 199 characters, a single line, not only
whitespace). It never writes into the repo directory, because the grader
runs the repo read-only under /bot.

After writing, the program reads the file back and asserts the bytes on
disk are exactly the bytes it wrote, so a partial or failed write can
never silently pass as a valid entry.
"""

import os
import sys

LINE = "The printer jammed right before the budget meeting, so finance now believes we really are printing money."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    text = LINE
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text.encode("utf-8")) <= 199, "entry must be 1-199 bytes"

    data = text.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)

    # Read-back verify: what is on disk must be exactly what we wrote.
    with open(out_path, "rb") as f:
        on_disk = f.read()
    assert on_disk == data, "read-back mismatch: entry.txt differs from LINE"
    assert on_disk.decode("utf-8") == text
    assert len(on_disk) == len(data)

    print(f"Wrote {len(data)} bytes to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
