# PW6 section: notes for the merge

Fragment: `summary/pw-sections/pw6.html` (section `#pw6`, CSS scoped to `#pw6`, script self-contained, ids `pw6-*`).
I checked it in a test copy of the summary, inserted before `#sheet`: no JS error. I also took a screenshot at 420 px: no horizontal overflow; the wide parts (register-write log, code, table) are in scroll containers.

## Points of interest

1. **Build and measure**: `#define __REALLY_FAST__` in main.c vs `-D__REALLY_FAST__` in CFLAGS (scope: one file vs all, which matters for `fractal_fxpt.c`). The -O flag is on makefile line 39. `*i` prints the size in hex 32-bit words (HEX2DEC·4/1024 = kB). Three runs per configuration. Make does not rebuild on flag changes.
2. **Compiler optimisation levels**: what each level does (labelled general knowledge); -O0 is 4.75× slower for software; -O3 = -Ofast because the code is fixed point; bigger (-O3) is not faster; the accelerated version is memory-bound, so the flags barely matter. **Chart A**: three to-scale small multiples (size, software cycles, accelerated cycles).
3. **Why the D$ is the wrong tool for a write-only frame buffer**: write-allocate fills are wasted. Traffic model: 1 MB vs 512 KB per frame, 32 768 vs 512 bus transactions. Energy answer. Coherence trap (flush the D$ before the DMA).
4. **Programming the SPM DMA controller**: register map, control encoding, status bits, error rules, swap_u32. Traps: size in words, and the handout's "15 = 32 bytes" error. **Interactive**: a register builder with presets that shows the 5 writes, the control word and the predicted status bits (alignment, range error, bursts per transfer).
5. **Burst size trade-off**: 256/64/16-word bursts → 6.59/7.02/7.26 M, i.e. 512/2 048/8 192 bursts per frame. Polling shows up as stall cycles. **Chart B**: to-scale bars of all DMA variants against the D$ baseline.
6. **Ping-pong**: the correct loop (where the busy-wait goes, the final wait, the SPM address alternates). When overlap pays. A model estimate from the student's totals: C+T ≈ 12 870, max ≈ 10 090, min ≈ 2 780 cycles per line, so 1.27×. Software C/T ≈ 100, so at most ~1 %. **Interactive chart**: speed-up vs C/T (log x) with a slider and markers for the accelerated and software runs.

## Sources cited

- PW6 §1.2 (VGA line burst), §2.1 (`__REALLY_FAST__`, makefile line 7, cache config), §2.2 (flags, workflow, `*i`, HEX2DEC), §2.3 (SPM/DMA, register map, control/status, error rules, burst sizes, single buffer, uint32_t/uint16_t), §2.4 (energy question, ping-pong steps, "makes sense in the case that").
- L2 p.7 (compiler view; mentioned only indirectly), L4 p.10 (profile on target, compilers optimise per target), L7 p.2–3 (SPM single-cycle, DMA beside the SPM), L8 p.5–6 (bus signals, burst_size = value+1), L8 p.12 (peripheral DMA: one phase), L8 p.15 (polling drawbacks), L8 p.16 (interrupt latencies), L9 p.4–6 (double buffering and its sequence).
- The student's measurements, taken from the existing summary (ch9 "Your measurements", compiler table, ch4 "16 386 misses").

## Overlap with existing summary

