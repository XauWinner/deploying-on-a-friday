import os

LINE = "Friday 4:58 deploy: all 180 passengers got seat 14A, so one gate agent reissued 179 boarding passes by hand while the plane waited."


def guard(text):
    assert isinstance(text, str) and text.strip(), "entry must be non-empty text"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate cap is 140"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    return text


def main():
    text = guard(LINE)
    out_path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
