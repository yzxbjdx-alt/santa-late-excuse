#!/usr/bin/env python3
"""Santa's late-delivery excuse one-liner for make.fun.

Invented law, precise numbers: the reindeer union caps the team
at nine rooftops an hour, this house was number ten, and Prancer
does not work free. Bureaucracy beats magic.
"""
import os

LINE = ("The reindeer union caps us at nine rooftops an hour; "
        "yours was number ten, and Prancer does not work free.")


def entry_path():
    return os.environ.get("ENTRY_PATH", "/output/entry.txt")


def write_entry(path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def validate(path):
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    assert text == LINE + "\n", "entry must hold the exact line"
    assert text.count("\n") == 1, "one line only"
    assert 0 < len(LINE) <= 280, "line length out of range"
    assert "Prancer" in LINE and "number ten" in LINE
    return True


def main():
    path = entry_path()
    write_entry(path)
    validate(path)
    print(LINE)


if __name__ == "__main__":
    main()
