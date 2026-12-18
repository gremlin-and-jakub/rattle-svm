# The spike theorem: what it will say

Draft, before the proof. Changes to it are recorded here with the reason.

## Fuel and compute units

The translated spec has two limits:

- `runFuel prog sys n st` runs at most `n` steps. At `n = 0` it returns `halt outOfCompute st`.
- `stepInsn` halts with `outOfCompute` when `st.cu ≤ 0` and otherwise, for every instruction it
  executes, charges one unit before running it.

Fuel running out and compute units running out give **the same exit code**, so a theorem stated with
too little fuel would report a false "out of compute". The spike's theorem is therefore stated with
fuel `toNat cu + 1`, together with a lemma that every larger fuel gives the same outcome:

- *Fuel lemma.* For a program of covered opcodes and a state with `cu = c`, `runFuel prog sys n st` is the
  same for every `n ≥ toNat c + 1`. Reason: each step that continues lowers `cu` by exactly one, and at
  `cu ≤ 0` the next step halts, so the run halts by its own rules within `toNat c + 1` steps.

This rests on each covered instruction charging exactly one unit. Calls, syscalls and anything that
changes `cu` otherwise are outside the spike and need the argument again.

## Statement (shape)

For every sBPF program whose instructions are all in the covered set (`add64`, `sub64`, `mov64` immediate
and register, `ja`, `jeq`, `jne`, `ldxdw`, `stxdw`, `exit`), every initial register file and memory, and
every compute budget: the outcome (exit code, `r0`, remaining compute units, registers and memory) the
executable produces equals the image of what the translated `runFuel` returns with fuel `toNat cu + 1`.

Preconditions, exclusions, observable outputs: to be filled in as the contract is written. No
precondition may exclude an input the specification gives an answer for, except programs using
opcodes outside the covered set, which the spike rejects before running.

## Implementation checklist for the existing statement

This is still a draft. [Board cards P0-03 through P0-06](../board/README.md) collect evidence for it. Keep this statement intact while refining its representation. Report every unproved link.

- Identify the exact v3 program representation, 14 primary bytes, alternative decoding questions, verifier and mapping from raw bytes. A proof starting with decoded instructions leaves admission open.
- Account for every defined initial state, including signed CU, registers, memory, PC and any frames. Prove representation coverage or document the gap. Preserve failure states, unused registers and memory outside a write.
- Separate termination and permitted host aborts from normal return. Specify what the caller observes through the complete input/output path. Record PC and frame projections if part of that interface.
- Show per-theorem assumptions alongside crate allowances. Keep T1 and the original Lean and Firedancer comparisons explicit. No precondition, exclusion or target has been added by this checklist.
