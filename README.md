# Multi-Select Survey Counter

[![make.fun](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/rangga-jakti/spreadsheet-ranked-count/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/rangga-jakti/spreadsheet-ranked-count/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

One Excel 365 formula that counts multi-select survey answers. Each
answer cell in A2:A1000 holds comma-separated choices, the shape a
checkbox form export lands in. Paste the formula in C2 and it spills
Choice, Count and Share, sorted by count descending with ties A to Z.

The counting happens inside the formula: TEXTJOIN gathers the answer
cells while skipping blanks, TEXTSPLIT breaks them back into single
choices down one column, TRIM merges spacing variants, FILTER drops
the empty strings trailing commas leave, UNIQUE lists each choice
once, and MAP counts mentions inside the array. Share is mentions over
total mentions. That one live spill replaces hand-splitting every cell,
helper columns and pivot rebuilds each time new answers land, and it
updates as the export grows.

The entry text carries a worked example proving the blank row, the
stray space and the lowercase merge in five rows, plus a six-item
checklist: spill blocking, commas inside a choice, the Microsoft Forms
semicolon variant, ignored blanks and trailing commas, non-breaking
web spaces, and the Excel 365 and TEXTJOIN limits.

## Run

```sh
python3 main.py
```

Writes the formula guide to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). Before writing, the program validates the brief:
at most 1000 characters, the named sheet, the example table, the
when-to-use line, five checklist items, and a local replay of the example
proving the stated result is the result the formula returns.
