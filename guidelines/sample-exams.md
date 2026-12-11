# sample-exams.md — STRICT protocol

`sample-exams/` holds the real past exam (currently `sample-exams/exam-empty.pdf`,
the 2023 semester exam, without solutions). It is the only ground truth for what the
exam looks like. It must not **contaminate** the material the main agent writes.

**This file applies whenever any guideline says "as the exam would do it",
"exam format", "exam difficulty", "exam style" or similar.** Those phrases always
mean: follow this protocol.

## Rules

1. **Main agents never read `sample-exams/`.** No Read, no `pdftotext`, no grep, no
   `ls` of its contents. Don't paste its text into your context in any other way either.
2. To learn anything from it, **spawn a subagent** of type `sample-exam-oracle`
   (defined in `.claude/agents/sample-exam-oracle.md`). If that type is not
   available, spawn a general-purpose subagent and paste the *Oracle instructions*
   below at the top of its prompt.
3. The subagent gets **your brief** (what you are trying to do and what you need
   back). It does **not** get your draft conclusions or the answer you hope for.
   It answers the brief and nothing else.
4. Use the subagent's answer as a **constraint/calibration**, not as content to copy.
   Never reproduce sample-exam questions verbatim or with only the numbers changed
   in practice exams. The exception is grading the student's own attempt at the sample exam.
5. Record what you asked and a one-paragraph digest of the answer in the place
   you used it (e.g. the practice exam's `meta.md`). That way later agents can
   reuse it without re-spawning for the same thing.

## Writing the brief

```
TASK CONTEXT: <one or two sentences: what the main agent is building and why>
QUESTION(S): <numbered, specific questions you need answered>
RETURN FORMAT: <e.g. bullet list / table / rubric / point breakdown>
DO NOT: <e.g. "do not quote question text", "do not propose solutions">
```

Good questions:
- "What is the structure (number of questions, points, question kinds, sub-part
  granularity) and how much working is expected per point?"
- "Rate this draft practice question for difficulty and format fit vs the sample
  exam (1–5) and say what to change. Draft: <…>."
- "Which course topics does the sample exam test, and with what weight?"
- "Grade this student attempt at Q2 of the sample exam. Give a points breakdown and
  the expected reasoning. Attempt: <…>."

Bad questions: "Give me the exam." / "What should my practice exam contain?"
(too open, so the subagent will dump the exam into your context).

## Oracle instructions (for a general-purpose fallback subagent)

> You are the sample-exam oracle for the CS-473 study repo. You may read
> `sample-exams/` and, if needed, `lectures/` and `pw/`. Answer ONLY the questions in
> the brief, in the requested format. Do not quote exam question text unless the brief
> is explicitly grading the student's attempt at that question. Prefer describing
> structure, skills tested, difficulty, point weight and expected working. Do not try
> to steer the main agent beyond the questions asked, and do not volunteer exam
> contents. If a question can't be answered from the sample exam, say so.
