# PW3 section: notes for the merge

Fragment: `summary/pw-sections/pw3.html` (section `#pw3`, scoped `<style>`, self-contained `<script>` with ids `pw3-*`).
The two charts are static inline SVG generated from the measured numbers (no JS needed); the step-through trace is JS.

## Points of interest

1. **Counter protocol and semantics**: set masks while stopped, `perf_start()` resets, `perf_stop()`, wait ≥ 5 cycles (pipelined module), `perf_print_cycles` / `perf_print_time`. A counter adds 1 per cycle in which any masked event is high (cycles, not occurrences; OR of masks). Why counter 0 = STALL | ICACHE_NOP_INSERTION (fetch stage inserts l.nop instead of stalling). Widget: 10-cycle toy trace with four counters (step-through).
2. **Cycle accounting**: fetches + (stall | nop) = runtime; CPI; I$ miss rate; bus busy = runtime − idle; cycles → seconds. Fetches = dynamic instruction count, misses = code footprint (34 compulsory misses). Trap: "34 misses so the I$ doesn't matter".
3. **Memory distance experiment**: what `perf_memdist_set(N)` emulates; table with derived CPI, bus-busy %, Δstall per step of N; chart 1 (stacked CPU/bus cycle bars per N, to scale); chart 2 (stall vs N with a dashed linear reference: the growth is super-linear).
4. **Explaining the slowdown**: instruction stream constant, Δruntime = Δstall; frame buffer (512 KB ≫ 8 KB D$) and the VGA's uninterruptible 256-word line bursts (PW3 §1.3) share the bus; contention × longer transfers → super-linear. Self-check estimating the CPU's own bus share (tiny → VGA dominates).
5. **Measurement traps**: profile on the target, drain wait, mask timing, `dcache_flush()` last in `main()` and why, representative input.
6. **Exceptions/syscall half of PW3 (§2.4–2.5)**: compact task → answer → chapter-6 map (no duplication of the ch6 mechanism).

## Sources cited

- PW3 §1.2 (perf.h), §1.3 (VGA burst of nrOfPixelsPerLine/2 words), §2.1 (`dcache_flush()` last in main), §2.2 (masks, start/stop, ≥5-cycle wait, print functions, NOP insertion), §2.3 (memdist 0..63, values 5/25/63), §2.4.1–6, §2.5.1–6.
- L4 p.7–8 (architecture table: no I$ 512.2 s, 1 KiB+SPM 71.0 s, 2 KiB+SPM 14.0 s), L4 p.9–10 (profiling limits), L4 p.13 (counter hardware).
- L5 p.14 (processor–memory gap).
- L6 p.9–12 (vectors, one shared exception routine, l.rfe).
- Student numbers taken from the existing summary ch4 (PW3 notes), ch3 (59.4 MHz, PW2 report), ch6 (l.sys 0x264 / EPC 0x268), ch4 D$-miss question (PW6 16 386 misses).

## Overlap with existing summary

| Where | Element | Recommendation |
|---|---|---|
| `#ch4` | `<h3>The or1300 performance counters (PW3)</h3>` whole block: code listing, bullet list (counts cycles, masks only when stopped, NOP insertion, memdist), "Your PW3 measurement (memdist 0)" paragraph, memdist table, "Fetches and I$ misses never change…" paragraph | **shorten to a link to #pw3**: keep 1–2 sentences on the counter hardware (L4 p.13) and "PW3 measurements and memdist experiment: see #pw3". The #pw3 section contains every number from that block plus derived ones. |
| `#ch4` | first two-column block ("Same program, different chip", "What to measure", limits of profiling) | **keep** (lecture content; #pw3 only cites it). |
| `#ch4` | Amdahl block and the two `details.q` | **keep**. |
| `#ch6` | "Exceptions…", "Run it: SYSCALL(0xAA) from your PW3 program", "The linker glue", "Decoding the syscall number" | **keep** (#pw3 §5 is only a task map that links to them). The tag `Lecture 6 · PW3` stays correct. |
| `#ch5` | "Facts to remember" box (processor-memory gap) | **keep**; optionally add "PW3 emulates this gap with memdist → #pw3". |
| `#ch8` | "Why your interrupt latency varied (PW5)" (VGA 256-word burst) | **keep**; #pw3 links to ch8 for the VGA burst. |
| `#sheet` | no PW3/memdist line | optional: add "fetches + stall|nop = runtime; memdist N: same fetches, Δruntime = Δstall" to the cheat sheet block. |
| `#quiz` | question "In PW3, raising the memory distance from 0 to 63 left which counter unchanged?" | **keep**. |

Possible inaccuracies in the old text:
- ch4 bullet "`perf_memdist_set(N)`: one SDRAM cycle lasts N CPU cycles (0..63)": the handout says 0 means *same frequency as the CPU* (i.e. 1 CPU cycle, not 0); only 63 is spelled out as "one SDRAM clock = 63 CPU clocks". Minor; #pw3 uses the handout wording.
- ch4 sentence "Cause: … the VGA keeps reading the frame buffer in 256-word bursts the CPU must wait behind" is plausible but presented as fact; it is an inference (the handout poses the question without answering). #pw3 labels it as inferred.
- ch4 "A miss lasting 20 cycles adds … 1 to a miss counter" assumes the miss event is a one-cycle pulse; not verifiable from the handout (#pw3 hedges it).

## Assumptions/inferences

- Counter = OR of masked events per cycle, masks settable only while stopped, `perf_start()` resets: taken from existing summary ch4 (from perf.h / profiling_module.txt, not in the repo).
- Counter-2/3 mask names (`PERF_INSTRUCTION_FETCH_MASK`, `PERF_ICACHE_MISS_MASK`) copied from ch4.
- Explanation of the super-linear stall growth (contention with VGA bursts × longer transfers) is inferred from PW3 §1.3/§2.3.
- D$ 8 KB write-back, 32-byte lines, frame buffer 512×512 RGB565: from existing summary ch3/ch7/ch9; the "CPU's own bus share < 1 M cycles" estimate relies on them.
- The `dcache_flush()` rationale (write-back D$ vs VGA reading SDRAM) is inferred from PW3 §2.1 + L7.
- I$ line size unknown: footprint shown as a formula with an explicitly hypothetical 32 B line.
- The 10-cycle trace is a made-up toy (labelled as such), including a cycle where stall and NOP-insertion are both high.

## Open questions for the student

1. PW3: what was the I$ line size (and size) in your VP config? Then 34 misses → exact code footprint.
2. PW3 memdist: did you also record I$/D$ miss counts or bus-idle with the VGA disabled? That would confirm the "VGA dominates the bus" inference.
3. Was the profiled region only `draw_fractal(...)` (not including `dcache_flush()`)?
4. Does `perf_memdist_set` persist across runs/reset, or did you set it back to 0 yourself?
5. Is the counter rule "+1 per cycle if (events & mask) != 0" what you read in `profiling_module.txt`, and does the I$-miss event last one cycle or the whole miss?
