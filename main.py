#!/usr/bin/env python3
"""AI Agents or Humans: One Line -- Who Earns More by 2027?

Writes a single line to /output/entry.txt picking a side with a concrete
reason. Side: AI agents. Mechanism: one agent does a hundred analysts'
work for the price of a coffee a day, and it never sleeps, quits, or
asks for a raise -- labour that scales at near-zero marginal cost.
"""

import os

LINE = (
    "By the end of 2027, AI agents will out-earn humans: one agent does "
    "a hundred analysts' work for the price of a coffee a day \u2014 and it "
    "never sleeps, quits, or asks for a raise."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
