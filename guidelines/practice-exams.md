# practice-exams.md — generating practice exams

A practice exam must **look and feel like the real exam**: same format, similar
difficulty, same expectation of visible working. Its content must be **relevant course
material**, not a copy of the sample exam.

## Step 0: calibrate against the sample exam (mandatory)

You don't know the format. Get it the way `guidelines/sample-exams.md` prescribes.
**Read that file first**, then spawn the `sample-exam-oracle` subagent with a brief like:

```
TASK CONTEXT: I'm writing practice exam NN for CS-473. Focus requested by the student: <…>.
QUESTION(S):
 1. Structure: number of questions, points per question, sub-part granularity, time.
 2. Question archetypes and the skill each tests (no question text).
 3. Difficulty markers: how much computation/working per point, typical traps.
 4. Topic weight across the course.
RETURN FORMAT: compact bullets / table.
DO NOT: quote question text, numbers or figures.
```

Save the digest in the exam's `meta.md`. If an earlier `meta.md` already holds a
format digest, you may reuse it and skip questions 1–4. Still do step 3 below.

## Step 1: choose content

- Topic coverage: across the course (`guidelines/sources.md`), weighted as the oracle
  reported, plus the student's request.
- Bias toward the student's weak spots: `recurring-questions/pitfalls.md` and the
  open items in `practice-exams/backlog.md` (≥ 1/3 of the points).
- Include PW-flavoured questions (read a code fragment, interpret a measurement).
- Check previous `practice-exams/*/meta.md` and don't repeat questions.
- Every question must be answerable from lectures/PWs. Write the **solution with
  citations** before finalising the question.

## Step 2: write

Folder `practice-exams/NN-<slug>/` (NN = next number, zero-padded):

| File | Content | Shown to student before submission? |
|---|---|---|
| `exam.html` | The Artifact page: questions, figures, answer boxes | yes |
| `solution.md` | Full worked solutions, point rubric, citations | **no** |
| `meta.md` | Brief, oracle digest, topics, artifact URL, attempts & grades | n/a |

`exam.html` requirements:
- Header like a real exam (course, points table, "your way to the solution must be
  clearly visible"), then questions with point values per sub-part.
- Block diagrams / timing diagrams as inline SVG (`artifact-diagramming` skill).
- An answer box per sub-part. The student's answers must **persist and be readable by
  agents**, so load the `artifact-capabilities` skill and store answers with the
  artifact's database (one doc per sub-part). Don't use localStorage. Add a "Submit" state
  so agents know when an attempt is final.
- **No solutions in the page source** (the student could view source). After grading,
  republish the page with a feedback section (score per sub-part + model answer).

## Step 3: difficulty check

Spawn `sample-exam-oracle` again with your **draft questions** (not solutions): "Rate
each question's difficulty and format fit vs the sample exam (1–5) and list concrete
fixes." Apply the fixes. Record scores in `meta.md`.

## Step 4: publish

Load `artifact-design` + `artifact-capabilities`, publish `exam.html`, record the URL in
`meta.md` **and** `guidelines/artifacts.md`, and give the student the link.

## Grading a submission (an iteration)

1. Read the answers (ArtifactData on the exam's artifact, or answers pasted in chat).
2. Grade against `solution.md`'s rubric. Be strict like the real exam: missing working
   = lost points. Give the reasoning per sub-part.
3. Record per-sub-part scores in `meta.md` (`## Attempt 1, 2026-12-11: 21/30`).
4. Log every mistake in `recurring-questions/` (see that guideline).
5. Republish `exam.html` with the feedback section.
6. Run the rest of `guidelines/iteration.md` (summary / cheat-sheet updates if gaps).

## Updating after an iteration (every iteration)

Practice exams are modified in **every** iteration (question, exam request or
submission), so they keep tracking the student's weak spots:

1. **Backlog**: append to `practice-exams/backlog.md` one or more question ideas
   that target what the iteration exposed:
   `- [ ] 2026-12-11 · L7 caches · write-allocate on a write miss, compute extra bus cycles · from: question`.
   The next generated exam must draw at least a third of its points from open backlog
   items, and ticks them off (`- [x] … → 04-caches Q2b`).
2. **Unattempted exams**: if a published practice exam has no attempt yet and the
   iteration revealed that one of its questions is wrong, ambiguous or off-scope, fix
   `exam.html` + `solution.md` and republish (same URL). Note the change in `meta.md`.
3. **Submissions**: follow "Grading a submission" above.

For attempts at the **sample exam itself**, grading goes through the
`sample-exam-oracle` (it alone may see the questions). Record the result in
`recurring-questions/`.
