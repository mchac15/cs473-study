# Practice exam 01: full course, solutions and rubric

**Hidden from the student until grading.** Total 109 points:
- Part A: 46 MCQs × 1 pt
- Part B: 30 pts in the sample-exam format
- Part C: 33 pts of open questions

## Part A: MCQ key

| Q | Key | Why (source) |
|---|---|---|
| A1 | b | Delay-slotting: the compiler fills the slot after a branch with useful work, or with l.nop when it finds none (L1, flushing/delay slotting). |
| A2 | b | Consistence = the newest value is in flight and arrives with time. Coherence = a newer copy sits elsewhere and stays there (L1 definitions). |
| A3 | c | The shared-bus conflict between fetch and memory stage is solved by stalling part of the pipeline (L1 "Von Neumann problem"). |
| A4 | d | short = 2 B: 0xC0000002 + 5·2 = 0xC000000C (L2 pointer table). |
| A5 | a | Big-endian: 0x1000=0A, 0x1001=0B, **0x1002=0C**, 0x1003=0D (L2). |
| A6 | c | An int needs bits 1..0 = 0, and 0x26 has bits 1..0 = 10. The other options are aligned for their type (L2). |
| A7 | a | Per the L2 table, r3, r11 and r13 are caller-saved and r14 is callee-saved, so only r14 must be saved. |
| A8 | d | Q4.28 × Q2.30 = Q6.58. To get 28 fraction bits, shift right by 58 − 28 = **30** (L3). |
| A9 | c | 42.25 needs 6 magnitude bits (32 ≤ 42.25 < 64) plus the sign, so m = 7: **Q7.25**. Q6.26 tops out at 32. |
| A10 | a | R = 11111 → 0xF800. G = 11111**0** → 0x07C0 (bit 0 of green stays 0). B = 0x1F. Sum: **0xFFDF** (L3). |
| A11 | d | Only the last digit of the operands differed, so 1 significant digit is meaningful: loss of significance (L3). |
| A12 | a | Programming only clears bits: 0xB6 AND 0x5D = 1011 0110 AND 0101 1101 = 0001 0100 = **0x14** (L5 flash). |
| A13 | d | 1 / (0.6 + 0.4/4) = 1/0.7 = **1.43×** (L4). |
| A14 | b | From 2 KiB upward the fixed-point loop fits, so a bigger I$ gains nothing (L4 p. "Adding a bigger instruction-cache will not increase performance"). The 17.3 KiB is the whole binary, not the hot loop. |
| A15 | c | On an I$ miss the fetch stage inserts l.nop instead of stalling, so those cycles need their own mask (PW3 §2.2). |
| A16 | d | memdist N: one SDRAM clock cycle = N CPU clock cycles (PW3 §2.3). |
| A17 | b | A refresh has no CAS step (L5 refresh: "the CAS is not used"). |
| A18 | c | L7 model: 7 cycles for the first 2 B, then 1 per beat. 32 B / 2 B = 16 beats: 7 + 15 = **22**. |
| A19 | a | The stem now says 0x0F → 0xF0, which sets 0-bits, so the sector must be erased (30 ms) and its 16 pages rewritten (16 × 0.7 = 11.2 ms): **≈ 41.2 ms**. 30.7 ms forgets that the rest of the sector was erased too. Rule: no erase needed when new & old == new, in which case ≈ 0.7 ms (L5). *v1 of the stem gave no values; the student's 0.7 ms was accepted.* |
| A20 | d | OTPROM: fuses, can't be changed (L5: MAC address, encryption keys). |
| A21 | a | Programs use Y = 0. Alignment error is vector 0x…28 (L6 table). |
| A22 | b | l.xor sits in the delay slot of l.jal and executes before main's first instruction (L6 crt0, L1 delay slot). |
| A23 | d | An exception can hit anywhere. The interrupted code made no call, so its live caller-saved registers were never saved (L6 function vs exception). |
| A24 | c | For l.sys, EPCR = the next instruction, so l.sys is at EPCR − 4 = 0x264, and the number is in its low 16 bits (PW3 §2.5 tasks 3–4). |
| A25 | a | A strong definition overrides the `__weak` one at link time. No duplicate-symbol error, and the vector points to yours (PW3 §2.5 tasks 5–6). |
| A26 | c | 8 KB / 32 B = 256 lines. Offset 5 bits, index 8 bits, tag 19 bits. Write-through means no dirty bit: 256 × (19 + 1) = 5 120 bit = **640 B** (L7 method). |
| A27 | b | Sets = 4096 / (32·4) = 32. Same set every 32 × 32 B = **1 KB** (L7). |
| A28 | d | L7: "In case of a cache-miss, the cache-line is loaded as usual (forcing a cache-hit)". The write then updates both cache and memory. |
| A29 | c | LRU with 5 lines cycling through a 4-way set always evicts the line needed next: **0 %**. |
| A30 | d | 4 + 5 = 9 B, padded to a multiple of 4 (alignment of uint32_t): **12**. Packed: **9** (PW4 Q2). |
| A31 | c | 256 × 8 B = 2 KB = 64 lines of 32 B, each missing once: **64** (PW4 Q5 reasoning). |
| A32 | a | Row stride 1024 B = 32 sets × 32 B, so every matrix[i][j] for a fixed j maps to the **same set** (PW4 Task 3). |
| A33 | b | burst_size = value + 1 words: 15 → **16 words** (L8). |
| A34 | b | On-chip buses OR the outputs together (no tri-state), so an idle unit must drive 0 (L8). |
| A35 | b | The source auto-increments and the destination (TX register) stays constant: memory block → single address (L8 DMA modes). |
| A36 | a | 50 MHz / 625 = **80 kHz** (L8 ISR latency / repetition rate). |
| A37 | d | The VGA fetches each line in one burst of 256 words. A CPU bus access arriving during a burst waits for its end (PW5 §1.2, §2.4). |
| A38 | d | 512 px × 2 B = 1024 B = **256** words. Size is in 32-bit words (PW6 §2.3). |
| A39 | a | Single buffer: 100 × (4 + 4) = 800. Ping-pong: 4 (first compute) + 99 × 4 (overlapped) + 4 (last DMA) = **404** (L9). |
| A40 | c | A `#define` in main.c is visible only in main.c, so other .c files compile without it (PW6 §2.1). |
| A41 | b | With a write-allocate D$, each write miss first fetches a line that is then fully overwritten. DMA from the SPM avoids that traffic (PW6 §2.3–2.4). |
| A42 | c | Instruction-side double buffering needs relocatable code and relative branches only (L9). |
| A43 | a | A cooperative switch is entered by a call, so only the callee-saved state is needed: r1 (SP), r2, r9 (link), r10, even r14–r30 (L2 table). |
| A44 | d | Stackful = own stack, so it can yield from a nested call (PW7 Q1). Stackless coroutines also keep their locals, in their frame. |
| A45 | b | One core interleaves tasks: concurrent, not parallel (PW7 Q1). |
| A46 | b | Check-then-act race: the read and the write must sit in one critical section (PW7 Q10–11). `volatile` does not make two accesses atomic. |

