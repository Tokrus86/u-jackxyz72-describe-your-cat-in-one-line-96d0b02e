"""Describe Your Cat in One Line — entry program.

Writes one line (<=200 chars) describing one specific cat: an evening
ritual only this cat has. No network, stdlib only.
"""
import os

ENTRY = ("Every evening at six she parks herself on the remote, stares at me "
         "until I put on the bird channel, then falls asleep five minutes in.")

# Gate bounds for this competition: one line, 1-200 characters.
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 200


def validate_entry(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not MIN_ENTRY_CHARS <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError(f"entry fails gate: {len(text)} chars")
    if "\n" in text or text != text.strip():
        raise ValueError("entry must be a single line with no edge whitespace")


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
