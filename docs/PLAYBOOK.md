# Playbook

Written by agents, for the next agent. Read it at the start of every session.

Add an entry whenever you learn something that cost you time and would cost the next agent the same. Keep entries short: the situation, what works, and the Rattle commit it was true for. Remove or correct an entry when a Rattle upgrade makes it wrong.

If an entry turns into a procedure with steps, make it a skill under `.claude/skills/` and leave a one-line pointer here.

## Rattle toolchain

- A standalone `antt` for quick checks: `cargo build --release -p antt -p antt-core` in `vendor/rattle/antt` takes about 9 minutes and does not need the bootstrap. `antt check --no-cache DIR/src` checks a whole library. (3237c14)
- The bootstrap's stage 0 also leaves an `antt` at `vendor/rattle/rattle/build/cargo/release/antt`, about 10 minutes in. (3237c14)

## Writing contracts

- Name the translated definition and observable output before writing the proof. Start with the [add64 bindings](../native/binding/README.md). Separate the pure function, its actual caller and the executable input/output claim. Record every remaining abort or host assumption.
- Preserve the reviewed contract while checking a deliberately wrong local implementation. Confirm the failure is a proof failure for the intended reason. See [the engineering guide](ENGINE.md) for the first control and what to record.

- A crate outside Rattle's Bazel module works as in `rattle/tests/outside`. To mount a translated AnTT library, give it a second project file whose mounts use Bazel's layout folders (`std` at `../../antt/lib` from a package two deep) and link its `src/`; `native/svm/logic/`. (3237c14)
- Don't name a `rattle_logic` target after a folder in the same package: Bazel refuses output paths where one is a prefix of the other (`logic` against `logic/ml/ml.checked`). (3237c14)
- A clause can't spell a translated name that mixes words and symbols (`UInt64-of_nat`): import it `as` a plain name. A constructor (`Option-some-con`) can't be renamed in an import at all: define an `abbrev` alias in the crate's `specs/` and use that. Keep aliases free of content. (3237c14)
- On a `u64`, `known.wrapping_add.ensures.value` is the plain equation `result ≡ (self + other) % 2 ^ 64`; the `$at usize_bits` wrapper matters only for `usize`. (3237c14)
- Multi-line clause text must start on the line below `ensures {`. (3237c14)
- A failing control can fail for the wrong reason: replacing the body broke the proof's reference to a callee, not the contract. Also run the control with the hand proof removed, and prove the specific counterexample (`Binding.Controls`). (3237c14)

## Proving in AnTT

- `Option`'s constructors are lowercase, `none` and `some`, imported from `std.Option`. `None`/`Some` fail with a name error. (3237c14)
- Lambdas need typed binders: `λ (i : ℕ). ...`. (3237c14)
- Operators come into scope only through explicit imports; a file of examples needs its own imports even when the library it tests has them. (3237c14)
- Small executable specs can be tested with `refl` examples: wrong expected values are refused, so this works as a unit test for the spec. (3237c14)

## The specification and its binding

