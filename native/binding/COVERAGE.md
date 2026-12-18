# P0-05 coverage: one-step equivalence for the v3 spike subset

Research output on a research-preview checker (Rattle/AnTT at the pinned commit). "Checked" below means the AnTT checker admitted the declaration from clean (`antt check --no-cache src` in `native/binding`). It does not mean production assurance.

## The two theorems

**Decoder** (`Binding.Decode.dec-ok`). Let pc's 8 bytes lie inside the program text, and let the model decoder `Binding.Model.mdecode` accept them as instruction `ins`. Then the spec's `decodeAt v3 text pc` returns exactly `ok (enc ins)`. `mdecode` reads the opcode, register byte, 16-bit offset and 32-bit immediate (`rawop`, `rawr`, `rawo`, `rawi`). Those are the bytes `readRawWord` reads, little-endian (`Binding.Decode.rrw`).

**Decoded execution** (`Binding.OneStep.step-ok`). Take a v3 program whose instruction table encodes the model program `P` (`Encodes`: `num_slots = plen P`, and every slot below holds `enc` of P's instruction with in-range fields, `WF`). Take a spec state related to a model state (`StateRel`: 11 registers, pc, cu bits, no call frames, and four regions with base, writable flag, length and every byte). Then one spec `stepInsn` and one model `mstep` give related outcomes. Both continue with related states, or both halt with the same exit code and related states.

The two are kept separate on purpose. `dec-ok` speaks about raw bytes and `decodeAt`; `step-ok` speaks about `stepInsn` on an already decoded table. They meet at `enc`. Joining them to `verifyProgram` (the `insns` array it builds) is not done here: see "Open" below.

## Encodings

| byte | form | decoder (computes by refl) | execution | spec shape |
|---|---|---|---|---|
| 0x07 | add64 dst, imm | `dec-07`, `allq` | `StepRel.addi-ok` | `Step.addi-spec` |
| 0x0f | add64 dst, src | `dec-0f`, `allq` | `StepRel.addr-ok` | `Step.addr-spec` |
| 0x17 | sub64 dst, imm | `dec-17`, `allq` | `StepRel.subi-ok` | `Step.subi-spec` |
| 0x1f | sub64 dst, src | `dec-1f`, `allq` | `StepRel.subr-ok` | `Step.subr-spec` |
| 0xb7 | mov64 dst, imm | `dec-b7`, `allq` | `StepRel.movi-ok` | `Step.movi-spec` |
| 0xbf | mov64 dst, src | `dec-bf`, `allq` | `StepRel.movr-ok` | `Step.movr-spec` |
| 0x05 | ja off | `dec-05`, `allq` | `StepRel.ja-ok` | `Step.ja-spec` |
| 0x15 | jeq dst, imm, off | `dec-15`, `allq` | `StepRel.jeqi-ok` | `Step.jeqi-spec` |
| 0x1d | jeq dst, src, off | `dec-1d`, `allq` | `StepRel.jeqr-ok` | `Step.jeqr-spec` |
| 0x55 | jne dst, imm, off | `dec-55`, `allq` | `StepRel.jnei-ok` | `Step.jnei-spec` |
| 0x5d | jne dst, src, off | `dec-5d`, `allq` | `StepRel.jner-ok` | `Step.jner-spec` |
| 0x79 | ldxdw dst, [src+off] | `dec-79`, `allq` | `MemStep.ldx-ok` | `Step.ldx-spec` |
| 0x7b | stxdw [dst+off], src | `dec-7b`, `allq` | `MemStep.stx-ok` | `Step.stx-spec` |
| 0x95 | exit | `dec-95`, `allq` | `OneStep.exit-ok` | `Step.exit-spec` |
| 0x9d | exit (second encoding, tracked) | `dec-9d`, `allq` | `OneStep.exit-ok` | `Step.exit-spec` |

`OneStep.exec-ok` dispatches all 14 model forms; `0x95` and `0x9d` build the same model instruction.

## Precedence and failures (in `step-ok`, in the spec's order)

| case | spec | model | theorem |
|---|---|---|---|
| cu bits = 0 | halt outOfCompute, state unchanged | same | `OneStep.case-zero` |
| cu bits ≥ 2^63 (signed cu < 0) | halt outOfCompute, state unchanged | same | `OneStep.case-neg` |
| cu > 0, pc ≥ num_slots | halt executionOverrun, state unchanged | same | `OneStep.case-over` |
| cu > 0, pc < num_slots | charge one unit, run the slot | same | `OneStep.case-run` |
| ldxdw, no region fits | halt accessViolation, charged state | same | `MemStep.ldx-gen` (last clause) |
| stxdw, first fit read-only | halt accessViolation, charged state | same | `MemStep.stx-gen` |
| stxdw, nothing fits among stack, input, heap | halt accessViolation, charged state (rodata is never written) | same | `MemStep.stx-gen` |
| exit, no frames | halt ok, charged state | same | `OneStep.exit-ok` |

Branches: a taken conditional jump and `ja` go to `jumpTargetPc pc off`. That is `jt`: `pc + 1 + off` as a signed 16-bit offset, clamped at 0 like `Int.toNat` (`Ints.jump-val`). A branch that is not taken goes to pc + 1. Immediates are sign-extended from 32 bits (`Ints.sext32-val`) and memory offsets from 16 bits (`Ints.sext16-val`). Wrapping is mod 2^64 throughout.

Memory: a load reads the first of stack, input, heap, rodata whose 8 bytes fit (`Mem.fits-off` relates the model's `fits` to the spec's `offsetOf`). A store writes exactly those 8 bytes, little-endian, into the first of stack, input, heap that fits, keeping every other byte (`Wr8.wr8-out`, `Wr8.wr8-in`, `State.rel-store`).

## What happens to every unsupported input

- **Opcode outside the 15**: `mdecode` returns none. The model and the implementation built from it refuse the program, so no claim is made about it. The spec's decoder accepts some of these (for example `0x04`, alu32 add, which is a negative control below). That is a coverage gap, not a disagreement.
- **`0x18` (lddw, two slots)**: refused (not in the table).
- **Register nibble above 10 in a used field**: `WF` fails, so `step-ok` does not apply. The spec's static verifier (`checkInsnStatic`) also rejects it. Fields a form does not use (for example dst of `ja`) are unconstrained, as in the spec.
- **Writes to r10 under v3**: the spec's verifier rejects them, since `manualStackFrameBump v3 = false`. `step-ok` covers them anyway: `WF` asks only for registers below 11, so the execution theorem is stronger than needed here. Whether the implementation rejects exactly the programs the spec's verifier rejects is program-level and not covered here.
- **Jump to a target outside the program**: the spec's verifier rejects it. At run time both sides would halt with executionOverrun at the next step (`case-over`). A negative target clamps to 0 on both sides.
- **Exit with a saved frame** (review 7854862837): with positive cu the spec *continues*, popping the frame and setting pc to `return_pc`. `OneStep.exit-frame-cont` checks that it is a `cont` outcome, so a model that halts on every exit would be wrong there. This branch is a precise gap: `step-ok` does not cover it, because `StateRel` requires zero frames (`OneStep.rel-no-frames`). The reachable case is narrower. `step-ok`'s continuing outcomes are related again, so they have zero frames, and none of the 14 forms pushes one. So from an initial state with empty frames the branch never arises. Lifting that to all runs is P0-06 (induction over `step-ok`). Calls and syscalls are outside the subset.
- **invalidCallTarget, an in-range slot with no instruction** (review 7855012797): with positive cu the spec halts `invalid_call_target` on the *uncharged* state (`OneStep.invalid-slot`). It is unreachable under `Encodes`: `OneStep.encodes-some` shows every slot below `num_slots` holds an instruction. `Model.slot`'s default (exit) is read only at pc < plen P, where `Encodes` fixes the instruction, so it is never used. At pc ≥ `num_slots` the overrun comes first. `Encodes` is the one shared program relation: equal slot counts, and for every in-range pc a `WF` model instruction whose encoding is the actual lookup. Deriving it from `verifyProgram` (admission) is the open gap below.
- **Version other than v3**: `step-ok` requires `prog.version = v3`, and `dec-ok` is stated for v3.

## Dependency audit (`antt print --standalone`, from clean, at the tested commit)

136 public declarations in Model, Step, Ints, Jcc, StepRel, Mem, Wr8, MemStep, OneStep and Decode:

- 37 reach no axiom
- 41 reach `Prim.Axiom.lem` only
- 58 reach `lem` and `ml.Base.Choice.eps`. Every one of these states something about `step_insn`, `eval_jcc64` or `decode_at`, or about their copies `step-body` and `dec-body`. Those spec definitions reach `eps` themselves, so `eps` enters through the specification. This is allowance T4. No proof of ours adds it.
- none reaches `Prim.Axiom.ac`

No hole, admitted or skipped proof, postulate or trusted annotation was used. No new ledger entry was needed.

## Negative controls (`python3 -B tools/negative-controls.py`)

Each of the 12 controls makes one wrong change on a temporary copy. The checker must refuse the named declaration (`--no-cache`):

| control | refused |
|---|---|
| 0x07 decodes to sub | `dec-07` |
| table maps 0x9d to ja | `allq` |
| table accepts 0x04 (alu32 add) as add64 | `allq` |
| add64 leaves pc unchanged | `addi-ok` |
| add64 imm not sign-extended | `addi-ok` |
| jne branches on equality | `jnei-ok` |
| out of compute only at cu = 0 | `case-neg` |
| load tries input before stack | `ldx-ok` |
| store ignores the writable flag | `stx-ok` |
| 8-byte write puts byte 7 at offset 6 | `wr8-in7` |
| exit with a saved frame halts | `exit-frame-cont` |
| in-range missing slot charges cu | `invalid-slot` |

## Open (not claimed by P0-05)

- `verifyProgram v3 text entry = ok prog` implies `Encodes prog P` for the P the implementation decodes. This needs the verifier's static checks and the slot array it builds.
- Iteration and fuel stability (`runFuel`), the observables and the executable: P0-06.
- The Rattle implementation of `mstep` and `mdecode`, with contracts stated against these models.