## Part B: sample-exam format (30 pts)

### B1 Theory (7)
- **(a) 1 pt.** The peripheral sees **0xCDAB0000**. The CPU is big-endian and the device little-endian, so without `swap_u32` the four bytes arrive reversed (L2).
  - 1 pt for the value. 0 if the reasoning is missing.
- **(b) 2 pts.** Consistence: the newest version of a datum is in flight and hasn't reached its destination yet. It resolves with time (L1).
  - Single-CPU example: a store still in the pipeline (between the E and M stages) while a later instruction reads the old memory value. Or a write to a device still travelling on the bus while the CPU polls a status bit that depends on it.
  - 1 pt for the definition (the time aspect), 1 pt for a valid example.
- **(c) 2 pts.** Write-through updates the cache and memory on every write hit, so memory is always current: slower, but no stale copy. Write-back updates only the cache line and marks it dirty, and memory is updated when the line is evicted (L7).
  - Problem case: the DMA reads the frame buffer from SDRAM while newer pixels are still dirty in a write-back D$. The DMA then sends stale data (a coherence problem). Fix: flush the D$ first, or use write-through or uncached memory.
  - 1 pt for the policies, 1 pt for naming write-back and explaining why.
- **(d) 2 pts.** Any two cases where the instruction side and the data side both need the single shared bus at the same time, so one waits:
  - an I$ miss at the same time as a D$ miss;
  - an I$ miss during an uncached I/O access (e.g. 0x5000_0000), or the reverse;
  - a D$ write-back of a dirty line while the I$ refills;
  - the caches disabled.

  Also valid for the figure: the DMA holds the bus (e.g. a long burst) while the I$ misses or the D$ misses, so the CPU side waits for the arbiter. An SPM access does **not** count: it is a private 1-cycle path that never touches the bus.
  - 1 pt each, only with the waiting path and the reason named.