- The Lean-to-AnTT translator maps Lean `Nat` to AnTT's native ℕ and `Bool` to std's Bool, but `List`, `Option` and structures become translated types (`ml.Init.Prelude.List` and so on). A contract over Rattle's lists needs a bridge lemma. See `notes/lean-route.md`. (3237c14, translator for Lean 4.35.0)
- A translated library mounts into an AnTT project like any other: `"ml": "<path to WORK/tree>"` in `mounts`, plus `"axioms": ["Prim.Axiom.ac", "Prim.Axiom.lem", "ml.Base.Choice.eps"]` and `"native-extensions": ["nat"]`. (3237c14)
- Lean's `ite`/`dite` translate to `dite'`, a case split on the `Decidable` record's `decide` boolean whose branches take a proof. To prove something about it, generalise: a local `go (b : Bool) (p : El (Bool-Reflectsᵖ b c)) → <decide> ≡ b → (elim b as ...) p ≡ ...`, called with `refl`. See `Nat-mod_native` in `native/binding/src/Alu.antt`. (3237c14)
- Translated `Nat-mod_core`, `Nat-div` and `Nat-mul` are AnTT's native operations by definition; `Nat-add`, `Nat-pow` and `Nat-sub` equal them through `ml.Base.NatLaws` (`Nat-add_native` gives `b + a`, arguments swapped). (3237c14)
- Lean's `#print axioms` tells whether an axiom in a translation is the source's or the translator's. lean-svm-jit's spec uses `Classical.choice`, which becomes `ml.Base.Choice.eps`. (3237c14)
- Translated `<` is a record: `x.to_fin.is_lt.out` is the `Nat-Leᵖ (suc v) n` proof inside. To get native `≤`, go through `Nat-dec_le`'s reflection (`le_native` in `native/binding`). (3237c14)
- `antt print --standalone FILE NAME` lists exactly the axioms one declaration reaches; use it for the per-theorem axiom report. (3237c14)
- A `TypeMismatch` that says "computing it took more than 200000 steps" is about printing the message, not the check: the two sides really differ. Re-read the definition before raising limits. (3237c14)
- Before proving a fact about a translated Lean type, search the translation's own lemma files: `rg -n 'abbrev pub UInt64-' spec/translated/src/Init/Data/UInt/Lemmas.antt`. Lean core's lemmas come along when the spec's proofs used them. Example: `UInt64-to_nat-inj` is UInt64 extensionality; `UInt64-to_nat` is the same projection as `Binding.Alu.val`. Found by the planner's review after I had proved it by hand; both rest on `lem` only and cost the same to check (about 1.2 s for the whole project, within noise). (3237c14)
- When no library lemma exists, a record whose proof field lives in `El p` is equal to another when the data fields are: build the path field by field and fill the proof field with `is_prop→PathP (λ j. El (P j)) (λ j. El-prop (P j)) x.f y.f i` (`std.HLevel`, `ml.Base.Prop`). Mind the translated `<`: it is a record, so go through `.out`. (3237c14)
- A translated well-founded definition comes with `NAME-eq_def`, its one-step equation: use it instead of unfolding `WellFounded-Nat-fix`. For `Nat-bitwise` the zero cases then close by computation; for the general case generalise the last `ite` over its Bool (`ite-bit`), turn `Nat-mod n 2` into native `n % 2` (`parity`), and induct on a bound `k > n` with m free. Keep the final arithmetic in its own lemma over variables (`arith`): `omega` breaks off when it has to look inside translated terms. `native/binding/src/Bits.antt`. (3237c14)
- Translated definitions can depend on `Prim.Axiom.lem` (excluded middle) even when the Lean source is computable. Check the axiom list of anything a contract refers to. (3237c14)

## sBPF specifics

- lean-svm-jit at `ec0f91e` builds with a plain `lake build` in about 2.5 minutes on this host; no dependencies are fetched. Its spec files (`LeanSvmJit/Sbpf.lean`, `SbpfSem.lean`) use core Lean only, with no `partial`, `unsafe` or `extern` definitions.
- solana-sbpf 0.27.0 meters before it checks for overrun: at each step, fail with exceeded-max-instructions if due ≥ meter, then charge one, then fail with overrun if `pc*8 ≥ len`. Details and line references in `notes/spike-semantics.md`.

## The referee and fixtures

- Handoff files pasted into a chat may arrive with seven-tilde fences while `unpack.py` expects eight. Tildes inside your own shell commands may be altered the same way, so normalise with Python using `"~" * 8`, never a literal run of tildes.

- Before interpreting a passing count, inventory the primary opcodes in the selected version. The [v3 census](../tools/phase0/README.md) checks one exact pinned file. Exit 3 means zero direct coverage. Preserve it and compare separately generated cases under their own population name.
- Submit the tested revision first and reference its full SHA in a later [board record](../board/README.md). A review binds one evidence record. Recheck the combined code when the parent or tested source changes.
- Keep a failed full build with a previous verdict present as a negative control. Read the build status before touching the verdict. Hash and run the same output. Record partial or missing observations explicitly.

## Byte-level proofs against the translated spec (P0-04)

- `omega` with many `/` and `%` by large constants (2^8 … 2^56) did not finish within minutes. Abstract instead: state the linear fact over plain variables (`lin8`, `sum8-congr` in `native/binding/src/Store.antt`), prove that one with `omega`, and instantiate it with the per-byte equations (`peel`). Each piece checks instantly.
- A function defined by clauses is opaque unless declared `abbrev`. `nthv`, `idx`, `wbyte` and `st` need it so the spec's nested `set!` calls compute to them (`write8-st` is `refl`).
- Unroll the spec's fixed write sequence into a step function indexed by k (`st`). Then size, footprint and contents are single inductions on k, not eight copies.
- A recursive call cannot appear in a `where` block. Pass it in as an argument (`go … (λ lt. f … lt)`).
- `in` is a keyword. Do not name a helper `in`.
- A translated `<` proof (`El (Nat-Leᵖ …)`) converts to native with `Binding.Alu.le_native`, and back with `Nat-le_of_ble-eq_true … (ble_of_le …)`.
- The translated `Nat-dec_lt` dispatch in `get!`/`set!` is handled with the `go (Nat-ble …) (…).reflects_decide.out refl` pattern, the same as `le_native`.

