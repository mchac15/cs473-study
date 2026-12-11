# iteration.md — the loop every agent runs

## 1. Classify the request

| Kind | Trigger | Main work |
|---|---|---|
| **Question** | The student asks about a course topic | Answer from sources with citations (`guidelines/sources.md`). Ask in chat if a PW detail is uncertain (`guidelines/pw.md`). |
| **Exam request** | "Give me a practice exam (on X)" | `guidelines/practice-exams.md` (involves the sample-exam oracle) |
| **Solution submission** | The student submits answers to a practice exam or the sample exam | Grade per `guidelines/practice-exams.md` → "Grading a submission" |
| **Maintenance** | "Improve the summary / cheat sheet" | The matching guideline. Still log if it was triggered by a gap. |

Answering style for questions: direct answer first, then mechanism, then a worked
number if relevant, then the trap. Keep it short. Ask a check-question back if the
phrasing suggests a misconception.

## 2. Close the iteration (checklist, in order)

- [ ] **Log** the iteration in `recurring-questions/log.md` and update
      `recurring-questions/pitfalls.md` (`guidelines/recurring-questions.md`).
- [ ] **Practice exams (every iteration)**: update `practice-exams/` per
      `guidelines/practice-exams.md` → "Updating after an iteration". That means
      adding the exposed weak spot to `practice-exams/backlog.md`, and if this was a
      submission, storing grades in the exam's `meta.md` and republishing it with feedback.
- [ ] **Summary**: if the iteration exposed a gap or wrong/unclear explanation, patch
      the relevant section and republish the artifact (`guidelines/summary.md`).
- [ ] **Cheat sheet**: only if something exam-relevant is missing or there is a big gap
      (`guidelines/cheatsheets.md`). Otherwise skip and say why in one line.
- [ ] **Never modify `sample-exams/`.** It is read-only ground truth, reached only via the oracle.
- [ ] **Commit** tracked changes (`git add` excludes `recurring-questions/` automatically):
      `iteration(<kind>): <one-line what changed>`. Don't push unless asked.

## 3. Report to the student

End with a short report: the answer/grade, what was logged, and which artifacts or
files changed (with links). If you skipped the summary or cheat-sheet update, give the
reason in a few words.
