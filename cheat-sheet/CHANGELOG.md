# Cheat-sheet changelog

- 2026-12-12 · added editable source `cheatsheet.html`: a faithful rebuild of the 4-page PDF in Liberation/Nimbus Sans Narrow. Pages 2 and 4 use the `.dense` class (6.8 pt) to fit.
- 2026-12-12 · §17 Exceptions: added the green "Which one fires?" rule. It separates misaligned access (alignment …28) from a memory hole or time-out (bus error …08), lists illegal / IRQ / l.sys / l.trap, and gives the program-vs-BIOS prefix with the 0x102 example. Gap found in practice exam 01, A21. No content removed.
- 2026-12-13 · §8/§9 green boxes: pseudocode replaced by **real C** at the student's request.
  - `fx_add`/`fx_mul` (int64_t, rounding), with div, conversion, mixed formats and MAC kept as comments.
  - `f_mul`/`f_add` for the own format (MM/EM/B macros for PW2 or 2023): XOR sign, bias, one-shift normalisation; add with swap so |a|≥|b|, right alignment, carry, cancellation, signed subtraction. IEEE differences and the no-overflow limit (|v|&lt;32) as comments.
  - Compiled with gcc and tested against `double` on 225 operand pairs within range: 0 failures.
- 2026-12-13 · §11 red 2023 box (Q3c): listed all four accepted reasons for f2 speeding up untouched (① fewer evictions · ② new code layout / no aliasing · ③ less bus occupation · ④ f3 leaves f2's data cached), at the student's request. Was 2 reasons.
- 2026-12-13 · §8 red 2023 box (Q2a) **corrected**: ±4 is inclusive, so x, y are Q4.28, b Q1.31, the product/accumulator Q5.59, and the return is &gt;&gt; 31 → Q4.28. Q3.29 only with the stated assumption that +4.0 never occurs. The student spotted it.
- 2026-12-13 · §8/§9: added the green pseudocode boxes, at the student's request.
  - **Fixed point:** convert, add/sub/align, cmp/neg/abs, ×÷2ⁿ, mul with rounding and mixed formats, div, MAC, overflow/saturation.
  - **Floating point:** unpack/pack, mul, div, add/sub with alignment, carry and cancellation, cmp, neg/abs, rounding, own-format variant.
  - Page 2 resized (`.dense2`: 6.5 pt body, 5.7 pt code, tighter boxes).
  - Replaced by the boxes: the fixed-point multiply snippet, the Q8.24 product table, the prose float add/mul/div plus the decimal check, and the 2023 myMult listing (the exam box now gives it inline and points to the "own fmt" lines).
  - Removed for space: the colouring schemes, the RGB565 history, the SRAM ns timings, the "other perf masks" line, the memories summary table (it repeated the paragraph), the bus-occupied vs CPU-stalled aside, and the SDRAM chip geometry (CL, t<sub>RCD</sub>/t<sub>RP</sub> and refresh kept).
