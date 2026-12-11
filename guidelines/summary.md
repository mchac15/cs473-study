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

> **Known gap at harness creation (2026-12-11):** the current summary contains a
> section "The 2023 exam, solved with the reasoning shown". It violates the scope rule.
> The next agent that edits the summary removes that section (any course explanations
> worth keeping move into the matching topic section, rephrased without exam wording)
> and notes it in its iteration report.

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

## When to modify (iteration rule)

Update the summary in every iteration that exposes a gap. That means the student asked
something the summary doesn't answer clearly, got something wrong that the summary
should have prevented, or a new source fact was confirmed (e.g. a PW answer). Keep
edits surgical: extend the relevant section rather than rewriting the page.

## Publishing

1. Load the `artifact-design` skill (the page must work in light/dark mode and at phone width).
2. Publish with the Artifact tool, **updating the existing URL** from
   `guidelines/artifacts.md` (`url` param). Never create a second summary artifact.
   If the URL there is empty, run `Artifact action:list` to find an existing
   "CS-473 Exam Guide" or ask the student. Only then create a new one, and record it.
3. Commit the HTML change.
