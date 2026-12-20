"""Funniest one-line alarm clock review.

The review is written exactly as judged: one line, at most 140 characters,
no trailing newline. The joke is specific to this clock — its 6:30 beep,
the 9-minute snooze it rents back, and who ends up apologizing by 6:39.
"""
import os

ENTRY = (
    "★★★★★ It beeps like a smoke alarm with a grudge, snooze is just a "
    "9-minute loan shark, and by 6:39 I'm awake and apologizing to it."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, cap is 140"
    assert "\n" not in ENTRY
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
