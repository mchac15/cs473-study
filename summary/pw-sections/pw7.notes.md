# PW7 section notes (Coroutines and multitasking)

## Points of interest
1. **Subroutine vs coroutine, and the four vocabulary pairs** (concurrency/parallelism, cooperative/preemptive, thread/coroutine, stackful/stackless). PW7 §2, L6 p.9.
2. **What a context switch must save, and why the ABI decides it.** Cooperative switch = function call: at most the callee-saved set (r1, r2, r9, r10, even r14–r30; L2 p.9), with SP kept outside the stack. Preemptive = exception: all 31 registers + EPCR/ESR (L6 p.10). Interactive 32-register map with cooperative/preemptive toggle.
3. **The switch as an SP swap, register by register.** Stepper: l.jal sets r9, push context on own stack, park SP, load other SP, pop, `l.jr r9`. Example addresses, to scale in words. r10 left out on purpose (Q4).
4. **One stack per task from one region.** Paused-task state = stack contents + one saved SP; stacks grow down; overflow silently corrupts the neighbour (no MMU, L6 p.9). Interactive to-scale slider (example sizes: 4 × 1 KiB).
5. **Task manager mechanics.** Init order, loop, spawn/yield/wait, the three handler hooks (on_wait, can_resume, loop), semaphore/UART/tick as waiting conditions. Cooperative latency = longest non-yielding stretch. Interactive toy timeline (C yields vs never yields), latencies computed by the JS sim.
6. **Two cores.** Check-then-act races on the shared `taskman` singleton, critical sections, atomic RMW for locks, never wait while holding the lock, "works without locks" is not proof.
7. **Question map** (Q1–Q11 → concept + file + guiding question, no answers).

## Sources cited
- PW7 §1, §2, §3 (incl. Part 2.1, Part 2.2). The handout has no figures (checked visually, pp. 5–6).
- L2 p.8 (caller/callee-saved definitions, r9 set by hardware), L2 p.9 (full OR1K register table, r10 = thread-local storage, callee-saved).
- L6 p.9 (exception vectors: tick timer "task scheduler request", page faults not implemented), L6 p.10 (function call vs exception, "store all the 31 registers on stack?").
- Lectures do not cover locks/atomics (all "lock" hits in L1–L9 are "clock"/"block"). The lock box is labelled general knowledge.

## Overlap with existing summary
- **#ch10, whole chapter "10 · Coroutines, a task manager, and two cores"**: PW7 has no lecture, so ch10 is essentially PW7 content and #pw7 supersedes most of it. Recommendation: **shorten ch10 to a lead + link to #pw7**, but keep its two interactive sims that #pw7 does not duplicate (see below), or move them into #pw7.
  - "Four pairs of words" (`<b>Concurrency vs parallelism.</b>` …): duplicated by #pw7 §1 table → **remove** (or shorten to a link).
  - "What a switch must save" + `.one` "A cooperative context switch is a function call that returns on a different stack" → **remove**, superseded by #pw7 §2 (adds register map and L2/L6 citations).
  - "Run it: resume and yield on two stacks" (`#coroSim`): overlaps #pw7 §3 stepper (mine is register-level with SP values; ch10's is at frame level with printed output). → **remove** (or keep only if the merger wants a "console output" view; not both).
  - "From coroutines to a task manager" (`.tm` boxes, semaphore paragraph, "Why cooperative is easy on one core") → **remove**, superseded by #pw7 §5.
  - "Two cores run the same loop on the same data" paragraph and lock paragraph → **shorten to a link to #pw7** (§6). Keep the race sim below.
  - "Run it: two cores, one counter" (`#raceSim`, `#raceScn`) → **keep** (#pw7 §6 links to #ch10 for it; if ch10 is removed, move it into #pw7 and fix that link).
  - "Run it: a cooperative loop with waiting tasks" (`#schSim`) → overlaps #pw7 timeline (different view: per-pass resumes vs time). → **remove** or keep one; recommend keeping #pw7's timeline (to scale, shows latency).
  - "PW7 question map" table → **remove**, superseded by #pw7 §7 (same spirit, adds concept column).
- **#ch2 register table** ("The compiler's view: registers and the calling convention"): **keep** (lecture content); #pw7 §2 builds on it. Consistent with L2 p.9.
- **#ch6 "Exceptions: vectors, classes, and how they differ from a call"**: **keep**; #pw7 §2 cites the same L6 p.10 rule.
- **Quiz** item `'A cooperative coroutine switch must save at least'` (script ~line 2292): **keep**, consistent.
- **Hero SVG block** "SSRAM 8 KB · 0xE0000000 · locks · ch. 10": if ch10 is shortened, point it to `#pw7`.
- Possibly wrong / unverifiable in the old text:
  - ch10 tag "PW7 (graded, due 22 Dec)": the handout gives no due date (only "three-week assignment", last change 24/11/2025). Unverifiable from repo sources.
  - ch10: "The or1300 offers `l.cas` (compare-and-swap) on memory; the locks live in the shared, uncached SSRAM at 0xE0000000": not in the PW7 handout or any lecture; claimed to come from locks.c, which is not in the repo. Unverifiable; I deliberately did not repeat it.
  - ch10: "like the 30-register save in crt0's exception handler" vs L6 p.10 "31 registers": not necessarily contradictory (crt0 may treat r1 specially), but unverifiable here.
  - ch10: "PW7's `f()` yields while called from `test_fn`": refers to code not in the repo; unverifiable.
  - ch10: "the handler's `on_wait` may say 'no need to wait'": interprets the handout's ambiguous return-value sentence (see open questions).

## Assumptions/inferences
- Context frame drawn as 12 words = callee-saved set minus r1 (ABI upper bound). The real `coro.s` set is not known (Q5); labelled in the page.
- Stack layout (fixed-size stacks side by side, task i+1 above task i, 1 KiB each) is an example; real region/stack sizes and layout are in taskman.c (inferred from PW7 §3 "large memory region", "array of pointers to stacks").
- "Never wait while holding TASKMAN_LOCK" deadlock argument inferred from PW7 §3 (handlers run inside critical sections) plus assumption the lock is non-recursive.
- Lock needs an atomic RMW and coherent (uncached/shared) memory: general knowledge, labelled.
- Timeline numbers come from a toy JS simulation (A period 6, B bytes at 3, 4, 11, 17, C 12 units, round-robin, no switch overhead), not from measurements.

## Open questions for the student
1. PW7 `on_wait`: the handout says "If it returns 0, yield is complete, and the main loop keeps iterating". In your code, does 0 mean "the task really suspends" and non-zero "continue immediately", or the reverse?
2. Which registers does `coro.s` actually save (and does it touch SR)? Needed to replace the 12-word ABI bound with the real frame size.
3. What is the task stack size and the size of the taskman stack region in your `taskman.c`/`taskman.h`?
4. Does `locks.c` really use `l.cas` on SSRAM at 0xE0000000 (as the old ch10 claims)? Do the two cores have private data caches?
5. Is the PW7 due date 22 Dec (ch10 tag)?
