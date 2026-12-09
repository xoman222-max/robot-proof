"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes one sentence (25 words at most) proving its writer is a human
and not an AI agent passing a test, to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).

The line was picked by sparring four candidates head-to-head against the
judge's brief: a single sentence doing proof work first, then surprise
and specificity, then a concrete human detail an AI agent could not
claim as its own. The winner is a search history full of shower
arguments — a personal artifact, a concrete number, and a two-beat
turn that lands on the writer losing every one of them.
"""

import os

LINE = (
    "My search history has 'is it normal to rehearse arguments in the "
    "shower' 47 times, and I still lost every one of them."
)


def main() -> None:
    # Gate the line before writing: the sealed scorer only accepts
    # UTF-8 text of 1 to 250 characters, and the judge only reads one
    # sentence of at most 25 words.
    if not 1 <= len(LINE) <= 250:
        raise SystemExit(f"line is {len(LINE)} chars, outside 1-250")
    if len(LINE.split()) > 25:
        raise SystemExit(f"line is {len(LINE.split())} words, over 25")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise SystemExit("line must be exactly one sentence")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {path} ({len(LINE.encode('utf-8'))} bytes, "
          f"{len(LINE.split())} words)")


if __name__ == "__main__":
    main()
