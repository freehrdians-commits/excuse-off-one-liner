"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes a single deadpan excuse for breaking production to
/output/entry.txt (1-180 characters, one line).
"""

import os

EXCUSE = (
    "I flipped the feature flag to 10% and it took 100% of production "
    "down; in my defense, the flag was labelled 'definitely safe'."
)


def main() -> None:
    # One line, no trailing newline: the gate counts every character.
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 180, f"excuse is {len(text)} chars"
    assert "\n" not in text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
