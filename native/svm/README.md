# native/svm: the Rattle crate

rattle-svm's Rattle code, contracts and proofs, as a Bazel module outside Rattle's own (the layout of
Rattle's `tests/outside`). Phase 0. Nothing here is a referee result.

## Layout

| Path | What it is |
|---|---|
| `MODULE.bazel` | uses Rattle at `../../vendor/rattle/rattle`, the active pin |
| `logic/ml/` | `spec/translated` laid out for Bazel: `src` links to `../../../../spec/translated/src`, the project file mounts std and native by their Bazel folders |
| `logic/binding/` | `native/binding` laid out the same way: `src` links to `../../../binding/src` |
| `BUILD.bazel` | `svm_logic` mounts `ml` and `Binding` for the clauses; crate `svm` |
| `src/lib.rt` | the code and its contracts |
| `specs/Lean.antt` | plain names for translated definitions a clause cannot spell (aliases only) |
| `proofs/` | the answers to the goals the default tactic leaves |

## Commands

```
cd native/svm
bazel run //:svm.dev        # trial: open goals, seconds; no verdict
bazel build //:svm          # checks every proof; exit 0 is the result
```

Use `tools/run-logged.sh` from the repository root to keep the exit status of a long build.

## What is proved

### `add64` (src/lib.rt)

```rattle
#[total]
pub fn add64(dst: u64, src: u64) -> u64
    ensures {
        (v : Version) (imm : LeanBool) →
            eval_alu64 v lean.alu_add imm (lean.u64 dst) (lean.u64 src)
                ≡ lean.some (lean.u64 result)
    }
{
    dst.wrapping_add(src)
}
```

In plain language: for every sBPF version and both operand forms, the translated specification's
`evalAlu64` on add, given the operands as Lean `UInt64`s (`UInt64.ofNat`), returns `some` of this
function's result. Every pair of `u64` operands is covered, including wraparound. `#[total]`: it
terminates and does not panic. `eval_alu64`, `Version` and `Bool` are the translation's own
(`ml.LeanSvmJit.SbpfSem`, `ml.LeanSvmJit.Sbpf`, `ml.Base.Data`).

Proof: `wrapping_add`'s contract gives `(dst + src) % 2^64`; `Binding.Word.add64-word` turns that
into the specification's statement.

Axioms: the crate may use `lem`, `ac`, `eps` (ledger T2–T4). The lemma the proof rests on,
`add64-word`, reaches `lem` and `eps` (`antt print --standalone`). The build lists axioms only for a
binary's verdict, and this is a library, so the crate-level list is not yet reported by Rattle.

Limits: a library theorem, not an executable claim. No binary calls `add64` yet, so no verdict, no
I/O claim and no artifact digest of an executable exist for it (board P0-06).

### Negative controls

| Change, contract kept | Result |
|---|---|
| body `dst.saturating_add(src)`, proof kept | refused: the proof names `wrapping_add`, which the body no longer calls (a shallow failure) |
| body `dst.saturating_add(src)`, hand proof removed | the default tactic leaves the `returns` goal open; build fails |
| — | `Binding.Controls.add64-not-saturating`: at dst = 2^64 - 1, src = 1 the specification returns `some 0`, so saturating addition violates the contract (checked) |

Controls ran as temporary local edits, never committed.
