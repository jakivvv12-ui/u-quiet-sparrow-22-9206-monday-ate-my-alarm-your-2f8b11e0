import os

TEXT = (
    "My alarm snoozed itself, my keys hid in yesterday's jeans, and my coffee "
    "filed for divorce. Legally, I'm still asleep."
)


def main():
    line = " ".join(TEXT.split())
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1-160 characters")
    out = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
