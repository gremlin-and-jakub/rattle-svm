# Lean route: first trial on our own small Lean file

2026-12-18. Not lean-svm: a Lean 4.35.0 copy of the spike spec, core Lean only
(`native/lean-route/SbpfLean/Spec.lean`), translated with the Rattle checkout's translator by
`native/lean-route/translate.sh WORK` (it follows `run.sh`'s `grh` path with our own roots).

## Result

- `lake build`: OK. `arith_returns` (one example) proved in Lean by `rfl`.
- Translation: 295 drafts, no failures, 0.1 s.
- Check (`check.py`, both kernels via `antt-core --kernel both`): **PASSED**, 298 of 298 declarations,
  1.4 s on a warm machine.
- `Sbpf.interpret` and `Sbpf.arith_returns` **rest on the axiom `Prim.Axiom.lem`** (excluded middle),
  per the verdict in `WORK/statements`. The translator's encoding of `Prop` is classical, so even
  computational definitions with `if` on decidable propositions pick it up.

## How the types come out

| Lean | After translation |
|---|---|
| `Nat` | `Prim.Native.Nat.ℕ` (AnTT's native naturals; the same type Rattle clauses use) |
| `Bool` | std's `Bool` |
| `List α` | `ml.Init.Prelude.List` (a translated type, not std's `List`) |
| `Option α` | `ml.Init.Prelude.Option` |
| structures (`Region`, `Outcome`) | translated records |

## What this means for a Rattle contract

1. A crate that uses translated definitions must list `Prim.Axiom.lem` in `axioms`, and so must every
   crate that depends on it. That is a `P` ledger entry (needs the owner), unless it can be avoided.
2. Rattle clauses see a `Vec`/slice as std's `List`. A contract against the translated spec needs a
   conversion from std `List` to `ml.Init.Prelude.List` (and back for results) plus lemmas relating
   `getD`, `set`, `take`, `drop`, `length` on the two; or proofs that work on translated lists directly.
3. Whether the translated library can be mounted into a crate's logic (`rattle_logic`) is untested
   until the bootstrap finishes.

Still to do: the same for the specification, lean-svm-jit's `LeanSvmJit/Sbpf.lean` and
`LeanSvmJit/SbpfSem.lean` (Lean 4.36.0, one minor release past the translator's 4.35.0).
(This trial was planned against the Asymmetric Research model's `Alu.lean` under an earlier brief;
that model is now an oracle only and is not translated.)

## The specification itself (2026-12-18)

lean-svm-jit at `ec0f91e`, `LeanSvmJit/Sbpf.lean` and `LeanSvmJit/SbpfSem.lean`, copied unchanged into a
Lean 4.35.0 project in an ignored work folder (`native/lean-route/work/spec`):

- **They compile unchanged under Lean 4.35.0** (the upstream toolchain is 4.36.0), in about 12 s.
- `native/lean-route/translate-any.sh PROJECT MODULE WORK ROOT...` (the same `grh` path, with the project,
  module and roots as arguments) with roots `runFuel`, `stepInsn`, `defaultSyscallHandler`,
  `verifyProgram`, `parseElf`, `decodeAt`, `evalAlu64` in `LeanSvmJit.Sbpf`:
  translation failures by kind `{}`; check **PASSED, 2338 of 2338 declarations**, both kernels,
  0 refused, about 17 s end to end.
- Every root except `defaultSyscallHandler` rests on two axioms: `Prim.Axiom.lem` (excluded middle) and
  `ml.Base.Choice.eps` (a choice operator). `defaultSyscallHandler` rests on `lem` only.
- The verdicts report "items that took an answer from native code" (1254 for `runFuel`). What that
  means for trust is not yet understood; read `antt/mathlib/TRUST.md` and `DETAILS.md` on it before a
  contract relies on these definitions.

Open, in order: what the native-code answers are; whether `eps` can be avoided or must be a `P` entry;
how `UInt64` and `ByteArray` appear (`ml.Init.Prelude.UInt64` is a translated type); whether the
translated library mounts into a Rattle crate once the bootstrap is done.
