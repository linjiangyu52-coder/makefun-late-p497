"""Write the entry text for the late-excuse competition.

The entry is an App Store style listing for a fictional excuse app:
one tap turns a disastrous morning into a calm, specific, boss-ready
message, complete with an ETA and a tone that matches the crime.
"""

import os

TITLE = "Sorry, Traffic!"

ENTRY = (
    "Sorry, Traffic! turns your worst morning into a boss-ready excuse "
    "in one tap. Pick how late you are, choose your villain - gridlock, "
    "a heroic cat, or a train that chose chaos - and get a polished "
    "message that sounds calm, specific, and almost true. Add your ETA, "
    "copy it to Messages, and save your finest alibis for an encore.\n"
    "- 300 excuses, from believable to legendary\n"
    "- Tone slider: sheepish to CEO\n"
    "- Never repeats the same excuse twice\n"
    "Download Sorry, Traffic! Arrive late like you planned it."
)


def validate(text: str) -> None:
    """Keep the entry inside the competition gate."""
    if not 1 <= len(text) <= 500:
        raise ValueError(f"entry must be 1-500 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be blank")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
