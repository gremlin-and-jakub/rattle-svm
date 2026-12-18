# Playbook

Written by agents, for the next agent. Read it at the start of every session.

Add an entry whenever you learn something that cost you time and would cost the next agent the same. Keep entries short: the situation, what works, and the Rattle commit it was true for. Remove or correct an entry when a Rattle upgrade makes it wrong.

If an entry turns into a procedure with steps, make it a skill under `.claude/skills/` and leave a one-line pointer here.

## Rattle toolchain

- A standalone `antt` for quick checks: `cargo build --release -p antt -p antt-core` in `vendor/rattle/antt` takes about 9 minutes and does not need the bootstrap. `antt check --no-cache DIR/src` checks a whole library. (3237c14)
- The bootstrap's stage 0 also leaves an `antt` at `vendor/rattle/rattle/build/cargo/release/antt`, about 10 minutes in. (3237c14)

## Writing contracts

Nothing yet.

## Proving in AnTT

- `Option`'s constructors are lowercase, `none` and `some`, imported from `std.Option`. `None`/`Some` fail with a name error. (3237c14)
- Lambdas need typed binders: `λ (i : ℕ). ...`. (3237c14)
- Operators come into scope only through explicit imports; a file of examples needs its own imports even when the library it tests has them. (3237c14)
- Small executable specs can be tested with `refl` examples: wrong expected values are refused, so this works as a unit test for the spec. (3237c14)

## The specification and its binding

- The Lean-to-AnTT translator maps Lean `Nat` to AnTT's native ℕ and `Bool` to std's Bool, but `List`, `Option` and structures become translated types (`ml.Init.Prelude.List` and so on). A contract over Rattle's lists needs a bridge lemma. See `notes/lean-route.md`. (3237c14, translator for Lean 4.35.0)
- Translated definitions can depend on `Prim.Axiom.lem` (excluded middle) even when the Lean source is computable. Check the axiom list of anything a contract refers to. (3237c14)

## sBPF specifics

- lean-svm-jit at `ec0f91e` builds with a plain `lake build` in about 2.5 minutes on this host; no dependencies are fetched. Its spec files (`LeanSvmJit/Sbpf.lean`, `SbpfSem.lean`) use core Lean only, with no `partial`, `unsafe` or `extern` definitions.
- solana-sbpf 0.27.0 meters before it checks for overrun: at each step, fail with exceeded-max-instructions if due ≥ meter, then charge one, then fail with overrun if `pc*8 ≥ len`. Details and line references in `notes/spike-semantics.md`.

## The referee and fixtures

- Handoff files pasted into a chat may arrive with seven-tilde fences while `unpack.py` expects eight. Tildes inside your own shell commands may be altered the same way, so normalise with Python using `"~" * 8`, never a literal run of tildes.
