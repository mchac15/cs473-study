# Practice exam 01: full course

- **Artifact:** https://claude.ai/artifact/98kforsC4rwK1V7SCx1HVD (private; answers in db collections `answers/<qid>` and `attempt/current`, owner-only rules)
- **Created:** 2026-12-12, at the student's request: "as many questions as reasonable", MCQs for closed questions, open ones otherwise, exam-style exercises, non-obvious MCQ options.
- **Points:** 109 in total.
  - A: 46 MCQs (1 pt each), answer letters balanced (a 11, b 12, c 11, d 12), options of similar length.
  - B: 30 pts, the sample exam's 7/7/5/11 shape.
  - C: 13 open questions, 33 pts.
- **Sources:** all of L1–L9 and PW2–PW7. Every MCQ is cited in `solution.md`.
- **Build:** `exam.html` was assembled from parts (head, A data, B/C data, app script) by a scratch build script. Edit `exam.html` directly from now on.

## Oracle digest: format (brief 1)
- The real paper: 4 questions, 30 pts (7/7/5/11), 15 sub-parts of 1–3 pts, no MCQs, sub-parts (a)…(e), each with the points in the margin. Cover line: "your way to come to your solution needs to be clearly visible".
- Archetypes:
  - theory one-liner from a symptom;
  - explain a concept;
  - reason on a block diagram;
  - Q-format design;
  - a design-rationale "why";
  - C code in a custom number format;
  - profiling arithmetic, Amdahl plus a side effect;
  - ISR cycle count from an OR1K listing (delay slot, uncached I/O, stack in SPM);
  - max rate;
  - I$ lines from an unaligned start;
  - SDRAM burst from a waveform;
  - worst-case aliasing.
- About 1 reasoning step per point.
- Topics weighted:
  - number formats ~23 %
  - profiling ~17 %
  - ISR latency ~17 %
  - coherence/Harvard ~13 %
  - cache geometry ~13 %
  - SDRAM ~7 %
  - cache vs SPM ~7 %
  - endianness ~3 %
- Not tested last time: pipeline hazards, ABI, DRAM internals and non-volatile memories, BIOS, cache policies, bus/DMA, buffering, compiler options, coroutines, memory distance.

## Oracle digest: difficulty check (brief 2) and fixes applied
- Part B difficulty ≈ the sample's (mostly 3/5). Fixes applied:
  - B2(c) typedefs leaked (a)/(b), so it now uses an `int32_t` signature plus round-to-nearest.
  - B3(b) now folds the draw_screen side effect into the speed-up and says the CPU blocks.
  - B1(c) clarified that the CPU wrote the frame. B1(d) figure gained a DMA master, and the answer must name the waiting path.
  - B4 was too isomorphic to the sample. Now a 2-way 1 KB I$ with 16-B lines (count lines **and** sets), bursts capped at 4 beats (2 bursts per line), and (e) inverted (minimum clock for 50 k events/s). All givens made explicit (12 cycles total for a PIO load, `events` cacheable, stall rule incl. SPM, l.rfe cost, events serialised, no refresh/arbitration).
  - Added C11 (custom float `myAdd` in C), C12 (inlining) and C13 (SPM vs cache), which the oracle found missing.

## Attempts
### Attempt 1, 2026-12-12 (multiple choice only; grade only Part A, per the student)
- **Part A: 37 / 46 (80 %)**, after the regrade below (first graded at 36).
- **Regrade:** A19 accepted. The stem had no old/new values, and 0.7 ms is right for a 1→0-only change. Stem fixed to 0x0F → 0xF0 (v4).
- Wrong (answer → key):
  - A05 b→a: endianness byte order
  - A16 b→d: memdist meaning
  - A18 a→c: line fill with the stated L7 model
  - A19 b→a: flash needs a sector erase
  - A21 b→a: alignment vs bus-error vector
  - A25 c→a: weak/strong symbols
  - A26 d→c: valid bit forgotten in tag memory
  - A30 b→d: struct padding to the member alignment
  - A32 b→a: set index of a 1 KB stride
  - A41 d→b: why SPM + DMA saves energy
- Republished as v2 with per-question feedback (key, the student's choice, explanation with source).

### Attempt 1, open parts, 2026-12-13 (Part B and C submitted the next day)
- **Part B: 15.5 / 30 (52 %) · Part C: 21.5 / 33 (65 %) · total with A: 74 / 109 (68 %).**
- B: B1 6/7 · B2 2/7 · B3 3.5/5 · B4 4/11.
- C: C01 3 · C02 2.5 · C03 1 · C04 2 · C05 3 · C06 1.5 · C07 2 · C08 0.5 · C09 1 · C10 2 · C11 0.5 · C12 1 · C13 1.5.
- Weakest:
  - Q-format sizing: m off by one (Q3.29 for |x| &lt; 2, apparently copied from the 2023 answer);
  - int64 cast placed after the multiply, and unsigned types for signed values;
  - ISR cycle counting (which instructions cost extra);
  - waveform burst length (8 vs 9);
  - dropping the base work per event in B4e;
  - cooperative-switch register sets reversed;
  - float-add alignment direction.
- Follow-through credit given where later parts consistently used an earlier wrong value (B2b).
- Republished as v5 with per-part marks and feedback.
