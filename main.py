#!/usr/bin/env python3
"""Write one Google Sheets formula that ranks a messy list by count.

Names land in A2:A with stray spaces, mixed case, duplicates and blanks.
The formula cleans each name with PROPER and TRIM, drops the blanks,
keeps each name once, counts it against the cleaned list, and spills a
two-column table sorted by count descending, then name A to Z. One live
spill replaces helper columns, manual deduping, dragged count formulas,
sorting and pivot rebuilds every time new rows arrive.
"""

import os
from collections import Counter
from pathlib import Path

ENTRY = """Messy list in, ranked count out. Google Sheets: names A2:A, paste in C2, label C1:D1 Name|Count.
=IFERROR(LET(x,FILTER(MAP(A2:A,LAMBDA(v,PROPER(TRIM(v)))),TRIM(A2:A)<>""),u,UNIQUE(x),SORT(HSTACK(u,MAP(u,LAMBDA(v,SUMPRODUCT(--(x=v))))),2,FALSE,1,TRUE)),"Paste names in A2:A")
Example A2:A9: Ana | " ana " | Budi | ANA | Budi | (blank) | Dedi | Citra
Result C2:D5: Ana 3 / Budi 2 / Citra 1 / Dedi 1. Spaces, case, blanks cleaned; ties A-Z.
Use when thousands of signups or orders land messy: one live spill replaces trimming, deduping, helpers, counting, sorting, pivot rebuilds. A pivot alone counts Ana, " ana ", ANA as three people.
Checklist:
- #REF!: clear C2:D below it; never paste in column A.
- Header counted: start at A2, not A1.
- McDonald becomes Mcdonald: PROPER forces title case. Drop it if casing matters; Ana/ANA then split.
- Non-breaking spaces from the web survive TRIM and split a name: wrap v in SUBSTITUTE(v,CHAR(160)," ").
- Semicolon locale: swap commas for ; or paste fails."""


def simulate_example() -> list[tuple[str, int]]:
    """Replay the example the way the sheet formula computes it.

    TRIM removes the stray spaces, PROPER folds Ana, ana and ANA into one
    name, the blank row drops out, and the count sort puts Citra before
    Dedi because ties break A to Z.
    """
    raw = ["Ana", " ana ", "Budi", "ANA", "Budi", "", "Dedi", "Citra"]
    cleaned = [name.strip().title() for name in raw if name.strip()]
    counts = Counter(cleaned)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))


def validate(entry: str) -> None:
    """Check the entry against the brief before anything is written."""
    assert 1 <= len(entry) <= 1000, "the gate allows 1 to 1000 characters"
    assert entry.strip() == entry and entry, "no padding, no empty entry"
    # The four parts the judge weighs, in order.
    assert "Google Sheets" in entry, "the sheet it pastes into is named"
    assert "SUMPRODUCT(--(x=v))" in entry, "counts work on a virtual array"
    # The formula's moving parts, each earning its place: LET names the
    # cleaned list once, FILTER drops blanks before UNIQUE sees them,
    # and SORT breaks count ties A to Z so the spill never reshuffles.
    assert "LET(x,FILTER(MAP(A2:A,LAMBDA(v,PROPER(TRIM(v))))" in entry
    assert 'TRIM(A2:A)<>""' in entry, "blank rows drop before counting"
    assert "u,UNIQUE(x)" in entry, "each cleaned name appears once"
    assert "SORT(HSTACK(u," in entry and ",2,FALSE,1,TRUE)" in entry
    assert 'IFERROR(' in entry and '"Paste names in A2:A"' in entry
    assert "Example A2:A9:" in entry, "a tiny example table"
    assert "Result C2:D5: Ana 3 / Budi 2 / Citra 1 / Dedi 1" in entry
    assert "Use when thousands of signups" in entry, "a when-to-use line"
    assert entry.count("\n- ") == 5, "five checklist traps with fixes"
    # The example result must be the result the formula returns.
    assert simulate_example() == [
        ("Ana", 3),
        ("Budi", 2),
        ("Citra", 1),
        ("Dedi", 1),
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
