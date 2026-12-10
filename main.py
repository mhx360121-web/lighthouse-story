#!/usr/bin/env python3
"""A whole story in one line: the keeper sells the lighthouse to warn the ships herself, then becomes the light she sold.
"""
import os

LINE = "She sold the lighthouse to buy a boat, sailed out to warn the ships herself, and on the first foggy night lit a lamp in her own window — the ships turned, and so did she, home at last."

LIMIT = 240  # the competition caps the entry at 240 characters


def main() -> None:
    line = LINE.strip()
    assert len(line) <= LIMIT, f"entry is {len(line)} characters, over the {LIMIT} cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
