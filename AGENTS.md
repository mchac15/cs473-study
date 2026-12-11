# AGENTS.md — CS-473 exam-prep workspace

This repo prepares one student for the **CS-473 "System programming for SoCs"
final exam** (EPFL, Dr. Theo Kluter). Agents generate and maintain study material
(summary, cheat sheet, practice exams) and answer questions about the course.

Read this file fully before doing anything. Then read the guideline file(s) for the
part of the repo you are about to touch. **No guideline read → no edit.**

## Repo map

| Path | What it is | Guideline (read before touching) |
|---|---|---|
| `lectures/` | Lecture slides (PDF, days 1–9). Primary source of truth. Read-only. | `guidelines/sources.md` |
| `pw/` | Practical-work handouts (PDF, PW2/3/4/6/7). No code. Read-only. | `guidelines/pw.md` |
| `sample-exams/` | The real past exam. **Main agents never open it.** | `guidelines/sample-exams.md` (STRICT) |
| `summary/` | Whole-course summary, published as an Artifact. | `guidelines/summary.md` |
| `cheat-sheet/` | The 4-page exam cheat sheet. | `guidelines/cheatsheets.md` |
| `practice-exams/` | Generated practice exams, published as interactive Artifacts. | `guidelines/practice-exams.md` |
| `recurring-questions/` | The student's questions and pitfalls. **Gitignored**, local only. | `guidelines/recurring-questions.md` |
| `guidelines/` | How agents work here. | this file |
| `.claude/agents/` | Subagent definitions (e.g. `sample-exam-oracle`). | `guidelines/sample-exams.md` |

## Hard rules

1. **Sample exam is firewalled.** Never read, grep or open `sample-exams/` yourself.
   Whenever a task depends on "how the exam does it" (format, difficulty, style,
   point weights, typical question types, grading a sample-exam attempt), follow
   `guidelines/sample-exams.md`: spawn the `sample-exam-oracle` subagent with a
   brief and use only what it returns.
2. **Sources first, then memory.** Course facts come from `lectures/` and `pw/`.
   Cite them (`L5 p.12`, `PW4 §3`). If the slides don't settle it, say so. Don't
   invent course conventions. See `guidelines/sources.md`.
3. **PW uncertainty → ask.** If an answer depends on what the student actually
   implemented or measured in a PW and the handout doesn't settle it, ask the
   student in chat. Don't guess. See `guidelines/pw.md`.
4. **Cheat sheet = 4 pages, exam-relevant only.** Change it only when something
   is missing or there is a big gap. See `guidelines/cheatsheets.md`.
5. **Artifacts are updated in place.** Before you publish, look up the existing URL
   in `guidelines/artifacts.md`, and record new URLs there.
6. **Log the student.** Every question or exam attempt leaves a trace in
   `recurring-questions/`. See `guidelines/recurring-questions.md`.

## What counts as an iteration

An **iteration** is any one of:
- the student **asks a question** about the course;
- the student **requests a practice exam**;
- the student **submits a solution** (to a practice exam or the sample exam).

Every iteration ends with the checklist in `guidelines/iteration.md`. In short:
log to `recurring-questions/` → **update the practice exams** (backlog / fixes / grades,
every time) → update the summary (when the iteration exposes a gap) → update the
cheat sheet (only if really necessary) → commit.

## Reading order for a new agent

1. `AGENTS.md` (this file)
2. `guidelines/iteration.md`: the loop you are part of
3. `recurring-questions/pitfalls.md` (if it exists): what this student gets wrong
4. The guideline for the area you'll touch
5. The sources themselves (`guidelines/sources.md` gives the topic → file index)

## Tooling notes

- PDFs: `pdftotext -layout <file> -` (poppler) or the Read tool with `pages`.
  Slides have useful diagrams. When a figure matters, read the page visually.
- HTML → PDF: `chromium --headless --no-pdf-header-footer --print-to-pdf=out.pdf in.html`.
- Page count: `pdfinfo out.pdf | grep Pages`.
- Artifacts: load the `artifact-design` skill before writing any page, and the
  `artifact-capabilities` skill for pages that store answers (practice exams).
