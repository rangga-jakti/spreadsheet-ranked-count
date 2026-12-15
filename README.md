# Spreadsheet Invoice-Payment Audit

[![make.fun](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/rangga-jakti/spreadsheet-ranked-count/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/rangga-jakti/spreadsheet-ranked-count/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

One Google Sheets formula that audits invoices against payments in a
single spill. Invoices sit in A ID, B Billed and payments in D Ref,
E Paid. Paste the formula in G1 and it spills ID, Billed, Paid, Diff
and Status for every ID on either side, sorted by shortfall so the
money still owed reads first.

The audit happens inside the formula: TRIM and UPPER merge ID variants
that differ only in case or stray spaces, UNIQUE over both ID lists
keeps payments with no invoice instead of dropping them, MMULT sums
billed and paid per ID so split payments add up, and ROUND to cents
keeps 0.1+0.2 matching 0.3. Each row is labelled UNPAID, UNDERPAID,
MATCHED, OVERPAID or ORPHAN. That one live spill replaces VLOOKUP in
both directions, pivot sums of split payments, orphan hunting and
shortfall sorting at month-end, and it updates as new rows land.

The entry text carries a worked example proving all five statuses in
five rows (including the split payment and the cent-drift match) and a
five-item checklist: spill blocking, text amounts counting as 0 via
N(), numeric 001 versus text 001, header rows turning into fake
orphans, and semicolon locales.

## Run

```sh
python3 main.py
```

Writes the formula guide to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). Before writing, the program validates the brief:
at most 1000 characters, the named sheet, the example table, the
when-to-use line, five checklist items, and a local replay of the example
proving the stated result is the result the formula returns.
