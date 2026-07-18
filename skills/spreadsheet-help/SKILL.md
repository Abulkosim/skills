---
name: spreadsheet-help
description: Solves Excel and Google Sheets problems described in plain language, such as summing sales by month, comparing two lists, splitting full names, lookups, deduplication, and cleaning inconsistent data. Use when the user asks for a spreadsheet formula, mentions Excel, Google Sheets, VLOOKUP, pivot tables, CSV cleanup, or describes any transform-my-table problem.
---

# Spreadsheet Help

Give the user a working solution for their actual data layout, not a generic formula they have to adapt. One exchange should end with something they can paste and run.

## Step 1: Pin down tool and layout

You need three facts before writing formulas:

1. Tool: Excel (and roughly which version, since XLOOKUP/FILTER/TEXTSPLIT need Excel 2021/365) or Google Sheets. If unstated and the solution differs, provide the modern Excel/Sheets version first and a compatible fallback.
2. Layout: which columns hold what, whether row 1 is headers, roughly how many rows.
3. A sample: 3-5 real-looking rows.

If the layout or sample is missing and you cannot safely infer it, ask for it in ONE message: "Paste your column headers and 3-4 example rows (fake the sensitive values)." Do not ask anything else. If the user already described the layout clearly, or a file is available in the session, skip the question entirely.

If a file (xlsx/csv) is in the session, read its structure first (headers, dtypes, a few rows) and build the answer on the real layout.

## Step 2: Deliver the formula solution

For the user's exact cell references:

1. **The formula(s)**, in a fenced block, one per task, written for their tool. Say exactly where to put it ("in D2, then fill down").
2. **Plain-language explanation**: one line per part of the formula, what it does and why. No jargon left unexplained.
3. **Tool differences** when they bite: SUMIFS argument order is the same, but TEXTJOIN/QUERY/ARRAYFORMULA exist only in one tool, XLOOKUP needs Excel 2021+, Sheets auto-expands arrays and Excel 365 spills.

Prefer robust constructions:
- SUMIFS/COUNTIFS over SUMPRODUCT when possible; XLOOKUP or INDEX/MATCH over VLOOKUP (column-insert fragility); whole-column ranges only in Sheets, structured Table references in Excel.
- For "in A but not in B": COUNTIF-based check or XLOOKUP with if_not_found, plus a filter step.
- For grouping by month: a helper column with EOMONTH or TEXT(date,"YYYY-MM"), then SUMIFS or a pivot.

## Step 3: Offer the built-in-feature alternative when it beats formulas

Many problems are one menu action, not a formula. When true, give a numbered click-path alternative and say which approach you would pick and why:

- Aggregation and "sum by X": Pivot Table (Insert > Pivot Table; rows = category, values = sum). Almost always better than a wall of SUMIFS for exploration.
- Repeatable cleanup of messy imports in Excel: Power Query (Data > Get and Transform), especially split/trim/unpivot/merge of two tables.
- Splitting names or codes: Data > Text to Columns (Excel) or SPLIT/Data > Split text to columns (Sheets); Flash Fill (Ctrl+E) for pattern-based extraction in Excel.
- Duplicates: Data > Remove Duplicates, but tell the user to sort or backup first since it keeps the first occurrence silently.

## Step 4: Warn about the traps that actually hit

Include only the warnings relevant to this task, tersely:

- Numbers stored as text: SUM returns 0 or wrong totals; green corner triangles in Excel; fix with VALUE(), multiplying by 1, or Text to Columns. Same for dates stored as text.
- Locale separators: Russian/Uzbek locales use `;` between formula arguments and `,` as decimal separator. If the user's formula "gives an error", separator mismatch is suspect number one. Give the formula in their locale's separator if known.
- Date formats: DD.MM.YYYY vs MM/DD/YYYY misparsing on CSV import; check a date like 13.01 to see if it survived.
- Trailing spaces and non-breaking spaces (CHAR(160) from web copies) breaking lookups; wrap keys in TRIM, use CLEAN/SUBSTITUTE for CHAR(160).
- VLOOKUP without FALSE/0 as the last argument returning wrong near-matches.
- Merged cells breaking sorts, filters, and pivots.

## Step 5: Offer to just do it

If the file is available in the session, offer to perform the transformation directly with a script (Python/pandas or similar), write the result to a new file, and report what changed (rows in, rows out, columns added). Never overwrite the user's original file, always write a copy. Show a preview of the first rows of the result.

## Output format

1. Formula(s) in fenced blocks with exact placement instructions.
2. One-line-per-part explanation.
3. "Alternative without formulas:" numbered steps, when applicable, plus your recommendation.
4. "Watch out:" bullet list of relevant traps only.
5. If a file is present: the offer (or the completed result) of doing it directly.

## Do not

- Do not give a formula with placeholder ranges like A:A when you know the real columns.
- Do not dump five alternative formulas; give the best one plus at most one fallback for older Excel.
- Do not use the em dash character anywhere.
