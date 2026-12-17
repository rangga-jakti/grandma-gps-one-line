#!/usr/bin/env python3
"""Write one text from a grandma who is definitely not lost.

The joke borrows how grandmas actually text: she announces herself
("This is Grandma"), denies the obvious ("I am not lost"), then
reframes the GPS rerouting as a personal disagreement she is winning.
The 9 recalculations make the escalation concrete, and the last word
gives the win to Grandma, not the machine.
"""

import os
from pathlib import Path

LINE = (
    "This is Grandma. I am not lost. The GPS lady and I are having "
    "a disagreement, 9 recalculations in, and she is losing."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 120, "the gate allows 1 to 120 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # Beat one: she announces herself, the way grandmas text.
    assert line.startswith("This is Grandma."), "grandma voice opener"
    # Beat two: the denial nobody asked for.
    assert "I am not lost." in line, "the denial"
    # The GPS becomes a person she can argue with.
    assert "The GPS lady and I are having a disagreement" in line
    # The number makes the escalation specific, not vague.
    assert "9 recalculations in" in line, "the escalation count"
    # Payoff last: Grandma wins, the machine loses.
    assert line.endswith("and she is losing."), "payoff last"
    # Three short beats, each one sentence, no trailing explanation
    # after the funniest word.
    assert line.count(".") == 3, "three sentences, three beats"
    assert len(line) == 117, "the final length, no drift"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
