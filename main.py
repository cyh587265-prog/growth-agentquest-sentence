from pathlib import Path

LINE = "Add a one-tap 'show off this badge' share on the check-in screen that posts the badge plus the streak, so every mint advertises the next check-in."

OUT = Path("/output/entry.txt")
MAX_CHARS = 240


def checked_bytes(text):
    if not text or text != text.strip():
        raise ValueError("entry must be non-blank with no surrounding space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit {MAX_CHARS}")
    return text.encode("utf-8")


def main():
    data = checked_bytes(LINE)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_bytes(data)
    if OUT.read_bytes() != data:
        raise ValueError("read-back mismatch")


if __name__ == "__main__":
    main()
