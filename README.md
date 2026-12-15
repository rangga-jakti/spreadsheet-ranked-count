# Spreadsheet Ranked Count

[![make.fun](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/rangga-jakti/spreadsheet-ranked-count/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/rangga-jakti/spreadsheet-ranked-count/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

One Google Sheets formula that turns a messy list of names into a ranked
count table. Names sit in A2:A with stray spaces, mixed case, duplicates
and blank rows. Paste the formula in C2 and it spills Name and Count
columns sorted by count descending, ties A to Z, updating live as new
rows arrive.

The cleaning happens inside the formula: PROPER and TRIM fold Ana,
" ana " and ANA into one person before counting, blanks drop out, and
SUMPRODUCT counts each unique name against the cleaned array. That one
spill replaces helper columns, manual deduping, dragged count formulas,
sorting, and rebuilding a pivot table on dirty data, where a pivot alone
would count the three Ana spellings as three people.

The entry text carries a worked example (Ana 3, Budi 2, Citra 1, Dedi 1,
with the tie proving the A to Z break) and a five-item checklist: spill
blocking and circular placement, header rows, PROPER mangling names like
McDonald, non-breaking spaces pasted from the web, and semicolon locales.

## Run

```sh
python3 main.py
```

Writes the formula guide to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). Before writing, the program validates the brief:
at most 1000 characters, the named sheet, the example table, the
when-to-use line, five checklist items, and a local replay of the example
proving the stated result is the result the formula returns.
