# PW2 section notes (The Mandelbrot set)

## Points of interest
1. **Choosing Qm.f** (`#pw2-q`): integer bits come from the escape test, with worst value (4 + |c|max)² = 42.25, so m ≥ 7 with the sign counted. Fraction bits come from δ = 3/512 and the zoom: Q8.24 makes δ 98 304 LSB, and δ reaches 1 LSB at a zoom of ≈ 2^16.6. Interactive bit-budget widget (m, zoom, view).
2. **Fixed-point idioms, overflow and underflow** (`#pw2-fx`): Q2m.2f product in 64 bits, then `>> f`; `>> 23` for 2xy; constants folded at compile time; three bugs that compile cleanly (cast after the multiply, raw `< 4`, a float left in the loop); the cheaper 32-bit pre-shift variant as a trade-off. Includes a to-scale diagram of which product bits are kept and dropped.
3. **Own float format** (`#pw2-fl`): the PW2 §2.3 layout (s | 23-bit magnitude, 0.5 ≤ mag < 1 | 8-bit excess-250 exponent), why it beats the library, multiply and add algorithms, the escape test as `E ≤ 252`, and the **range trap**: |value| < 32 while x² can reach 42.25. Includes a step-through widget for multiply and add, with an overflow preset.
4. **Reading the measurements** (`#pw2-meas`): the student's 90.98 / 60.73 / 9.29 s converted to cycles and speed-ups, plus a speed-up-per-architecture chart derived from L4 p.7 (7.8× to 54.4×). The point: the speed-up belongs to the program on a given architecture (I$ size against the 52.8 KiB vs 17.3 KiB binaries).
5. **The port itself** (`#pw2-port`): which file changes what (PW2 §2.2 steps 3–5), why the colour functions stay untouched, keeping float out of the hot path, inlining, the function-pointer typedef trap, and what to expect in step 6.

## Sources cited
- PW2 §1.2 (float reminder, Qx.y, typedef example, inlining), §2.2 (steps 1–6, hints 1–2), §2.3 (own format figure, files), §2.4 (grading).
- L3 p.5 (escape condition), p.6 (algorithm, 3 multiplications), p.10 (data-type requirements), p.12 (fixed-point arithmetic, Q2m.2f), p.15 (float add/mul, loss of significance), p.16 (choosing the data type, margins).
- L4 p.2 (1 251.4 s vs 83.0 s), p.3 (is it only software?), p.6 (program sizes 17 728 B / 54 020 B), p.7–8 (run time per architecture table).
- Student numbers (90.98 / 60.73 / 9.29 s, ≈ 1 400 / 900 / 140 cycles/iteration, 512 × 512, n_max 64, encodings 1.0 → 0x400000FB etc.): taken from the existing summary ch3, which says they come from the PW2 report.
- General knowledge (labelled in the text): arithmetic shift rounding toward −∞ and implementation-defined `>>` on negative values, cost of saturation, error growth per iteration.

