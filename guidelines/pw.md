# pw.md — practical works

`pw/` contains only the handouts (PW2, PW3, PW4, PW6, PW7). There is **no code**
and no measurement data. The exam includes hands-on PW questions (reading code,
interpreting measurements), so PWs matter.

## What you can assume

The handouts describe the tasks, the provided hardware/software, and often the
expected outcome in detail. You may infer from them:
- what was implemented and with which mechanism (e.g. which DMA mode, which cache config);
- the expected direction of a result (faster/slower, more/fewer misses) when the
  handout states or clearly implies it;
- the code structure the handout prescribes.

Mark such inferences: "(inferred from PW4 §2)".

## When to ask the student

Ask in chat, and do not guess, when the answer depends on:
- the student's **actual numbers** (cycle counts, miss rates, run times);
- a **design choice** the handout leaves open;
- what the provided code **actually contained** when the handout only sketches it;
- anything where a wrong assumption would end up in the summary/cheat sheet.

Ask one compact, specific question, e.g.
"PW6: did your DMA version use double buffering, and what speed-up did you measure vs PIO?"

## Recording answers

Append confirmed answers to `pw/notes.md` (committed, create it if missing) so
nobody asks twice:

```
## PW6
- DMA transfer used double buffering: yes (student, 2026-12-11)
- Measured speed-up DMA vs PIO: ~3.1x (student, 2026-12-11)
```

Check `pw/notes.md` **before** asking. Pending questions are collected in
`pw/open-questions.md`. Ask from there when the student has time, and move each answer
to `pw/notes.md`.