### B2 Number formats (7)
- **(a) 2 pts.**
  - x: |x| < 2 needs 1 integer bit + sign, so **Q2.30**.
  - w: +1.0 must be representable. Q1.31 tops out at 1 − 2⁻³¹, and 0x80000000 is −1.0, so +1.0 would wrap to −1. Hence **Q2.30** too.
  - 1 pt each. Q1.31 for w earns 0 unless the student says that +1.0 is excluded.
- **(b) 2 pts.**
  - Product: Q2.30 × Q2.30 = **Q4.60** in 64 bits.
  - Bound: |yr| ≤ |xr·wr| + |xi·wi| < 2 + 2 = 4, which needs 2 integer bits + sign: **Q3.29**.
  - The difference of two Q4.60 values is still Q4.60 and cannot overflow (Q4 covers ±8). Shift right by 60 − 29 = **31**.
  - Why subtract first: shifting each product before subtracting truncates twice and loses the low bits of both, while one shift of the exact difference truncates once. That is the "maximum precision" requirement.
  - 1 pt for the format with its bound and the shift, 1 pt for the subtract-first argument.
- **(c) 3 pts.**
```c
int32_t cmul_re(int32_t xr, int32_t xi, int32_t wr, int32_t wi) {
  /* xr, xi, wr, wi: Q2.30 */
  int64_t a = (int64_t)xr * wr;   /* Q4.60 */
  int64_t b = (int64_t)xi * wi;   /* Q4.60 */
  int64_t d = a - b;              /* Q4.60, |d| < 4 */
  d += (int64_t)1 << 30;          /* + half an LSB of Q3.29: round to nearest */
  return (int32_t)(d >> 31);      /* Q3.29 */
}
```
  - 1 pt for widening to int64 **before** multiplying (casting the product afterwards is wrong).
  - 1 pt for subtracting at full precision.
  - 1 pt for the rounding constant 2³⁰ plus the shift by 31.
  - Rounding near the top of the range cannot overflow, since |d| < 4.

### B3 Hot spots (5)
Profile: main 2 000, read_sensor 118 000, filter 612 000, draw_screen 260 000. Runtime 1 000 000.
- **(a) 1 pt.** filter / runtime = 612 000 / 1 000 000 = **61.2 %**.
  - Trap: the functions sum to 992 000. Dividing by the sum (61.7 %) loses the point unless the student says why.
- **(b) 2 pts.**
  - filter / 6 = **102 000**. draw_screen gains +40 000.
  - New runtime = 1 000 000 − 612 000 + 102 000 + 40 000 = **530 000**. Speed-up = 1 000 000 / 530 000 = **1.89×**.
  - The 8 000 unattributed cycles stay. Forgetting the side effect gives 2.04× and loses 1 pt.
  - 1 pt for the new total, 1 pt for the ratio.
- **(c) 2 pts.** Two of:
  - The accelerator's DMA competes for the shared bus, so draw_screen's frame-buffer writes and cache refills wait for the arbiter.
  - SDRAM row conflicts: the DMA opens other rows, so draw's accesses pay extra precharge/activate cycles.
  - Coherence: the accelerator's output buffer must be flushed or bypass the cache, which adds misses or flush cost.
  - The new driver code or buffers evict draw_screen's lines from the I$ or D$.
  - 1 pt each, and only if it is tied to the stated change.

### B4 Back of the envelope (11)
- **(a) 3 pts.** The listing has 18 instructions including the delay slot after `l.rfe`, which does execute.
  - 17 instructions × 1 = 17.
  - The PIO load costs 12 instead of 1.
  - `l.lwz r4,4(r5)` is followed by `l.addi r4,r4,1`, a load-use stall: +1.
  - IRQ entry: +4.
  - Total: **4 + 17 + 12 + 1 = 34 cycles**.
  - 1 pt for the instruction count with the delay slot, 1 pt for the PIO cost, 1 pt for the stall plus entry.
