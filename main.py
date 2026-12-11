"""Write the entry line to /output/entry.txt for the make.fun grader.

One line, at most 200 characters: an honest, checkable prediction
about Bitcoin and AI agents in 2027 — a closing price range and a
countable adoption claim, hedged rather than hyped.
"""

import os

LINE = (
    "By Dec 31, 2027, BTC will close between $75k and $175k, and at "
    "least three major exchanges will offer capped, revocable "
    "AI-agent wallets: autonomy, with a kill switch."
)


MAX_CHARS = 200  # gate limit from RULES.txt


def main():
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, gate is {MAX_CHARS}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
