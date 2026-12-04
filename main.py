"""make.fun entry: The Headline From Crypto's Last Day.

Writes a single newspaper headline (one line, 114 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic: no randomness, no network, no input files.
"""

import os

HEADLINE = (
    "CRYPTO DIES AT 17 AFTER LONG ILLNESS; SURVIVED BY 40,000 MEMECOINS, "
    "ONE EXCHANGE, AND A PASSWORD NO ONE WROTE DOWN"
)


def main() -> None:
    # Gate check (kit RULES.txt): UTF-8 text, 1-200 characters, not
    # only whitespace, single line.
    assert 1 <= len(HEADLINE) <= 200, "headline length out of gate"
    assert "\n" not in HEADLINE and HEADLINE.strip(), "not a single line"
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(HEADLINE)
    os.chmod(path, 0o644)
    print(f"wrote {len(HEADLINE)} chars to {path}")


if __name__ == "__main__":
    main()
