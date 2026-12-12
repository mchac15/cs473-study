# Practice-exam backlog

Question ideas collected after each iteration (see `guidelines/practice-exams.md`).
Format: `- [ ] YYYY-MM-DD · <topic + source> · <question idea> · from: <question|exam NN|submission NN>`.
Tick off with `- [x] … → NN-<slug> Q<n>` when a generated exam uses it.

- [ ] 2026-12-12 · L7 caches · full address split + tag-memory size for 2–3 configurations (direct-mapped / n-way, WT vs WB → dirty bit); then which addresses share a set · from: submission 01 (A26, A32)
- [ ] 2026-12-12 · L2 endianness · byte-by-byte memory dump of BE stores of shorts/ints, then what a LE peripheral reads without swap · from: submission 01 (A05)
- [ ] 2026-12-12 · L6/PW3 exceptions · given 4 faulting accesses (misaligned, hole, illegal insn, l.sys), name the exception, vector and EPCR · from: submission 01 (A21, A25)
- [ ] 2026-12-12 · L5 flash + PW3 memdist · cost of updating N bytes spread over sectors; SDRAM burst cost at memdist N with a given model · from: submission 01 (A16, A18, A19)
- [ ] 2026-12-12 · PW4 struct layout · sizeof/offsets of mixed-type structs (char/short/int, packed or not) and lines touched by a scan · from: submission 01 (A30)
- [ ] 2026-12-12 · PW6 / L8 DMA · write the 5 register writes (with swap_u32) to move one 1 KB line SPM → SDRAM with burst 64; give the burst-field value, the size value, bursts per frame, and why smaller bursts are slower · from: question
