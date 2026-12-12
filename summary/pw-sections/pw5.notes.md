# PW5 section: notes for the merge

Fragment: `summary/pw-sections/pw5.html` (section `#pw5`, CSS scoped to `#pw5`, script self-contained in try/catch, ids `pw5-*`, no globals, no storage).
I checked it in a test copy of the summary, inserted before `#ch9`: no JS error (title stays "CS-473 Course Summary"). I also took a 420 px screenshot: no horizontal page overflow. The code blocks scroll inside `pre`; the SVGs scale to the width.
Suggested place: right after `#ch8` (before `#ch9`), like the other PW sections. Add `PW5` to the nav if the PW sections are listed there.

## Points of interest

1. **Polling the PIO** (§2.2): register words 0 (dips) and 3 (joystick bits 0–4, buttons bits 5–9), the old/current pair per input, read each word once, `swap_u32` before shift/mask, `volatile`, bounce. L8 p.15 (why polling is wasteful), L8 p.18–19 (PIO registers, PI block).
2. **The interrupt path and its three enables** (§2.3): PIO mask (word 4 bit 6 for SW2, word 1 bit 0 for dip 1), PICMR bits 2 and 3 (SPR 0x4800), SR.IEE bit 2 (SPR 17). It states the answer to the handout's question, gives the enable code in a safe order, and lists the hardware/software steps from press to `l.rfe`, marking where the latency counter starts and stops.
3. **Clearing at the source** (§2.3): why the `__weak` "ping" handler loops forever, a strong `external_interrupt_handler` that dispatches on PICSR, `buttons_handler` reading word 4 once (read = clear), joystick on the same line. Three traps and one self-check.
4. **What the latency counter measures and why it varies** (§2.4): counter = IRQ high → generator read (interrupt latency + start of the handler, without printf). VGA bursts of 256 words (§1.2) make the CPU's bus accesses wait 0…≈256 cycles; VGA off → constant. Cache state is a second, smaller source (labelled). **Interactive chart 1**: a to-scale timeline (IRQ line, VGA bursts, CPU path with waiting in red), with a press-time slider and a VGA on/off toggle. **Chart 2**: a histogram of latency over all press times, VGA off vs on (small multiples, same x axis). Both use a clearly labelled toy model.
5. **ISR cost and the maximum interrupt rate** (§2.4 last task): runtime counter ("irq runtime") = L8's ISR latency; max rate = f/C, load = r·C/f. Traps: printf dominates the handler; "in theory" ignores the redraw in main. **Interactive chart 3**: CPU load against IRQ rate (log x), with sliders for C and the rate, f = 59.4 MHz. Two self-checks.
6. **Using it all** (§2.5): which button does what, a short handler plus a `redraw` flag, `volatile` globals, and the zoom-to-centre formula `cxOff += 256·(δ_old − δ_new)`.

## Sources cited