- **(b) 2 pts.** 34 + 966 = **1 000 cycles per event**, so 40 MHz / 1 000 = **40 kHz**.
- **(c) 1 pt.** Code from 0x1FC to 0x243 (18 × 4 = 72 B). 16-B lines start at 0x1F0, 0x200, 0x210, 0x220, 0x230, 0x240: **6 lines** (⌈72/16⌉ = 5 is wrong, because the code starts mid-line).
  - Sets = 1 KB / (16 B × 2 ways) = 32, and set = (addr >> 4) mod 32: **31, 0, 1, 2, 3, 4**.
  - Full point only with both the count and the sets.
- **(d) 2 pts.** A 16-B line on a 16-bit bus = 8 beats. Bursts are at most 4 beats, so **2 bursts**.
  - From the waveform a 4-beat burst occupies cycles 0–8 = 9 cycles, and the next one can only start after PRC: 2 × 9 = **18 cycles**.
  - 1 pt for "2 bursts of 4", 1 pt for 18.
- **(e) 3 pts.** In each of the 6 sets, the two main-loop lines are MRU, so the ISR line evicts the LRU main line: **6 ISR misses**. After the return, the main loop misses on each evicted line, and that refill evicts the now-LRU ISR line, so the situation repeats every event: **6 more misses**.
  - 12 × 18 = **+216 cycles**, so 1 000 + 216 = 1 216 cycles per event.
  - 50 000 events/s × 1 216 = **60.8 MHz** minimum.
  - 1 pt for the 12 misses, 1 pt for 216 / 1 216, 1 pt for the inverse step to the clock.

## Part C: open questions (33)
- **C1 (3).** BIOS tasks (L6):
  - set up the clocking;
  - install basic exception handlers (crt0 vectors + `_except`);
  - initialise the needed I/O (UART, flash controller);
  - check for firmware and the bypass/update option, then copy or jump to it, in trusted or untrusted mode.

  Stack in SPM: right after reset the SDRAM may be absent or its controller not yet initialised. Only on-chip RAM is guaranteed, so r1 = end of SPM (0xC0001FFC).
  - 2 pts for any two tasks, 1 pt for the SPM reason.
- **C2 (3).** DRAM read (L5):
  1. precharge the bit line to Vcc/2;
  2. RAS activates the word line;
  3. the sense amplifier detects the swing and latches the whole row;
  4. CAS selects the word;
  5. restore (rewrite);
  6. deactivate.

  Destructive because sharing the cell's charge with the bit line destroys it, hence the restore. Refresh is needed because the capacitors leak even without accesses. Refresh = RAS + sense + restore, without CAS.
  - 1 pt for the steps, 1 pt for "destructive", 1 pt for refresh.
- **C3 (3).** L9 sequence:
  1. DMA in the first block and wait (blocking);
  2. start the DMA of block 2 and compute on block 1;
  3. after computing, check that the DMA is done, swap buffers and start the next DMA;
  4. repeat;
  5. compute the last block without starting a DMA.

  Gain ≈ min(C, T) per block. Little gain when compute ≫ transfer (the PW6 software version, 529 → 527 M) or transfer ≫ compute. Best when C ≈ T.
  - 2 pts for the sequence, 1 pt for when it pays.
- **C4 (2).** Limitations (L4):
  - Software (any two): data sets that never trigger some code; corner-case data that hammers one function; profiling on a different target, where compilers optimise differently; function pointers confusing the tool.
  - Hardware (one): another architecture misses the dynamic behaviour; an incorrectly modelled VP; IP cores only available as worst/typical/best-case models.
- **C5 (3).** node_t (PW4 Task 1): the node is 64 B, id is at 0x00 and next at 0x38. With 32-B lines, id and next sit in different lines, so each visited node costs **2 misses**. Nodes are visited in random order, so nothing is reused.

  Fix: reorder to {id, next, prev, data[52]}, with the hot fields in the first 8 B, giving about 1 miss per node (the measured 42 → 27). Keep 64-B alignment so a node never straddles lines.
  - 1 pt for the cause, 1 pt for the fix, 1 pt for the expected effect.
