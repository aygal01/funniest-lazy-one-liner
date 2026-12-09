#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun bounty entry.

Prints exactly one joke about being lazy: a single line, under 200
characters, deterministically — the same line on every run.
"""

JOKE = (
    "My fitness tracker filed a missing-person report \u2014 "
    "no movement detected since Tuesday, and honestly, it's not wrong."
)


def main() -> None:
    print(JOKE)


if __name__ == "__main__":
    main()
