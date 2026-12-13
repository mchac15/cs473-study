# Practice-exam backlog

Question ideas collected after each iteration (see `guidelines/practice-exams.md`).
Format: `- [ ] YYYY-MM-DD · <topic + source> · <question idea> · from: <question|exam NN|submission NN>`.
Tick off with `- [x] … → NN-<slug> Q<n>` when a generated exam uses it.

- [ ] 2026-12-12 · L7 caches · full address split + tag-memory size for 2–3 configurations (direct-mapped / n-way, WT vs WB → dirty bit); then which addresses share a set · from: submission 01 (A26, A32)
- [ ] 2026-12-12 · L2 endianness · byte-by-byte memory dump of BE stores of shorts/ints, then what a LE peripheral reads without swap · from: submission 01 (A05)
- [ ] 2026-12-12 · L6/PW3 exceptions · given 4 faulting accesses (misaligned, hole, illegal insn, l.sys), name the exception, vector and EPCR · from: submission 01 (A21, A25)
- [ ] 2026-12-12 · L5 flash + PW3 memdist · cost of updating N bytes spread over sectors; SDRAM burst cost at memdist N with a given model · from: submission 01 (A16, A18, A19)
- [ ] 2026-12-12 · PW4 struct layout · sizeof/offsets of mixed-type structs (char/short/int, packed or not) and lines touched by a scan · from: submission 01 (A30)
- [ ] 2026-12-13 · L3 number formats · 3 ranges ([−1,1], (−2,2), [−4,4]) → pick Qm.f with m incl. sign, then a C mul/MAC with correct int64 casts and rounding · from: submission 01 (B2)
- [ ] 2026-12-13 · L3 own float · write myAdd and myMul at bit level (extract, align right, carry/normalise, repack) · from: submission 01 (C11)
- [ ] 2026-12-13 · L6/L8 ISR · cycle count of a listing with mixed SPM/uncached/cached accesses and 2 load-use pairs; a burst count read off a waveform; worst-case rate reusing sub-results · from: submission 01 (B4)
- [ ] 2026-12-13 · PW7 coroutines · which registers a cooperative vs a preemptive switch saves and why; can a stackful coroutine yield from a nested call · from: submission 01 (C08)
- [ ] 2026-12-12 · PW6 / L8 DMA · write the 5 register writes (with swap_u32) to move one 1 KB line SPM → SDRAM with burst 64; give the burst-field value, the size value, bursts per frame, and why smaller bursts are slower · from: question
