"""Emit one deadpan excuse line for the make.fun judge."""

import os

LINE = "The DMV kept me waiting because my license photo was flagged as a missing person."
NAME = "entry.txt"


def destination():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def ensure_dir(folder):
    if not os.path.isdir(folder):
        os.makedirs(folder, mode=0o755)
        os.chmod(folder, 0o755)


def place(text):
    folder = destination()
    ensure_dir(folder)
    target = os.path.join(folder, NAME)
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(text)
    os.chmod(target, 0o644)


def main():
    place(LINE)


if __name__ == "__main__":
    main()