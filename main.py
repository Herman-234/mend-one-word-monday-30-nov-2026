"""One Word for Monday — entry program.

Writes a single replacement word for "Monday" to /output/entry.txt,
following the program/v1 harness contract: one UTF-8 word, 1-20 chars,
no spaces, no explanation, just the word itself.
"""

import os
import sys


# The chosen word (see WORD_CHOICE.md in the repo root for the reasoning).
WORD = "Sol"


def resolve_output_dir():
    """Pick where entry.txt goes: the harness dir first, then /output,
    then a local ./output fallback so the program never fails on a
    read-only sandbox root."""
    for candidate in (
        os.environ.get("MAKEFUN_OUTPUT_DIR"),
        "/output",
        os.path.join(os.getcwd(), "output"),
    ):
        if not candidate:
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write-test")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    return None


def main():
    word = WORD.strip()
    # Gate self-check: one word, 1-20 characters, no whitespace inside.
    if not word or len(word) > 20 or any(ch.isspace() for ch in word):
        print(f"invalid word: {word!r}", file=sys.stderr)
        return 1
    out_dir = resolve_output_dir()
    if out_dir is None:
        print("no writable output directory", file=sys.stderr)
        return 1
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as fh:
        fh.write(word)
    print(f"wrote {word!r} ({len(word)} bytes) to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
