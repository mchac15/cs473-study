# cheatsheets.md — the 4-page exam cheat sheet

## Files

- `cheat-sheet/cheatsheet.html`: **editable source** (the thing you edit).
- `cheat-sheet/CS-473 Final Cheatsheet.pdf`: rendered output (the thing printed for the exam).

`cheatsheet.html` exists since 2026-12-12. Each `<section class="page">` is exactly one A4
sheet with 3 columns of fixed height. Overflow doesn't add a page: it spills into a hidden
4th column. So after every edit, open the HTML in a browser (an overflowing page gets a red
outline, and the title reads `CHECK … over=none` when everything fits) **and** check the
page count of the printed PDF. Fonts: Liberation Sans Narrow / Nimbus Sans Narrow and
Liberation Mono. Pages marked `.dense` use 6.8 pt. Don't go smaller than that. Cut content
instead. Mark newly added content with `<div class="new">` until the student has seen it.

Render and check:
```
chromium --headless --no-pdf-header-footer \
  --print-to-pdf="cheat-sheet/CS-473 Final Cheatsheet.pdf" cheat-sheet/cheatsheet.html
pdfinfo "cheat-sheet/CS-473 Final Cheatsheet.pdf" | grep Pages   # must be ≤ 4
```
Then look at every page (Read tool on the PDF) for overflow, clipped boxes or
unreadable font sizes.

## Hard constraints

1. **4 pages, A4, maximum.** If you add something, cut something of lower value. Don't
   shrink fonts below legibility to cheat the limit.
2. **Every line must earn its place for the exam.** Allowed content:
   - definitions that are hard to remember or easy to confuse (cache vs SPM,
     write-back vs write-through, SRAM vs SDRAM timing terms, …);
   - formulas + units + the one-line "why" (Amdahl, cycle/bandwidth estimates,
     Q-format ranges, cache geometry);
   - **ready answers to recurring exercise types** (the procedure, not just the result);
   - tricky things / traps the exam is likely to exploit;
   - traps from `recurring-questions/pitfalls.md` that the student keeps falling into.
3. Not allowed: narrative explanations, history, anything trivially re-derivable,
   anything already well known to the student (check `recurring-questions/`).

## When to modify (iteration rule)

Change the cheat sheet **only if really necessary**: an iteration revealed that
something exam-relevant is **missing**, **wrong**, or there is a **big gap**. Style
polish and reshuffling are not reasons. When unsure, don't change it. Note the
candidate in your iteration report instead.

## Exam relevance

"Exam-relevant" and "recurring exercise types" are judged as the exam does it. Follow
`guidelines/sample-exams.md`: ask the `sample-exam-oracle` subagent, e.g.
"Which of these candidate entries <list> would help on a sample-exam-style paper, ranked?".
Don't read the sample exam yourself.

## Change log

Append one line per change to `cheat-sheet/CHANGELOG.md`:
`2026-12-11 · added I$ line-fill cycle formula (gap found in practice exam 03) · removed EEPROM history`.