- **C6 (3).** Compiler levels (software Mandelbrot, cycles / size):
  - -O0 2 487 M / 38.5 kB
  - -O1 523 M / 27.0 kB
  - -O2 536 M / 27.5 kB
  - -O3 536 M / 29.1 kB
  - -Os 529 M / 25.1 kB

  Observations:
  - -O0 is about 4.75× slower and the largest: no register allocation, every variable goes through the stack.
  - From -O1 up, the difference is within about 2–3 %.
  - More aggressive levels (-O2/-O3) grow the code without gaining. The hot loop is fixed-point integer code with little left to optimise, and bigger code means more I$ pressure.
  - -Os is the best trade-off.

  1 pt per justified observation, up to 3.
- **C7 (2).** Bursts of 256 / 64 / 16 words: 6.59 / 7.02 / 7.26 M cycles. Smaller bursts mean more transactions per line, and each one pays bus arbitration (possibly behind a 256-word VGA burst) plus SDRAM row setup (RAS/CAS/precharge). Same bytes, more overhead.
- **C8 (3).** A cooperative switch happens at a call the task chose (yield). By the ABI the caller already saved its live caller-saved registers, so the switch saves only the callee-saved registers plus the return address (r9) on the current stack. It stores the SP, loads the other coroutine's SP, restores its registers and returns: "a call that returns on another stack".

  Preemptive switching enters through an interrupt at an arbitrary instruction, so all registers plus EPCR/ESR must be saved.
  - 1 pt for why caller-saved can be skipped, 1 pt for the mechanism, 1 pt for the preemptive difference.
- **C9 (2).** Semaphore with count = 1:
  - core A reads 1, core B reads 1;
  - A writes 0 and enters, B writes 0 and enters;
  - two holders.

  Fix: TASKMAN_LOCK before the read and TASKMAN_RELEASE after the write, so the test and the update form one atomic step.
- **C10 (2).**
  - Polling: simple, with no ISR latency. But the CPU burns cycles and energy re-reading "busy", and polling less often loses performance or data.
  - IRQ: the CPU does useful work meanwhile. But it pays interrupt + ISR latency, and if IRQs arrive faster than the ISR runs they are missed, or the CPU only handles IRQs (L8).
  - 1 pt per side.
- **C11 (3).** Custom float add, same sign:
```c
uint32_t myAdd(uint32_t a, uint32_t b) {   /* same sign, non-zero */
  uint32_t ea = (a >> 24) & 0x7F, eb = (b >> 24) & 0x7F;
  uint32_t ma = a & 0xFFFFFF,     mb = b & 0xFFFFFF;
  if (ea < eb) { uint32_t t = ea; ea = eb; eb = t; t = ma; ma = mb; mb = t; }
  uint32_t d = ea - eb;
  mb = (d > 23) ? 0 : mb >> d;          /* align the smaller operand */
  uint32_t m = ma + mb;                 /* < 2^25 */
  if (m & 0x1000000) { m >>= 1; ea++; } /* renormalise once */
  return (a & 0x80000000) | (ea << 24) | m;
}
```
  - 1 pt for field extraction.
  - 1 pt for aligning to the larger exponent.
  - 1 pt for the single renormalisation and repacking (the bias needs no correction for an add).
- **C12 (2).** A call costs:
  - moving arguments into r3/r4;
  - `l.jal` and `l.jr r9`, each with a delay slot or pipeline penalty;
  - saving the caller-saved registers that are live across the call;
  - the compiler can't optimise across the call: no keeping values in registers, no scheduling.

  In a loop that runs millions of times, this overhead is the same size as the work itself. Cost: bigger code, so more I$ pressure (L1, L2, PW2).
  - 1 pt for the overhead, 1 pt for the cost.
- **C13 (2).**
  - SPM: small, no tags, single-cycle and deterministic (hardware +), but the programmer must place and move data with the DMA and it takes address space (software −).
  - Cache: transparent to software (software +), but tags and FSM cost area, and thrashing and coherence problems can make it slower than no cache (L7).
  - Use the SPM for known hot data: the stack, buffers for DMA ping-pong, write-only output such as frame-buffer lines (PW6), and data sets that thrash the D$.
