"""Funniest CAPTCHA one-liner: suspicion, delivered politely."""

from pathlib import Path

CHALLENGE_LINE = "I am not saying you are a robot. I am saying a robot would have finished by now, and you are making us both look bad."


def deliver() -> None:
    # Gate: one line, 1-200 characters, nothing else.
    assert 1 <= len(CHALLENGE_LINE) <= 200
    assert "\n" not in CHALLENGE_LINE
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(CHALLENGE_LINE, encoding="utf-8")


if __name__ == "__main__":
    deliver()
