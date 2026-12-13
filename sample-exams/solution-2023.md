# CS-473 exam 19.12.2023: short solution (30 pts)

Written by the sample-exam oracle for the student. Main agents must not read this file.

## Q1 Theory (7)

**(a) 1 pt.** Endianness. The bytes are reversed (11 22 00 00 instead of 00 00 11 22) because the or1300 is big-endian and the device/memory is little-endian. Fix: `swap_u32()` on every device word. *(L2/L6 memory map, PW5)*

**(b) 2 pt.** Coherence means a newer copy of a datum exists somewhere other than where it is being used (a location problem, not a timing one). In Kluter's terms, it occurs on a single CPU in two ways:
(1) in the **pipeline**, a result is still in E/M/W while the next instruction already reads the stale register (L1 p.25), fixed by forwarding;
(2) with a **write-back D$ (or SPM)**, the dirty line is only in the cache while DMA/VGA reads SDRAM, or DMA writes SDRAM while the D$ keeps a stale copy (L7 p.18-20). Fixes: flush, write-through, or uncacheable memory. Naming one cause well, with an example, should earn the points. Naming both is safest. *(L1, L7)*

**(c) 2 pt.** A cache is invisible in the address map: hardware (tags + FSM + replacement) decides which copies it holds, it is transparent, and its timing is unpredictable (misses, thrashing). An SPM is a small on-chip RAM with its own address range: software decides what goes in (copy/DMA), access is 1 cycle and deterministic, and the hardware is cheaper (no tags). *(L7)*

**(d) 2 pt.** Harvard means instruction and data are accessed in the same cycle over separate paths. Two scenarios:
(1) an I$ hit and a D$ hit in the same cycle;
(2) an I$ hit while the data master uses the bus (D$ miss to SDRAM, or an uncached access to Periph 1), or symmetrically an I$ miss over the bus while the D$ hits.
Counter-case: when both masters need the bus, the system behaves as Von Neumann. *(L1 p.20-21, L7)*

## Q2 Number formats (7)

**(a) 2 pt.**
*(Corrected 2026-12-13 after the student pointed it out: ±4 is inclusive.)*
- x (sensorData): **Q4.28**. −4 ≤ x ≤ 4 includes +4.0, and Q3.29 covers only [−4, 4) (max 4 − 2⁻²⁹), so a sign bit + 3 integer bits are needed. Q3.29 is acceptable only if you state that +4.0 never occurs.
- b (coefficients): **Q1.31**, because |b| < 1 (bound excluded).
- result (accumulator): **Q5.59 in 64 bit**, because Q4.28 × Q1.31 = Q5.59 (Q4.60 if you chose Q3.29). Partial sums may wrap, but two's-complement wrap cancels when the final |y| ≤ 4.
- return y: **Q4.28**, obtained as `(int32_t)(acc >> 31)` (59 − 28 = 31).

Alternative: shift each product right by 31 and accumulate in 32-bit Q3.29. This is cheaper but loses precision. *(L3, PW2)*

**(b) 2 pt.** Both functions are called `length` times in the hot loop. Each call costs:
- argument moves to r3/r4;
- `l.jal` + `l.jr r9` (two jumps, with flush/delay slots);
- saving the caller-saved registers;
- the loss of optimisation across the call (fields cannot stay in registers, no scheduling or merging).

This overhead is comparable to the useful work of a short multiply/add. Inlining removes it. The price is larger code (I$ pressure). *(L1 pipeline, L2/L3 ABI)*

**(c) 3 pt.** Layout: sign is bit 31, mantissa is bits 30..7 (bit 30 = ½, 24 bits), exponent is bits 6..0, excess-124.

Exponent: Ea+Eb−248 true, so the stored exponent is Ea+Eb−124. The mantissa product lies in [¼,1). In the version below, the product is taken scaled by 2³², so bit 31 is set when the product is ≥ ½ (this matches the hint).
```c
myFloat myMult(myFloat a, myFloat b) {
  uint32_t ma = a & 0x7FFFFF80, mb = b & 0x7FFFFF80;
  if (ma == 0 || mb == 0) return 0;
  uint32_t s = (a ^ b) & 0x80000000;
  int32_t  e = (int32_t)(a & 0x7F) + (int32_t)(b & 0x7F) - 124 - 1; /* assume m<1/2 */
  uint32_t m = (uint32_t)(((uint64_t)ma * mb) >> 30);   /* product * 2^32 */
  if (m & 0x80000000) { m >>= 1; e++; }                  /* normalise */
  return s | (m & 0x7FFFFF80) | ((uint32_t)e & 0x7F);
}
```
Equivalent: shift right by 31, then `if(!(m&0x40000000)){m<<=1;e--;}`, starting from e = Ea+Eb−124. *(L3, PW2 myflpt)*

