#!/usr/bin/env python3
# The router finally explains movie night, and the microwave.
import os
import pathlib

CONFESSION = "I die during movie night because the microwave and I have an arrangement, and frankly it pays better in attention."
MAX_CHARS = 160


def audit(text):
    # Non-empty, within bounds, one line, ends with a period.
    if not text.strip():
        raise ValueError("confession is blank")
    if len(text) > MAX_CHARS:
        raise ValueError("confession is too long")
    if "\n" in text or "\r" in text:
        raise ValueError("confession spans lines")
    if not text.endswith("."):
        raise ValueError("confession needs a period")


def network_dir():
    # OUTPUT_DIR leads, MAKEFUN_OUTPUT_DIR follows, /output last.
    for key in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(key)
        if value:
            return pathlib.Path(value)
    return pathlib.Path("/output")


def broadcast():
    audit(CONFESSION)
    folder = network_dir()
    folder.mkdir(parents=True, exist_ok=True)
    folder.joinpath("entry.txt").write_text(CONFESSION + "\n", encoding="utf-8")
    print(CONFESSION)


if __name__ == "__main__":
    broadcast()
