# cheatsheets.md — the 4-page exam cheat sheet

## Files

- `cheat-sheet/src/cheatsheet.src.html`: **the editable source** (since 2026-12-14). Content in
  reading order inside `<main id="flow">`, in five parts, each started by
  `<div class="part" data-title="…">` on a new page:
  **Theory** (by lecture/PW topic) · **Exam questions &amp; recurring exercises** (all 2023
  answers in dashed red `.exam` boxes + recipes) · **Code** (all C/asm) · **Numbers, constants
  &amp; registers** (units, memory map, register maps, vectors, measurement tables) ·
  **Glossary** (non-obvious terms only). Put new content in the part it belongs to: exam answers
  never in Theory, code never in Theory, numbers/tables of values in Constants.
- `cheat-sheet/build.py`: run `python3 cheat-sheet/build.py`. The source's own script packs the
  blocks into A4 pages of 3 columns (headings stay with the next block); the build captures
  the result as `cheat-sheet/cheatsheet.html` (generated, don't edit) and prints
  `cheat-sheet/CS-473 Final Cheatsheet.pdf`. It prints `check: pages=N over=none` and fails if a
  single block is taller than a column.
- `cheat-sheet/CHANGELOG.md`: one entry per change. `CS-473 Final Cheatsheet EDIT.pdf`: Atilla's
  2026-12-13 edit, already merged (kept for reference).

Fonts: Liberation/Nimbus Sans Narrow 7 pt, Liberation Mono (code 5.8 pt). Don't go smaller:
cut content instead. After a build, look at the changed pages (Read tool on the PDF).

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
