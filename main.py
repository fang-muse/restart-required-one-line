"""Entry for the honest restart-popup one-liner bounty.

Writes the popup line to /output/entry.txt, the path the grader reads.
"""

from pathlib import Path

POPUP = (
    "Restart Required to Install Updates. Your unsaved work will be "
    "discarded, your 47 tabs will not survive, and 'Remind me later' "
    "was never a real option. Restarting in 10\u2026 9\u2026"
)
MIN_CHARS = 1
MAX_CHARS = 199
TARGET = Path("/output/entry.txt")


def check_popup(text):
    """Enforce the gate: one non-blank line of MIN_CHARS..MAX_CHARS chars."""
    if "\n" in text or "\r" in text:
        raise ValueError("popup must be a single line")
    if not text.strip():
        raise ValueError("popup must not be blank")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"popup must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )


def main():
    check_popup(POPUP)
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(POPUP + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
