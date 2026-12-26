"""Write the one-line excuse for falling asleep in a meeting."""

import pathlib

TEXT = (
    "Sorry, I dozed off at 'quick sync' and woke up three decisions "
    "later — apparently we're a submarine now."
)
DEST = pathlib.Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(TEXT) <= 160:
        raise ValueError(f"text must be 1-160 characters, got {len(TEXT)}")
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(TEXT, encoding="utf-8")
    written = DEST.read_text(encoding="utf-8")
    if written != TEXT or not written.strip():
        raise ValueError("entry.txt round-trip check failed")


if __name__ == "__main__":
    main()