| Where | Existing element | Recommendation |
|---|---|---|
| ch9 | `<h3>PW6: the SPM DMA controller (base 0x50000040)</h3>`: register table, control/status paragraph, single-buffer code, `#pw6bars` chart, "Your measurements" bullets | **Remove**; replace with a one-line link to `#pw6`. Everything is in #pw6 §4–6 (register map, status, the bars as chart B with the burst variants added, all the bullets). If removed, also delete the `bars('pw6bars', …)` call in the main script (line ~1479), or it will look for a missing element. |
| ch9 | the two-column pair `.trap` "DMA bypasses the cache" + `.one` "Why DMA + SPM also saves energy" | **Remove** (both are in #pw6 §3), or keep only the coherence trap, since it is a general L8/L9 point. |
| ch9 | `<h3>Compiler optimisation levels (PW6 2.2)</h3>`: table + paragraph + the small note on `-D__REALLY_FAST__` / make clean / burst 15 | **Remove** and link to `#pw6` (§1, §2, §4 trap). Its numbers are kept exactly in chart A. |
| ch9 | "Double (ping-pong) buffering" text + gantt slider widget | **Keep** (lecture 9 content, generic). Optionally add "PW6 application: see #pw6 §6". The small note "PW6 computes a line in the SPM and DMAs it out" can stay. |
| ch9 | tag `Lecture 9 · PW6` | Change to `Lecture 9` (PW6 now has its own section). |
| ch8 | "The SPM DMA register map is in ch. 9 (PW6)." | **Shorten to a link**: "…is in the PW6 section (#pw6)". |
| ch8 | memcpy vs DMA stepper ("PW6 polled the status bit instead") | Keep. |
| ch4 | details.q "You want the D$ miss count…16 386" | Keep (profiling question; consistent with #pw6). |
| ch2 | the line "Small inconsistency in the slides: lecture 6 says the SPM is 4 KB, PW6 says 8 KB" | Keep. |
| sheet | "DMA and buffering" block | Keep (cheat-sheet summary; consistent). |
| quiz | burst/ping-pong questions | Keep. |
| nav bar / hero SVG | no PW6 entry | Consider adding a nav link `PW6` → `#pw6` (the main agent decides how PW sections go in the nav). |

**Possibly wrong or overstated in the old text:**
- ch9 compiler paragraph: "-O3 unrolls and inlines, so it is bigger, but not faster on the or1300 (more I$ pressure, stalls)". The cause is stated as fact but was not measured. In #pw6 I label it as a hypothesis.
- ch9: "-O3 = -Ofast" and "-Os = -Oz" are given as equal levels. They were *measured* equal. The flags are different in gcc. The likely reason for -O3 = -Ofast (no floating point) is now stated, marked as inferred.
- ch9 trap: "Dirty lines still in the D$ (here the last 8 KB of the frame-buffer clear loop)". The handout does not mention a clear loop. That detail presumably came from the student's code, so I kept it generic in #pw6. Please confirm.
- ch9 "Smaller bursts are slower … But a 256-word burst can hold the bus just when the VGA needs it": the second half is speculation (harmless). I reworded it as a self-check answer.
- No factual errors found in the register map or control/status description: both match PW6 §2.3.

## Assumptions/inferences

- All measurement numbers come from the existing summary (the student's PW6 answers). None are new. The ping-pong burst size is assumed to be 256 (not stated anywhere).
- Status bit 4 rule: "SPM-address + Buffer size outside the SPM" is interpreted as last byte = SPM + 4·size − 1 > 0xC0001FFF (size is in words). The builder uses this interpretation, labelled in the page.
- The SPM address register takes the full address 0xC000xxxx, not an offset (as in the existing summary's code).
- The D$ allocates on a write miss (inferred from the 16 386 misses of a write-only loop).
- Polling appears as stall cycles because each poll is an uncached device read (inferred; explains the 84 % stall).
- Model estimate for C and T per line: assumes the whole run = 512 × per-line cost, with no setup or other code. Which of C and T is larger is inferred from the 82 % stall. The software point assumes the same T as the accelerated version.
- Example memory address 0x00080000 in the builder and `0x1910` in the size example are illustrative, not the real values.
- Register/constant names `DMA_BUSY_BIT`, `DMA_FROM_SPM_TO_MEM` and `compute_line` follow the existing summary's code. I have not checked them against dma.h.
- The gcc level descriptions, the "make clean" advice and the -Ofast reasoning are general knowledge and labelled as such.

## Open questions for the student

1. Software version: is 527 M the single-buffer DMA run, the ping-pong run, or both? And what was the ping-pong result for the software version?
2. Which burst size did your ping-pong (5.17 M) run use: 256?
3. PW6 §2.3 asks "what can you observe in the graphical window" for burst 255/63/15 (and for the D$ version). What did you see? Did the image appear line by line, or show artefacts? This is not covered yet.
4. Did your code flush the D$ before the DMA phase (the frame-buffer clear loop mentioned in the old ch9)? What is the flush function called in your sources?
5. Were the three runs of each configuration identical, or did they vary (VGA contention)?
6. Your measured D$ line size: 32 B (as in ch4: 2⁵)? This confirms that the handout's "15 (32 bytes, D$ line size)" is the handout's error.