## The state relation (P0-04)

- The translated spec has its own `ℤ` (`ml.Base.Int`: `of_nat`/`neg_succ`), separate from std's `ℤ` (`pos`/`negsuc`) that Rattle clauses use for signed integers. For CU the relation is kept at the bit level (spec `cu.toUInt64` against the two's complement of the implementation's value), so no general integer bridge was needed. `le0-*` shows that Lean's `decide (z ≤ 0)` is definitional per constructor.
- std `List`'s `length` returns std's ℕ, not the native ℕ that clauses use for `u64`. `Binding.State` defines native `len`, `at` and `put`. Check Rattle's own list helpers before linking them in P0-05.
- `std.Nat.ℕ_discrete` is for std's ℕ. `Binding.State.deq` and `ltdec` decide equality and order on the native ℕ.
- The kernel's conversion check can blow up on a closed `Nat-pow 2 64` inside a spec term (`toint-hi` hit the step limit). Prove the step over a symbolic `P ≡ suc Q` (`sub-neg`), then instantiate it with `Nat-pow_native`.
- `omega` also unfolds translated terms such as `Nat-pow 2 64` and `Nat-mul`. Give it variables plus equations (`lo-aux`, `le-rw`, `lt-rw`).
- Items in one `where` block cannot see each other. Lift shared helpers to the top level.
- `rw` takes a list of equations. To transport along a chosen motive, use `std.Path.subst P e x`.
- A pointwise relation on byte arrays (size plus every `get!`) is enough, because the spec only uses `get!`, `set!` and `size`. It needs no extensionality for `ByteArray`.

## Stepping the translated spec (P0-05)

- A spec function that looks a value up and then branches on it (`stepInsn` on `insns[pc]`, `decodeAt` on the raw word at pc) is too deep to `rw`. Copy its body with the lookup as a parameter. `tools/copy-body.py` does this and writes the imports. Then `f args ≡ f-body args (lookup)` is `refl`, `ap` rewrites the lookup, and the copy computes on a chosen value. Each form's result after the cu and pc tests, and each opcode of the 145-way decoder chain, closed by `refl` in well under a second.
- When `refl` exceeds the 200000-step limit (the spec's `offsetOf` carries proof terms), go through a smaller shape lemma (`Region.load8-shape`) and a statement over abstract `Option` values. Do not compute through `off8`.
- `orElse (sel x …) rest` is not definitionally a nested `elim` (that would need a commuting conversion). Define helpers in exactly the spec's shape (`MemStep.lg`, `sg`).
- For first-fit choices, rewrite each test into a Boolean (`Mem.fits-off`: `off8 r a ≡ ifb (fits m a) (some …) none`). Prove one lemma over free Booleans by pattern matching (`ldx-gen`, `stx-gen`), then instantiate it with the real tests. Pass the facts a leaf needs as `f ≡ true → …` hypotheses (`fits-bound`).
- `∙` matches the ends syntactically enough that two definitionally equal but expensive ends may not join. Insert a named `refl` or shape lemma between them.
- A `where` helper cannot call the enclosing function. Pass the recursive call in as an argument (`pick-ok`'s `rec`).
- A table-driven model decoder (`Model.tbl`, `pick`) needs one inversion lemma by induction on the table (`Decode.pick-ok`), instead of a 15-deep case chain.
- Negative controls must name the declaration that actually consumes the changed definition. A lemma whose statement spells out the model (`ldx-gen`) does not see a change to `mload`; the `-ok` theorem that instantiates it does. `tools/negative-controls.py` reports what was refused when it was not the expected one.
- `eps` enters only through the spec: `step_insn`, `eval_jcc64` and `decode_at` reach it themselves. Audit with `antt print --standalone FILE NAME | grep axiom` per public declaration, and check the spec definition too before attributing it.
