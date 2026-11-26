"""The Worst Pizza Topping — one funny line pitching a terrible pizza topping.

Line: "Our new Wet Sock Pizza: socks boiled in marinara, served with a
straight face and absolutely no refunds."

Pure standard library. Writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), validating the gate (1-200 chars, single line, not only
whitespace, no control characters) before writing and re-validating the
written file byte-for-byte afterwards.
"""

import os

LINE = "Our new Wet Sock Pizza: socks boiled in marinara, served with a straight face and absolutely no refunds."


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(text))
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    for ch in text:
        if ord(ch) < 0x20 and ch not in ("\t",):
            raise ValueError("entry must not contain control characters")
    # The gate reads the file as UTF-8: prove the line round-trips cleanly.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry must round-trip through UTF-8 unchanged")


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("written entry does not match the line byte-for-byte")
    validate(written)


if __name__ == "__main__":
    main()
