#!/usr/bin/env python3
"""Write one Excel 365 formula that counts multi-select survey answers.

Each answer cell in A2:A1000 holds comma-separated choices, the shape a
checkbox survey export lands in. The formula joins the cells, splits
them back into single choices, trims stray spaces, drops blanks, keeps
each choice once, counts mentions per choice, and spills Choice, Count
and Share sorted by count descending, ties A to Z. One live spill
replaces hand-splitting cells, helper columns and pivot rebuilds every
time new answers arrive.
"""

import os
from collections import Counter
from pathlib import Path

ENTRY = """Multi-select survey counter, Excel 365. Answers A2:A1000, comma choices per cell. Paste C2, label C1:E1 Choice|Count|Share:
=LET(x,TRIM(TEXTSPLIT(TEXTJOIN(",",TRUE,A2:A1000),,",",TRUE)),v,FILTER(x,x<>""),u,UNIQUE(v),n,MAP(u,LAMBDA(k,SUM(--(v=k)))),SORTBY(HSTACK(u,n,ROUND(n/SUM(n),2)),n,-1,u,1))
Example A2:A6: "Tea, Coffee" / "Coffee, Tea " / (blank) / "Juice" / "coffee"
Result C2:E4: Coffee 3 0.5 / Tea 2 0.33 / Juice 1 0.17 (count desc, ties A-Z; share of mentions, not respondents).
Use after any checkbox survey export: one live spill replaces manual splitting, helper columns and pivot rebuilds.
Checklist:
- #SPILL!: clear cells below/right.
- Comma inside a choice splits it: rename that option.
- Microsoft Forms uses ; so change both "," to ";".
- Blanks, stray spaces, trailing commas ignored; coffee merges into Coffee.
- CHAR(160) spaces survive TRIM, duplicating choices: clean source.
- Excel 365; in ; locales change only separator commas. Over 32767 chars: split range."""


def simulate_example() -> list[tuple[str, int, float]]:
    """Replay the example the way the Excel formula computes it.

    TEXTJOIN skips the blank cell, TEXTSPLIT breaks each cell on commas,
    TRIM removes the stray space after the second Tea, and Excel text
    comparison is case-insensitive, so lowercase coffee merges into
    Coffee with the first casing shown. Share is mentions over total
    mentions, rounded to two decimals.
    """
    rows = ["Tea, Coffee", "Coffee, Tea ", "", "Juice", "coffee"]
    mentions: list[str] = []
    for row in rows:
        if not row:
            continue
        for piece in row.split(","):
            piece = piece.strip()
            if piece:
                mentions.append(piece)
    counts: Counter[str] = Counter()
    display: dict[str, str] = {}
    for mention in mentions:
        key = mention.lower()
        counts[key] += 1
        display.setdefault(key, mention)
    total = sum(counts.values())
    table = [
        (display[key], count, round(count / total, 2))
        for key, count in counts.items()
    ]
    return sorted(table, key=lambda row: (-row[1], row[0]))


def validate(entry: str) -> None:
    """Check the entry against the brief before anything is written."""
    assert 1 <= len(entry) <= 1000, "the gate allows 1 to 1000 characters"
    assert entry.strip() == entry and entry, "no padding, no empty entry"
    assert "Excel 365" in entry, "the sheet it pastes into is named"
    # Each moving part earns its place: TEXTJOIN with ignore-empty skips
    # blank answers, TEXTSPLIT with a row delimiter spills choices down
    # one column, TRIM merges spacing variants, FILTER drops the empty
    # strings trailing commas leave, UNIQUE lists each choice once, MAP
    # counts mentions inside the in-memory array where COUNTIF cannot
    # reach, and SORTBY ranks by count then name.
    assert 'TEXTJOIN(",",TRUE,A2:A1000)' in entry
    assert 'TEXTSPLIT(TEXTJOIN(",",TRUE,A2:A1000),,",",TRUE)' in entry
    assert 'v,FILTER(x,x<>"")' in entry
    assert "u,UNIQUE(v)" in entry
    assert "n,MAP(u,LAMBDA(k,SUM(--(v=k))))" in entry
    assert "ROUND(n/SUM(n),2)" in entry
    assert "SORTBY(HSTACK(u,n,ROUND(n/SUM(n),2)),n,-1,u,1)" in entry
    # Excel has no open-ended A2:A reference; that is Sheets syntax and
    # would throw #NAME? where this formula claims to paste.
    assert "A2:A," not in entry and "A2:A)" not in entry
    assert "Example A2:A6:" in entry, "a tiny example table"
    assert "Coffee 3 0.5 / Tea 2 0.33 / Juice 1 0.17" in entry
    assert "share of mentions, not respondents" in entry
    assert "Use after any checkbox survey export" in entry
    assert entry.count("\n- ") == 6, "six checklist traps with fixes"
    # The example result must be the result the formula returns.
    assert simulate_example() == [
        ("Coffee", 3, 0.5),
        ("Tea", 2, 0.33),
        ("Juice", 1, 0.17),
    ], "the example table matches the formula"


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
