# PW open questions

The PW section agents raised these on 2026-12-11, where the handouts don't settle a
detail of the student's own implementation or measurements. When the student answers,
move the answer to `pw/notes.md` (see `guidelines/pw.md`), fix the matching `#pwN`
section of the summary if needed, and delete the question here.

## PW2
1. What view (cx_0, cy_0, delta) did the provided `main_fxpt.c` use: −2..1 × ±1.5 (δ = 3/512) or something else?
2. Your myflpt multiply: did you form the 46-bit product with `int64_t` (`__muldi3`) or with pre-shifted 16-bit halves? How did you normalise after add/sub (loop or `__clzsi2`)? Did you round or truncate?
3. Did your myflpt guard against exponent overflow (values ≥ 32, e.g. an early exit on |x| ≥ 2 or saturation)?
4. Fixed point: did you use the `int64_t` multiply everywhere, or a 32-bit pre-shift variant? Was 2xy done with `>> 23`? Were the helpers `inline` or macros?
5. PW2 §2.2 step 6, "What can you observe?": what did you report (speed, any visible pixel differences from the float image)?

## PW3
1. What was the I$ line size (and size) in your VP config? With it, the 34 misses give the exact code footprint.
2. In the memdist runs, did you also record I$/D$ miss counts, or bus idle with the VGA disabled? Either would confirm the "VGA dominates the bus" inference.
3. Was the profiled region only `draw_fractal(...)` (not including `dcache_flush()`)?
4. Does `perf_memdist_set` persist across runs/reset, or did you set it back to 0 yourself?
5. Is the counter rule "+1 per cycle if (events & mask) != 0" what you read in `profiling_module.txt`, and does the I$-miss event last one cycle or the whole miss?

## PW4
1. Which fixes did you actually use for Task 4 (Q15)? Write-through + `dcache_flush()`, or also moving the base back to 0x50000800?
2. Task 2: how did your `item_init` store the data (static pool, malloc, separate id array)? Is 16 → 5 measured with the item-15 search from the template?
3. Task 1: did you add `__attribute__((aligned(64)))`, or only reorder the fields?
4. Task 3: what was the D$ configuration (size, ways), and is MATRIX_N = 256 with `int` elements?
5. Q6: what did you see in the `datapoint_*.s` files (byte loads for packed ids, how much bigger the code was)?

## PW5
1. What latency values did you see with the VGA on, and with it off? The PW5 charts use example cycle counts until you give real ones.
2. What "irq runtime" did you measure, and what IRQ/s did you derive? Were the prints still in the handler?
3. Does crt0 start, stop or reset the runtime counter around the ISR?
4. Did you have to clear PICSR, or was reading the PIO generator enough?
5. Is dip-switch 1 bit 0, and does "pressed" mean switched to 1?
6. Did you do §2.5 (zoom to centre), and with which step size?
7. Did one SW2 press give one "button handler" line, or several from bounce?

## PW6
1. Software version: is 527 M the single-buffer DMA run, the ping-pong run, or both? What was the ping-pong result for the software version?
2. Which burst size did your ping-pong (5.17 M) run use: 256?
3. PW6 §2.3 asks what you can observe in the graphical window for bursts 255/63/15 (and for the D$ version). What did you see: the image appearing line by line, artefacts? Not covered yet.
4. Did your code flush the D$ before the DMA phase? What is the flush function called in your sources?
5. Were the three runs of each configuration identical, or did they vary (VGA contention)?
6. Is your D$ line size 32 B? That would confirm the handout's "15 (32 bytes, D$ line size)" is a handout error.

## PW7
1. `on_wait`: the handout says "If it returns 0, yield is complete, and the main loop keeps iterating". In your code, does 0 mean the task really suspends and non-zero continue immediately, or the reverse?
2. Which registers does `coro.s` actually save (and does it touch SR)? Needed to replace the 12-word ABI bound with the real frame size.
3. What are the task stack size and the taskman stack-region size in your `taskman.c`/`taskman.h`?
4. Does `locks.c` really use `l.cas` on SSRAM at 0xE0000000? Do the two cores have private data caches?
5. Is the PW7 due date 22 Dec?
