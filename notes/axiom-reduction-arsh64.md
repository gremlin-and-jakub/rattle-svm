# Why `eval_alu64` reaches inherited choice

Source audit at rattle-svm `a94f7a9ca2a8ea8a921086b98f0f3eab69098be6`. Active Rattle pin: `3237c1496bb7566637d2bacf51c67d8c984d4e56`. Ticket: `axiom-reduction`. This is a source result, not a fresh proof-check or ratchet result.

## Finding

The generated `eval_alu64` names `arsh64` in its arithmetic-right-shift arm. `arsh64` needs only a Boolean comparison: whether the high-bit mask produces a nonzero word. It calls `bne` with `to_linear_preorder_package.to_preorder_package.to_b_eq` projected from the *full* UInt64 linear-order package. The declaration therefore names that package even though the shift uses neither minimum nor maximum.

The explicit source references lead from `inst_linear_order_package_u_int64` to `LinearOrderPackage-of_le`. The package factory supplies both a lawful-minimum and a lawful-maximum instance, and both declarations call `prop_decidable`. In the translation, `prop_decidable` uses `Classical-choice`, which is implemented with `eps.pick`. This accounts for a wider declaration closure than the Boolean comparison needs. It also explains why specializing the operation argument in a theorem that still names `eval_alu64` need not make the checker report the same dependencies as standalone word arithmetic.

| Link | Generated file under `spec/translated/src/` |
| --- | --- |
| `eval_alu64` names `arsh64`; `arsh64` passes the full package projection to `bne` | `LeanSvmJit/SbpfSem.antt` lines 257–287 |
| `bne` negates its supplied `BEq` result | `Init/Core.antt` lines 371–372 |
| `inst_linear_order_package_u_int64` calls `LinearOrderPackage-of_le` | `Init/Data/UInt/Package.antt` lines 108–117 |
| The factory builds both min and max law instances | `Init/Data/Order/PackageFactories.antt` lines 150–168 |
| Both law constructors use `prop_decidable` | `Init/Data/Order/Lemmas.antt` lines 434–446 and 508–521 |
| `prop_decidable` uses `Classical-choice`, which names `eps` | `Init/Classical.antt` lines 50–54; `Base/Primitives.antt` lines 265–267; `Base/Choice.antt` line 23 |

## Reproduce and verify

The companion `trace_antt_refs.py` reads generated source and prints a shortest path for each immediate reference that can reach the target. Run `python3 -B trace_antt_refs.py <checkout>/spec/translated/src`. Re-run with `--start ml.Init.Data.Order.PackageFactories.LinearOrderPackage-of_le` to see the two law-instance routes. Three Python unit tests passed: ignored comments and unused imports, module qualification, and termination and shortest-path choice with a cycle. This scanner recognizes explicit names in the generated source subset. It does not model binding scope, inferred dependencies, unfolding, or proof checking. A missing route is inconclusive. The links above were also checked against the declarations directly.

When the pinned AnTT command-line build is available, run the clean binding check, then compare `antt print --standalone FILE NAME` output for these declarations. Run from the named project so its mounts resolve:

| Project | `FILE` | `NAME` |
| --- | --- | --- |
| `spec/translated` | `src/LeanSvmJit/SbpfSem.antt` | `eval_alu64`, `arsh64` (separate prints) |
| `spec/translated` | `src/Init/Prelude.antt` | `inst_decidable_eq_u_int64` (direct equality comparator control) |
| `native/binding` | `src/Alu.antt` | `add64-some` |
| `native/binding` | `src/Word.antt` | `val-of_nat` (word-only control) |

The project's binding README records `lem, eps` for `add64-some` and `lem` for `val-of_nat`. Those are existing results, not reruns. Locally, building the pinned checker from source with its required Rust nightly passed dependency resolution and produced `antt-core`, but timed build slices did not complete the separate `antt` executable needed for these prints. The official checker and score were not run.

## Smallest next experiment

In a scratch module, express the high-bit test with the existing direct UInt64 decidable equality instance, then negate it. First compare the axiom closure of that test with the package-based one. Separately prove the Boolean result agrees for all input words; do not count a smaller dependency list as equivalence. Only then test whether the same change in the Lean source and a fresh translation actually remove `eps` from the `arsh64` and `eval_alu64` closures. That experiment would need a separate review before any change to the protected translation, and must preserve every theorem statement. The source audit alone neither removes a dependency nor closes the ticket.