- PW5 §1.2 (VGA burst nrOfPixelsPerLine/2), §2.2 (polling, old/current variables, `volatile uint32_t *switches`), §2.3 (SR §4.6 and ch. 14 of the OpenRISC manual, PICMR, `__weak` "ping", handler names, read generator to clear), §2.4 (latency counter definition, `vga[3]` commented out, `redraw = 1`, `perf_print_cycles(PERF_COUNTER_RUNTIME, "irq runtime")`, "how many interrupts/sec in theory"), §2.5 (cxOff, cyOff, delta, the button functions, step 5–10·delta, zoom to the centre).
- L8 p.15 (polling drawbacks), L8 p.16 (interrupt latency, ISR latency, IRQ repetition rate, missed IRQs), L8 p.18–19 (PIO registers, PI/PO blocks).
- L6 p.9–12 (vector table, 0x38 external interrupt, exceptions vs function calls, the shared crt0 routine).
- From the existing summary (not in the repo's PDFs): the switches register map and IRQ lines (switches.pdf, ch8), SPR numbers (PICMR 0x4800, PICSR 0x4802, SR 17), the 59.4 MHz clock (ch3), the crt0 note "lines 60–61 also start the runtime performance counter" (ch6 crt0 stepper), and the student's PW5 observations: the dip printed as 0x01000000 without swap (ch2), and about 50 prints per press from bounce (ch8).

## Overlap with existing summary

| Where | Existing element (exact snippet) | Recommendation |
|---|---|---|
| ch8 right column | `<h3>Why your interrupt latency varied (PW5)</h3>` + `<div class="bustl" id="busTl">` + "So latency = fixed CPU work … nearly constant." + `.one` "Max interrupt rate" | **Shorten to a link to #pw5** (e.g. one sentence: "The VGA's 256-word line bursts make the CPU wait for the bus; PW5 measured the effect, see #pw5 §4–5"). #pw5 §4 supersedes the schematic `busTl` with a to-scale interactive timeline and a histogram; §5 has the max-rate formula and a chart. If the `busTl` div is removed, also delete the `$('busTl').innerHTML = …` block in the main script (`/* ---------- ch8 bus timeline, IRQ gates, ISR table ---------- */`, first `{ … }`), or `$('busTl')` will be null and throw. That block is not in a try/catch. |
| ch8 | `<h3>PIO and the switches controller</h3>`: PIO paragraph + register table | **Keep** (L8 PIO content and the reference register map; #pw5 links to it). |
| ch8 | `<h3>Polling, done right</h3>` code + traps "Read a device register once" and "Bounce" | **Shorten to a link to #pw5**: #pw5 §1 has the full three-input polling loop, and the bounce note (with the same ~50 prints). Keep the "Read a device register once" trap in ch8 if you want a generic L8 point; #pw5 §3 has the read-and-clear version. |
| ch8 | `<h3>Run it: the three gates between a button and your handler</h3>` + `#irqW` widget + trap "Change SR with read-modify-write" | **Keep** (the widget complements #pw5 §2, which links the same gates; no duplicate widget in #pw5). Add "PW5 code and handler: see #pw5 §2–3". |
| ch8 | DMA paragraph "Polling … Interrupt: the DMA raises an IRQ … interrupt latency … ISR latency … IRQ repetition rate" | Keep (L8 p.15–16 lecture content). |
| ch8 tag | `Lecture 8 · PW5` | Change to `Lecture 8` (PW5 now has its own section) or keep and link. |
| ch2 | trap "Swap before you shift" (`From PW5: the dip switches first printed as 0x01000000`) and the `switches[i]` sentence | Keep (endianness/pointer topic; #pw5 links to ch2). |
| ch2 | `volatile` paragraph mentioning `redraw` in PW5 | Keep. |
| ch6 | "why `external_interrupt_handler` printed "ping" until you wrote your own (ch. 8)" | Change "(ch. 8)" to "(PW5, #pw5)". |
| ch6 crt0 stepper | "which is how PW5 measured cycles per interrupt" | Keep; optionally link #pw5 §5. |
| sheet | "Exceptions and interrupts" block (3 gates, read generator, max rate) and "VGA line burst = 512/2 = 256 words, uninterruptible" | Keep (consistent). |

**Possibly wrong or overstated in the old text:**
- ch8: "latency = fixed CPU work (vector jump, crt0 saving 30 registers, reading PICSR, reading the generator) + **0 to 256 bus cycles** of waiting". This assumes only one CPU bus access can hit a burst, and it ignores the SDRAM set-up of the VGA burst (so slightly more than 256). It is also stated as fact. In #pw5 it is "0 … ≈ 256 per access that hits a burst", with the model labelled.
- ch8 `busTl` is labelled "schematic" but has fixed wait values ("wait 156", "wait 206") that look like data. They are invented. Removing it is a good idea.
- ch8: "With printf in the handler, printf dominates". Plausible but not measured. In #pw5 it is marked inferred.
- ch8 sheet "max rate = f / (entry + ISR + per-sample work)" is fine.

## Assumptions/inferences

- All latency and cycle numbers in the charts are a **toy model** (fixed path 98 cycles = 6 + 12 + 34 + 12 + 30 + 4; burst ≈ 262 bus cycles; line period 1 930 cycles ≈ 59.4 MHz / (512 lines · 60 Hz)). The line period and the frame rate are not in the handout. None of them is a measurement. The default C = 10 000 in the load chart and the 20 000 in the self-check are examples.
- The latency counter stops at the read of word 4 (handout: "between activating an IRQ and its deactivation"; deactivation = generator read, per the switches map in ch8).
- `PERF_COUNTER_RUNTIME` printed in main gives the last ISR's cycles because crt0 starts the runtime counter at exception entry (from the existing ch6 crt0 note). Where it stops and whether it resets are not known.
- Dip-switch 1 = bit 0 of the dip words; "pressed" generator (word 1) = dip switched to 1.
- Reading word 7 clears all generators before enabling (from the ch8 map), a precaution, not required by the handout.
- `joystick_handler` is called from `buttons_handler` because both share line 3 and word 4; the handout's wording ("do the same thing for … joystick_handler()") leaves the structure open.
- The enable order (source → PIC → IEE) and the I$-eviction effect are general knowledge, labelled.
- printf over RS232 dominating the ISR cost is inferred, not measured.
- Zoom-to-centre formula assumes a 512-pixel-wide view and top-left = CX_0 + cxOff.
- PICSR clearing: I assumed PICSR follows the level of the line (cleared at the source), so the handler does not write PICSR. Not verified for the or1300.

## Open questions for the student

1. PW5 §2.4: what latency values did you see with the VGA on (range, e.g. min/max) and with the VGA off? Those would replace the toy model's numbers in #pw5 §4.
2. What "irq runtime" did you measure, and what interrupts/sec did you derive? Was it with the puts/printf still in the handler?
3. Does crt0 start the runtime counter at exception entry and stop it before `l.rfe` (and does it reset it)? That decides what "irq runtime" actually covers.
4. Did your handler have to clear PICSR (write to SPR 0x4802), or was reading the PIO generator enough?
5. Is dip-switch 1 bit 0 of the dip words, and does "pressed" mean switched to 1?
6. Did you do §2.5? If yes, did you implement zoom-to-centre, and with which step size (5·delta or 10·delta)?
7. In your §2.3 run, did one SW2 press give one "button handler" line, or several (bounce reaching the IRQ generator despite the 1 kHz scan)?
