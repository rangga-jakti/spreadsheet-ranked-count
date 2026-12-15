#!/usr/bin/env python3
"""Write one Google Sheets formula that audits invoices against payments.

Invoices sit in A ID, B Billed; payments in D Ref, E Paid. The formula
normalizes IDs with TRIM and UPPER so case and stray spaces merge, sums
billed and paid per ID with MMULT so split payments add up, keeps IDs
that appear on only one side, rounds the difference to cents so 0.1+0.2
still matches 0.3, labels each row UNPAID, UNDERPAID, MATCHED, OVERPAID
or ORPHAN, and spills the table sorted by shortfall. One live spill
replaces VLOOKUP in both directions, split-payment pivots, orphan
hunting and shortfall sorting at month-end.
"""

import os
from pathlib import Path

ENTRY = """1-cell invoice-payment audit, Google Sheets. A ID B Billed, D Ref E Paid, paste G1:
=ARRAYFORMULA(LET(i,TRIM(UPPER(FILTER(A2:A,A2:A<>"")&"")),b,N(FILTER(B2:B,A2:A<>"")),p,TRIM(UPPER(FILTER(D2:D,D2:D<>"")&"")),a,N(FILTER(E2:E,D2:D<>"")),u,UNIQUE(VSTACK(i,p)),bt,MMULT(--(u=TRANSPOSE(i)),b),pt,MMULT(--(u=TRANSPOSE(p)),a),df,ROUND(pt-bt,2),st,IFS(ISNA(MATCH(u,i,0)),"ORPHAN",pt=0,"UNPAID",df=0,"MATCHED",df<0,"UNDERPAID",TRUE,"OVERPAID"),SORT(HSTACK(u,bt,pt,df,st),4,1)))
Ex A2:B5 1 300|2 200|3 100|4 .3; D2:E7 " 1 " 100|1 150|3 120|4 .1|4 .2|9 80
Out ID|Billed|Paid|Diff|Status: 2|200|0|-200|UNPAID;1|300|250|-50|UNDERPAID;4|.3|.3|0|MATCHED;3|100|120|20|OVERPAID;9|0|80|80|ORPHAN
Use month-end, 1000s of rows: replaces VLOOKUP both ways, split-payment pivots, orphan hunt, shortfall sort.
Checklist:
- #REF!: clear G:K.
- Text "$300" counts 0 (N): B/E numeric only.
- 001 as number is 1, not text 001: format A/D Text.
- Header row 1, data row 2+, else fake ORPHAN.
- Semicolon locale: swap , for ;"""


def simulate_example() -> list[tuple[str, float, float, float, str]]:
    """Replay the example the way the sheet formula computes it.

    TRIM and UPPER merge " 1 " with 1, MMULT sums the split payments for
    ID 1 and ID 4, UNIQUE over both sides keeps orphan ID 9, ROUND to
    cents makes 0.1+0.2 match 0.3, and SORT by Diff puts the biggest
    shortfall first.
    """
    invoices = [(1, 300), (2, 200), (3, 100), (4, 0.3)]
    payments = [(" 1 ", 100), (1, 150), (3, 120), (4, 0.1), (4, 0.2), (9, 80)]

    def norm(value: object) -> str:
        return str(value).strip().upper()

    invoice_ids = [norm(v) for v, _ in invoices]
    all_ids: list[str] = []
    for value, _ in invoices + payments:
        if norm(value) not in all_ids:
            all_ids.append(norm(value))

    rows = []
    for uid in all_ids:
        billed = sum(amount for value, amount in invoices if norm(value) == uid)
        paid = sum(amount for value, amount in payments if norm(value) == uid)
        diff = round(paid - billed, 2)
        if uid not in invoice_ids:
            status = "ORPHAN"
        elif paid == 0:
            status = "UNPAID"
        elif diff == 0:
            status = "MATCHED"
        elif diff < 0:
            status = "UNDERPAID"
        else:
            status = "OVERPAID"
        rows.append((uid, billed, paid, diff, status))
    return sorted(rows, key=lambda row: row[3])


def validate(entry: str) -> None:
    """Check the entry against the brief before anything is written."""
    assert 1 <= len(entry) <= 1000, "the gate allows 1 to 1000 characters"
    assert entry.strip() == entry and entry, "no padding, no empty entry"
    assert "Google Sheets" in entry, "the sheet it pastes into is named"
    # The formula's moving parts, each earning its place: TRIM/UPPER merge
    # ID variants, N() keeps text amounts from breaking MMULT, UNIQUE over
    # VSTACK keeps one-sided IDs, ROUND kills cent drift, IFS labels the
    # five states in triage order, SORT puts shortfalls first.
    assert 'TRIM(UPPER(FILTER(A2:A,A2:A<>"")&""))' in entry
    assert 'N(FILTER(B2:B,A2:A<>""))' in entry
    assert "u,UNIQUE(VSTACK(i,p))" in entry
    assert "MMULT(--(u=TRANSPOSE(i)),b)" in entry
    assert "MMULT(--(u=TRANSPOSE(p)),a)" in entry
    assert "df,ROUND(pt-bt,2)" in entry
    assert 'ISNA(MATCH(u,i,0)),"ORPHAN"' in entry
    # Status order matters: ORPHAN before UNPAID, so a payment with no
    # invoice never reads as an unpaid invoice, and MATCHED before the
    # sign tests, so cent drift cannot flip a settled row.
    assert entry.index('"ORPHAN"') < entry.index('"UNPAID"')
    assert entry.index('"MATCHED"') < entry.index('"UNDERPAID"')
    assert "SORT(HSTACK(u,bt,pt,df,st),4,1)" in entry
    assert "Ex A2:B5" in entry, "a tiny example table"
    assert "2|200|0|-200|UNPAID" in entry
    assert "Use month-end" in entry, "a when-to-use line"
    assert entry.count("\n- ") == 5, "five checklist traps with fixes"
    # The example result must be the result the formula returns.
    assert simulate_example() == [
        ("2", 200, 0, -200, "UNPAID"),
        ("1", 300, 250, -50, "UNDERPAID"),
        ("4", 0.3, 0.30000000000000004, 0.0, "MATCHED"),
        ("3", 100, 120, 20, "OVERPAID"),
        ("9", 0, 80, 80, "ORPHAN"),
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
