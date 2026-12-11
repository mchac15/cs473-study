# recurring-questions.md — tracking the student's questions and pitfalls

`recurring-questions/` is **gitignored** (personal, local only). Never `git add -f` it.
Create the folder/files if missing.

## Files

- `recurring-questions/log.md`: chronological, append-only. One entry per iteration.
- `recurring-questions/pitfalls.md`: distilled and deduplicated, grouped by topic.
  This is what other agents read (summary, cheat sheet, practice exams).

## Log entry (append to `log.md`)

```
## 2026-12-11 · question | practice-exam NN | sample-exam attempt
- Asked / answered: <the student's question or answer, condensed>
- Topic: <e.g. L7 caches: write policies>
- What was unclear / wrong: <the misconception, in one line>
- Signal: <how it showed: wrong formula, confused terms, missing unit, asked twice…>
- Resolution: <short answer given + source citation>
- Follow-up: <summary/cheat-sheet change made, or "none">
```

Also capture **implicit** signals: the way a question is phrased or answered can reveal
a misconception the student didn't ask about (e.g. using "cache" for a scratch-pad, or
forgetting units). Log those too.

## Pitfalls (update `pitfalls.md`)

After logging, update `pitfalls.md`:

```
## Caches (L7, PW4)
- [x3] Confuses write-back and write-through on a miss → write-allocate question. Last: 2026-12-11
- [x1] Forgets cold misses when counting I$ misses. Last: 2026-12-11
```

- `[xN]` counts occurrences. Bump it instead of adding duplicates.
- A pitfall with N ≥ 2 is a **cheat-sheet candidate** and must be covered in the
  summary's pitfalls for that topic.
- When the student clearly gets it right in a later attempt, mark it `(resolved 2026-12-…)`.
  Don't delete it.
