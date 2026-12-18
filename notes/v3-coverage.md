# v3 coverage census and comparison plan (P0-02)

Static source inventory, reproduced on the rig 2026-12-19 at Firedancer `1cebc9c` (the pin). No VM,
verifier or proof was run for these counts.

## The official v3 population at the pin: empty for the spike

`test_vm_instr.c` runs one v3 file: `src/flamenco/vm/instr_test/v3/jump.instr` (lines 650–661). It is
the only file under `instr_test/v3`.

`tools/phase0/coverage_v3.py` on that file (SHA-256 `37535de2…`): exit 3, `NO_DIRECT_COVERAGE`.

| | |
|---|---|
| rows | 126 |
| distinct primary bytes | 22, all JMP32 (`0x?6`, `0x?e`) |
| labels | 39 ok, 40 err, 47 vfy |
| rows whose primary byte is one of the 14 spike encodings | **0** |
| including the alternative exit `0x9d` | 0 |

An independent recount with `grep` gives the same 126 rows, 22 bytes and 0 matches.

**Eligible population for the spike in the pinned v3 file: 0 cases.** No pass is recorded for it.
The original target (step 9: the `instr_test` vectors that use only covered opcodes) stands unchanged.

## What the runner observes

Per case: the status (ok, err, vfy; `vfyub` exists as a label) and, only when both sides end ok,
registers r0–r10 (the struct holds 12). Every case starts with 100 compute units. Compute units
remaining and memory are not compared. A comparison through this runner can therefore never cover
CU or memory, whatever the population.

## Context only, not a substitute population

| File set | Rows | Rows whose primary byte is a spike byte |
|---|---|---|
| `instr_test/v0/*.instr` (6 files) | 1,254 | 102 (int_math 44, jump 32, load 12, opcode 14) |
| `instr_test/v2/*.instr` (6 files) | 1,447 | 105 (int_math 47, jump 32, load 12, opcode 14) |

These are other versions. In v2, `0x79`/`0x7b` are not ldxdw/stxdw (v2 moves the memory classes),
and v2's immediate sub is reversed. Using any of them for a v3 claim would change the target, which
needs the owner's decision.

The scoreboard's `instr_test` suite is these same Firedancer files (`fixtures/README.md`,
`referee/targets.tsv`). Its reference count, 2,827, equals the rows of the 13 files the runner selects:
1,254 (v0) + 1,447 (v2) + 126 (v3). (An earlier version of this note wrongly called it the
test-vectors repository; corrected 2026-12-19.) So the whole official population is census-complete:
under the v3 scope in AGENTS.md, 0 of its 2,827 rows are eligible. Under a reading that allowed other
versions, 102 v0 rows and 105 v2 rows have a spike byte as primary instruction; whether any of
those may stand in for v3 is the owner's decision, and v2's memory bytes mean different instructions.

## Separate comparisons (planned, each under its own name)

1. `spike-v3-generated-v1`: v3 programs built from the 14 encodings, from a fixed seed and generator
   version, with exact bytes stored locally. Each encoding as the instruction under test; branch
   taken/untaken; negative and boundary operands; CU 0, 1, exact and surplus (ENGINE.md §6.2); one
   in-bounds and one out-of-bounds 8-byte access per region; a self-loop bounded by CU.
2. Observers, each with its exposed fields recorded: the original Lean lean-svm-jit (outcome, r0, all
   registers, CU, memory), Firedancer through a v3 adapter (status and registers only, as above),
   and the Rattle interpreter once it exists. The translated spec is not used as an independent
   observer: it is the thing being proved against.
3. A held-out set, chosen and frozen before the interpreter is written, kept out of development.
4. Every exclusion by case ID; unavailable fields reported as unavailable, never as equal.
