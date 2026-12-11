# PW4 (Caches): notes for the merge

## Points of interest
1. **Struct layout, alignment, `__packed`** (Q1–3, Q6): field order kept, trailing padding up to a multiple of 4, packed means alignment 1 and misaligned `id`, which needs byte loads. Interactive byte-layout widget (DATALEN slider + packed toggle, 32 B line boundaries, straddling ids marked).
2. **Reading the miss sweep, line size** (Q4–5): misses ≈ lines holding an id ≈ min(256, 256·sizeof/L). The unpacked steps (32 misses per 4 B) and the plateau at sizeof ≥ 32 give L = 32 B. Packed costs *more* misses for DATALEN 29–31 (straddling ids, peak 280). Interactive SVG chart of the model, linked to the slider.
3. **Task 1, field order for pointer chasing** (Q7–8): 64 B node, `id` at 0x00 and `next` at 0x38, so 2 lines per hop. Reordering hot fields gives 1 line per hop (42 → 27). SVG before/after.
4. **Task 2, element size for a linear scan** (Q9–10): 36 B stride, 16 ids = 16 lines. Splitting to `{id; char *data}` (8 B) gives 4 lines + 1 (16 → 5). SVG of the same 128 B, plus a code sketch of `item_init`.
5. **Task 3, loop order / row-major / conflict misses** (Q11–13): 1024 B column stride gives the same set index, so 256 lines compete for 4 ways and every access misses (65 893). Interchange gives 8 257. In-page LRU simulator of the 32×4 D$ (step / run to end). It reproduces 65 886 / 8 256.
6. **Task 4, caches vs I/O** (Q14–15): LED base moved into the cacheable region with a write-back D$, so stores stay dirty in the cache. Fixes: uncacheable address, write-through, flush, disable. `volatile` ≠ uncached. SVG memory map (L7 p.9).
Plus: a measured-results chart (after/before per task) and 6 `details.q` self-checks.

## Sources cited
- PW4 handout: §2.1 p.2–3 (questions, Fig. 2.1 code, Fig. 2.2 plots, PARAM_COUNT = 256); §2.2 p.4 (expected output: sizeof(node_t) = 64, offsets 0x000/0x004/0x038/0x03c, misses 42/16/65 893, LED addresses); Task 1 p.5; Task 2 p.6; Task 3 p.7; Task 4 p.8 (init_dcache: 4K, 4-way, LRU, write-back; LEDS_NEW_BASE 0x08000800, base-address register offset 0x7FC). Page numbers are the handout's own (p. N of 8); PDF page = N + 2.
- L7 p.8 (cacheable vs uncacheable access, I/O), p.9 (memory-region map), p.11–16 (line/offset/index/tag, direct-mapped, thrashing, n-way), p.17 (replacement), p.18–19 (write-through / write-back, dirty bit, coherence).
- L5: only the SDRAM-burst motivation via L7 p.12. Cited in the tag line, no separate claim.
- Student numbers (42→27, 16→5, 65 893→8 257, N = 256, dcache_flush fix) taken from the existing summary ch7 ("PW4 in one table (your graded report)").

## Overlap with existing summary
- **ch7, "PW4 in one table (your graded report)"** (the table with rows 2.1 item_t sweep / Task 1 / Task 2 / Task 3 / Task 4): fully superseded by #pw4 sections 2–6 and the results chart. Recommendation: **shorten to a link to #pw4** (one line: "PW4 task by task, with the numbers: see #pw4").
- **ch7, the two-column block after that table** (`<p><b>__packed</b> removes padding…` and `<p><b>Row-major</b> (C)…`): superseded by #pw4 §1 and §5. **Remove** (or a one-line link).
- **ch7 trap "volatile ≠ uncached"**: duplicated by the #pw4 Task 4 trap. **Keep** in ch7 (it is a general lecture point) and drop one of the two at merge time if space matters. Alternatively keep only the #pw4 one.
- **ch7 trap "Three miss types"**: **keep** (general). #pw4 has a self-check that refers to it.
- **ch7 details.q "Matrix 256 × 256 ints … Predict the misses"** and **"Why does write-through fix the LEDs but cost everywhere?"**: overlap with #pw4 §5/§6. **Keep** both as ch7 self-checks, or move them under #pw4. They don't contradict.
- **ch7 "Run it: four access patterns on a toy data cache"** (toy sim with matrix and LEDs scenarios) and its intro line "Real D$ in PW4: 128 lines of 32 B, and 65 893 vs 8 257 misses": **keep**. It is a toy at a different scale; #pw4 has the full-size simulator. You could add "full-size version: #pw4".
- **ch7 address-splitter note** "Preset is the PW4 Task 3/4 D$ (4 KB, 4-way, 32 B lines = 32 sets)": **keep**.
- **Possible errors / inconsistencies in the old text:**
  - Hero block diagram: "Data cache 8 KB, write-back". PW4 configures the D$ as 4 KB 4-way write-back (PW4 p.8), and L5 p.2 shows "8 kByte (max)". The default size and policy may differ from PW4's setting. Suggest "D$ up to 8 KB (PW4: 4 KB, 4-way)".
  - ch7 says the Task 3 D$ is "4 KB, 4-way": the handout shows the config only for Task 4. Task 3's config isn't in the handout. The simulation with that assumption matches the measured 65 893 / 8 257 almost exactly, so it is probably right, but unconfirmed.
  - ch7 table Task 1 fix "keep aligned(64)": the handout doesn't mention `aligned(64)`. Fine if it came from the report; otherwise drop it.
  - ch7 Task 2 "88 % waste": 4 useful bytes of a 32 B line = 87.5 %. OK.
  - ch7 §2.1 formula "misses ≈ 256·sizeof/L + 1": right up to the plateau (sizeof ≥ L gives 256), and it misses the packed straddle case (DATALEN 29–31). #pw4 gives the min(…) form.

## Assumptions / inferences
- Line size 32 B is derived from Fig. 2.2b (Q5) and is consistent with ch7. The model assumes the arrays start on a line boundary.
- Task 1: the "~11 remaining misses from printf/stack" is inferred (42 − 2·16 = 10). It assumes nodes are line-aligned.
- Task 2: 16 ids read because item 15 is found (PW4 p.4 output), and the +1 for the data line on print are both inferred. The `item_init` code (pool + counter, `MAX_ITEMS`) is a sketch, not the student's code.
- Task 3: N = 256 ints and the array placement (matrix at 0x10000, vectors after it) are assumptions. N comes from the existing summary. The simulator per-iteration order is read out[i], matrix, in[j], write out[i].
- Task 4: the `CACHE_WRITE_THROUGH` macro name isn't in the handout, so the section names no macro. "Coherent" in the L7 p.9 region names isn't explained in the slides, so it isn't used in the argument. Byte loads (`l.lbz`) for packed ids are general knowledge, consistent with ch7's account of the report.

## Open questions for the student
1. Which fixes did you actually use for Task 4 (Q15)? Write-through + `dcache_flush()` as ch7 says, or also moving the base back to 0x50000800?
2. Task 2: how did your `item_init` store the data (static pool, malloc, separate id array)? Is 16 → 5 measured with the item-15 search from the template?
3. Task 1: did you add `__attribute__((aligned(64)))` (ch7 mentions it), or only reorder the fields?
4. Task 3: what was the D$ configuration (size, ways) for Task 3, and is MATRIX_N = 256 with `int` elements?
5. Q6: what did you see in the `datapoint_*.s` files, i.e. byte loads for packed ids, and how much bigger was the code?
