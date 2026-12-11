# summary.md — the whole-course summary

## Files

- `summary/CS-473 Exam Guide(1).html`: the summary source (single self-contained HTML).
  Publishing it as an Artifact also makes it a page the student can open anywhere.
- Its Artifact URL is recorded in `guidelines/artifacts.md`.

## Scope

The summary covers **all course content, except the exam**:
- all 9 lectures and all PWs (PW2, 3, 4, 6, 7), including PW-only topics (coroutines /
  multitasking);
- worked examples built from lectures/PWs;
- **no sample-exam content**: no solved sample exam, no exam questions, no exam
  logistics. Exam-style practice lives in `practice-exams/`, exam calibration in
  the cheat sheet.

The solved-exam section and all inline "exam 2023 Qx" material were removed on
2026-12-11. Don't reintroduce them. Exam-calibrated content belongs in
`practice-exams/` and the cheat sheet.

## Structure

Keep the existing topic order (follows the course). It currently has: SoC & pipeline ·
memory subsystem · number formats · profiling · memories · BIOS/exceptions ·
caches & SPM · bus/DMA/PIO/interrupts · buffering · coroutines & multicore,
followed by a quick-reference and a self-check quiz. Each topic section should have:
1. the core idea in 2–3 sentences;
2. the mechanism (diagram where it helps: use inline SVG, see the `artifact-diagramming` skill);
3. formulas / numbers with units;
4. pitfalls (pull from `recurring-questions/pitfalls.md`);
5. source citations (`L7 p.12`, `PW4 §3`).

### PW sections

Each practical has its own section (`#pw2`, `#pw3`, `#pw4`, `#pw6`, `#pw7`), placed right
after its lecture chapter. Lecture chapters keep the lecture material and link to the PW
section instead of repeating it. The sources of each section live in `summary/pw-sections/`:
`pwN.html` (the fragment as merged) and `pwN.notes.md` (points of interest, sources,
assumptions). The merged page is the source of truth after the merge. Edit it, not the
fragment, unless you are regenerating a whole PW section. Each section's script is
self-contained (`pwN-` ids, wrapped in try/catch), so editing one can't break another.
Open questions about the student's own PW work are in `pw/open-questions.md`.

## When to modify (iteration rule)

Update the summary in every iteration that exposes a gap. That means the student asked
something the summary doesn't answer clearly, got something wrong that the summary
should have prevented, or a new source fact was confirmed (e.g. a PW answer). Keep
edits surgical: extend the relevant section rather than rewriting the page.

## Publishing

1. Load the `artifact-design` skill (the page must work in light/dark mode and at phone width).
   The file has no `<!DOCTYPE>/<html>/<head>/<body>` wrapper on purpose; the
   publish step adds it. Keep `<title>CS-473 Course Summary</title>` at the top.
2. Publish with the Artifact tool, **updating the existing URL** from
   `guidelines/artifacts.md` (pass it as `url`). Never create a second summary artifact.
   The student shares it publicly from the page's Share menu. A republish keeps the
   same link and sharing.
3. Commit the HTML change.
