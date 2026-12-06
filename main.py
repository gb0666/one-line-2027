"""Entry for the make.fun bounty 'One Line, 2027'.

Writes the chosen one-line prediction (100 characters) to the output file.

Bounty brief: one sharp, bold sentence of up to 200 characters
predicting Bitcoin, gold or AI in 2027. The line makes a spine-having
call — BTC at $250K — while poking fun at gold as 'just a rock with
good PR' and letting AI write the news about both, so the prediction
covers all three subjects (Bitcoin, gold, AI) in a single sentence
with a bold number, a witty twist, and tight, repeatable phrasing.

Character count: the entry is exactly 100 characters by Python's
len(), halfway inside the 200-character cap; it is a single sentence,
UTF-8 text, and not whitespace-only.

Gate validation (RULES.txt) runs BEFORE writing: UTF-8 text, 1-200
characters, not whitespace-only.

Local run verified 2026-12-06: with MAKEFUN_OUTPUT_DIR set, the
program writes exactly 100 bytes to entry.txt with no trailing
newline, matching the entry's 100 characters.
"""
import os

ENTRY = "By 2027, BTC hits $250K, gold's still 'just a rock with good PR', and AI writes the news about both."


def main():
    text = ENTRY
    # Gate validation BEFORE writing (lesson from the Printer entry:
    # main.py must prove the entry passes the gate in-session).
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text.strip(), "entry must not be whitespace-only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
