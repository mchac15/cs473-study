# sources.md — where course facts come from

Primary sources, in order of authority:
1. `lectures/lecture_dayN_handouts.pdf`: slides, Kluter, autumn 2025.
2. `pw/pwN.pdf`: practical-work handouts (see `guidelines/pw.md`).
3. The student's answers in chat (recorded in `recurring-questions/` / `pw/notes.md`).

Your own general knowledge is a last resort. When you use it, label it
"(general knowledge, not from slides)". The course has its own conventions (OpenRISC
OR1K ABI, its SoC on the FPGA board, its Q-format notation, its cycle counts). Where
the slides fix a convention, the slides win.

## Topic index

| Lecture | Pages | Topics |
|---|---|---|
| L1 `lecture_day1` | 29 | Motivation, SoC architecture, RISC architecture, pipeline execution, coherence problem, stalling, flushing / delay slots |
| L2 `lecture_day2` | 19 | Endianness, compiler view, registers (ABI), memory subsystem: programmer view vs hardware view |
| L3 `lecture_day3` | 20 | Mandelbrot case study, choosing the data type, fixed-point vs floating-point representation, graphics |
| L4 `lecture_day4` | 14 | Profiling, hot-spot detection (float → fixed speed-up analysis) |
| L5 `lecture_day5` | 20 | Volatile memories ((S)SRAM, (S)DRAM), memories & caches, memory facts, non-volatile (EEPROM, OTPROM, …) |
| L6 `lecture_day6` | 17 | BIOS, basic set-up, exceptions, clocking, firmware loading, peripherals |
| L7 `lecture_day7` | 20 | Scratch-pad memories, caches, caches vs SPM |
| L8 `lecture_day8` | 19 | Bus architectures, DMA, PIO, protocols |
| L9 `lecture_day9` | 7 | Program execution, double buffering |

| PW | Topic | Main lectures |
|---|---|---|
| PW2 | The Mandelbrot set (float → fixed point) | L3 |
| PW3 | Profiling and memory distance | L4, L5 |
| PW4 | Caches | L7 |
| PW5 | PIO, interrupts, and latencies | L8, L6 |
| PW6 | DMA and compiler options | L8, L9 |
| PW7 | Coroutines and multitasking | (no lecture: PW-only, in scope) |

If you find this index wrong or incomplete, fix it. It is shared infrastructure.

## Citation convention

Cite as `L<n> p.<page>` (the PDF page; slides also show `Rev. 1.0 – n.m`) and
`PW<n> §<section>` / `PW<n> p.<page>`. Every non-obvious claim in the summary, cheat
sheet or a practice-exam solution should be traceable to a citation.

## Reading tips

- `pdftotext -layout lectures/lecture_day7_handouts.pdf - | less`: fast text.
- Diagrams (pipelines, bus/block diagrams, timing) don't survive text extraction.
  Use the Read tool with `pages: "N"` to see them.
- Don't read all 9 lectures for a narrow question. Use the index above.
