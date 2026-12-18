# The translated specification

`spec/translated/` is lean-svm-jit's sBPF semantics (`LeanSvmJit/Sbpf.lean`, `SbpfSem.lean`, at the
commit in `PINS`) translated into AnTT, with the parts of Lean's core library it uses. It is produced
by `spec/translate.sh`, never edited by hand. `spec/translate.sh --verify` rebuilds it from the pins
and compares; the translation is deterministic.

| Folder | What it is | Licence |
|---|---|---|
| `src/LeanSvmJit/` | the specification, translated | Apache-2.0 (lean-svm-jit) |
| `src/Init/` | the parts of Lean 4 v4.35.0's core library it uses, translated | Apache-2.0 (Lean 4) |
| `src/Base/` | the translator's base library, copied unchanged from the Rattle checkout | Apache-2.0 (Rattle) |

Roots translated: `runFuel`, `stepInsn`, `defaultSyscallHandler`, `verifyProgram`, `parseElf`,
`decodeAt`, `evalAlu64` (all in `LeanSvmJit.Sbpf`), and everything they need.

## What was found (2026-12-18, Rattle `3237c14`, lean-svm-jit `ec0f91e`)

- lean-svm-jit pins Lean 4.36.0; the translator reads Lean 4.35.0. The two spec files compile
  unchanged under 4.35.0, so the script builds them with that.
- Translation: no failures. Check: 2338 of 2338 declarations accepted by both of AnTT's kernels.
- Axioms: `Prim.Axiom.lem` and `ml.Base.Choice.eps` (plus `Prim.Axiom.ac` behind `eps`). Lean's own
  `#print axioms` shows the spec uses `propext`, `Classical.choice` and `Quot.sound`; `eps` is how the
  translation renders `Classical.choice`. These are inherited from the specification.
- Types: `UInt64` is `record { to_bit_vec : BitVec 64 }`, `BitVec w` is `record { to_fin : Fin (2^w) }`,
  `Fin n` is `record { val : ℕ; is_lt : val < n }`; `ByteArray` is `record { data' : Array UInt8 }`.
  A Rattle `u64` corresponds to `x.to_bit_vec.to_fin.val`. Lemmas binding the two live in
  `native/binding/`.

Nothing proves the translation means what the Lean original means (ledger row T1).
