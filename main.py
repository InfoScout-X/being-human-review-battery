"""Funniest One-Line Review of Being Human Wins.

A product review of the human experience: great graphics,
terrible battery, and a leak the manual calls processing.
One sentence, 21 words including the closing star rating.
Gate: /output/entry.txt, UTF-8, 1-180 characters, not only whitespace.
Revised: leaking at sad songs beats any generic human complaint.
"""

import os

TEXT = "Great graphics, terrible battery: needs eight hours offline daily, leaks from the eyes at sad songs, and calls it 'processing.' ★★★☆☆"


def main() -> None:
    assert 1 <= len(TEXT) <= 180
    assert len(TEXT.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