## Overlap with existing summary
| Where | Element | Recommendation |
|---|---|---|
| ch3 | `<h3>PW2 result on the board (512 × 512, n_max 64)</h3>` + `#pw2bars` + the "about 1 400, 900 and 140 cycles per iteration" caption | **shorten to a link to #pw2** (the #pw2 chart carries the same numbers plus cycles and speed-ups). If removed, also drop the `bars('pw2bars', …)` call in the script (line ≈1472), or it will throw on a missing element (`$('pw2bars')` is null). |
| ch3 | paragraph starting "**Choosing m and f** = range vs resolution. PW2 argument: …" | **shorten to a link to #pw2**. It contains two errors: (a) "Six integer bits would do": with ch3's own definition (m includes the sign), 6 bits give ±32 < 42.25, so **m ≥ 7** is needed. (b) "allows zooming by 2^15 before δ hits one LSB": at 2^15, δ is still 3 LSB; it reaches 1 LSB at 98 304 ≈ 2^16.6. |
| ch3 | paragraph "**Your own format (PW2):** drop everything …" | **shorten to a link to #pw2**, keeping one sentence plus the encoder widget (`#fv`/`#ff`), which #pw2 links to and does not duplicate. It misses the range limit (|v| < 32 vs 42.25). |
| ch3 | trap "**No overflow detection**" | **keep** (short), or fold into a link; #pw2 §2 expands it. |
| ch3 | `details.q` "Q8.24 × Q8.24 without the int64_t cast. What goes wrong?" | **fix or remove**: "garbage for any \|value\| ≥ 2⁻⁴ or so" is wrong. The 32-bit product x²·2⁴⁸ overflows once \|x\| ≥ 2^−8.5 ≈ 0.0028. #pw2 has the corrected question. |
| ch3 | `details.q` "Why did fixed point win even against your own float?" | **remove** (duplicated by the #pw2 question "Why is your float still about 6.5× slower than Q8.24?"), or keep, since it is short. |
| ch3 | trap "**Bits 1..0 of the frame-buffer address must be 0** … In PW2 the stack array …" | **keep**: #pw2 does not cover graphics. |
| ch3 | Mandelbrot explorer, Q converter, decimal float stepper, RGB565 | **keep**: complementary, not duplicated. |
| ch4 | lead "Fixed point was 15× faster …" and `#l4bars` | **keep**: #pw2's speed-up chart is derived from the same L4 p.7 table and links to #ch4 for the raw times. |
| sheet | "Fixed / floating point" block | **keep**. Could add "PW2 own float: s · 23-bit mag (0.5 ≤ m < 1) · 8-bit exp excess-250, \|v\| < 32". |

Other things noticed in the old text:
- The ch3 explorer view (cx −2.5..1, cy ±1.75, δ = 3.5/512) does not match the ch3 text (δ = 3/512, |c| ≤ 2.5). Both are fine, but say which one the PW used.
- The ch3 float-encoder JS has an unreachable branch `fm === 'ex'` (bias 124, 24-bit mantissa); the `<select>` has no `ex` option. It is dead code, or a lost format option.

## Assumptions/inferences
- PW view = cx −2..1, cy −1.5..1.5 (from δ = 3/512 and |c| ≤ 2.5 in the existing ch3). The handout does not give it.
- PW2 §2.3 "1.0 < mag <= 0.0" is a typo for 0.5 ≤ mag < 1 (normalised, bit 30 = 1, no hidden bit). This is consistent with the report encodings quoted in ch3.
- The step-through uses truncation (no rounding) and a 46-bit magnitude product; the student's implementation may differ.
- The excess-250 overflow for values ≥ 32 (e.g. x = 6.5) is derived. Whether the student's code guards against it is unknown.
- The fixed-point code block is a sketch built from the L3/PW2 hints, explicitly not the submitted code.
- "≈ 3.9 M iterations, ≈ 15 per pixel" is derived from the summary's cycles/iteration figures.
- The 9.8× on an 8 KB I$ falling into the "both fit" regime of L4 p.7 is an inference; the setups differ (view, n_max, clock).
- Step 6 expectation (same image, faster, a few boundary pixels may differ) is inferred.

## Open questions for the student
1. What view (cx_0, cy_0, delta) did the provided `main_fxpt.c` use: −2..1 × ±1.5 (δ = 3/512) or something else?
2. Your myflpt multiply: did you form the 46-bit product with `int64_t` (`__muldi3`) or with pre-shifted 16-bit halves? How did you normalise after add/sub (loop or `__clzsi2`)? Did you round or truncate?
3. Did your myflpt guard against exponent overflow (values ≥ 32, e.g. an early exit on |x| ≥ 2 or saturation)?
4. Fixed point: did you use the `int64_t` multiply everywhere, or a 32-bit pre-shift variant? Was 2xy done with `>> 23`? Were the helpers `inline` or macros?
5. PW2 §2.2 step 6, "What can you observe?": what did you report (speed, any visible pixel differences from the float image)?