## Q3 Hot spots (5)

**(a) 1 pt.**
- f3 = 71 392 / 8 = **8 924** cycles.
- f2 = 0.98 · 865 312 = **848 006** cycles (848 005.76).

**(b) 2 pt.** New runtime = 12 365 + 848 006 + 8 924 + 1 123 = **870 418** cycles. Check: 950 192 − 62 468 − 17 306 gives the same.
S = 950 192 / 870 418 = **1.092** (about 9 %). Speed-up is old/new for the whole program (Amdahl: f3 was only 7.5 %). Do not add per-function factors. *(L4)*

**(c) 2 pt.** Two reasons:
(1) The smaller or faster f3 touches fewer lines, so it evicts less of f2's code and data from I$/D$, and f2 gets fewer conflict misses.
(2) The rewrite moves the code layout, so f2's addresses map to different cache sets and no longer alias with f3 or each other.

Other accepted reasons: less bus occupation by f3, so f2 stalls less; f3 leaves the data f2 needs in the cache. *(L4, L7)*

## Q4 Back-of-envelope (11)

**(a) 3 pt. 57 cycles.**

Working: the ISR has 25 instructions, including the `l.addi` in the `l.rfe` delay slot. 23 of them take 1 cycle (stack in the SPM, D$ hits). The 2 sensor accesses (`l.sw 4(r2)`, `l.lwz 8(r2)`) take 15 cycles each. That gives 23 + 30 = 53.
- Add 1 load-use stall: `l.lwz r2,0(r3)` is directly followed by `l.slli r5,r2,2`. No other load is used in the next instruction.
- Add 3 cycles from IRQ to ISR.
- Total: 3 + 53 + 1 = **57**.

Assumptions and alternatives:
- Without the load-use stall: 56.
- If `l.rfe` also costs a pipeline flush: 58.
- If "15 cycles" means 15 extra cycles per access: 59.

*(L1 pipeline, L8 IRQ/ISR latency)*

**(b) 2 pt. ≈ 47.3 kHz.** Each sample costs ISR + main work = 57 + 1000 = 1057 cycles, so f_max = 50·10⁶ / 1057 = **47 304 Hz**. Faster than this, main never catches up and samples are lost or overwritten. *(L8)*

**(c) 1 pt. 4 lines.** The ISR is 25 · 4 = 100 B, from 0xC8 to 0x12B. It touches the 32-B lines at 0xC0, 0xE0, 0x100 and 0x120. *(L7)*

**(d) 2 pt. 23 cycles.** A 32-B line over a 16-bit bus needs 16 transfers:
- RAS at 0, CAS at 3, data D0..D15 at cycles 6..21, PRC at 22;
- 3 + 3 + 16 + 1 = **23**;
- if PRC is not counted (CPU restarts after the last word): 22.

The controller packs 2 × 16 bit into one 32-bit bus word at 0 cost. *(L5 SDRAM)*

**(e) 3 pt.** In the worst case, all 4 ISR lines miss (4 · 23 = **+92** for the ISR). On return, main reloads the 4 lines the ISR evicted (**+92** for main), so each sample costs +184 cycles.
- New period: 1057 + 184 = 1241 cycles, so f_max = 50·10⁶ / 1241 ≈ **40.3 kHz** (40 290 Hz).
- With the 22-cycle line fill: +176, so 1233 cycles and 40.6 kHz.

*(L5, L7)*

## Differences vs cheat sheet

No numerical disagreement. All red "2023 EXAM" values match: Q1a, Q2a formats, Q3 8 924 / 848 006 / 1.09, Q4 57 / 47.3 kHz / 4 / 23 / +184 → 40.3 kHz. Minor notes:
- The Q2c code in the cheat sheet normalises the other way round (shift right by 31, then shift left if bit 30 = 0). It is equivalent. The version above follows the exam hint ("normalise if bit 31 = 1").
- For Q1b, the cheat sheet gives the cache/DMA view under §2. The exam's term "data-coherence" is the L1 pipeline example (fixed by forwarding). Mention both.
