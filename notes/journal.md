# Journal

Append-only, newest last. One entry per session: the date, what was attempted, what was learned, and the commits made. Failures and dead ends belong here as much as successes.

## 2026-12-18: first session (three sets of instructions, one history)

This work began under an earlier brief, continued under a first handoff, and was re-based on the
owner's second handoff, which names lean-svm-jit as the specification and Apache-2.0 as the licence.
Earlier local histories were not pushed; they are kept outside the repository. Times are the host's local clock;
details in `notes/spike-log.md`.

- Host checked; rustup, elan and Bazelisk installed in the user's home (Bazelisk's digest checked
  against the release). `referee/check-host.sh`: 0 failed, 0 warnings. `notes/host-check.md`.
- Rattle cloned at `3237c14`, the commit `PINS` names. `./bootstrap.sh` started 22:25:10 in the
  background; stage 0 (AnTT) finished at 22:34, stage 1 still running. Log: `notes/logs/bootstrap.log`.
- Read GUIDE, both skills, the threat model, the exprc demo and the Lean-route docs (mathlib README,
  DETAILS, TRUST, the translator README). Skills copied to `.claude/skills/` (recorded in `NOTICE`).
- sBPF semantics read from `solana-sbpf` 0.27.0 (Apache-2.0), the version Agave's latest program
  runtime pins: `notes/spike-semantics.md`. Version chosen for the spike: SBPFv3.
- A hand-written AnTT spec of the spike subset, with 23 examples checked by computation
  (`native/spike/spec`). Written from solana-sbpf's behaviour, not from any Lean model. No contract uses
  it. It is the fallback for question B; using it needs a `P` ledger entry, and under the new
  instructions its names should mirror lean-svm-jit's.
- Lean route, trial on our own small Lean file: a Lean 4.35.0 copy of the spike spec
  (`native/lean-route`) translates and both AnTT kernels accept all 298 declarations, but the result
  rests on the excluded-middle axiom `Prim.Axiom.lem`. `notes/lean-route.md`.
- The Asymmetric Research model was fetched and built (`lake build`, exit 0) under the earlier brief;
  its checkout is now `vendor/ar-lean-svm`, an oracle only. Firedancer fetched at its pin for step 9.
- Second handoff applied: old `.git` moved out, fresh history, files unpacked (fences normalised from
  seven tildes to eight), all 18 held-back files replaced by the incoming versions, no `CLAUDE.md`.
  lean-svm-jit fetched at its pin (toolchain `leanprover/lean4:v4.36.0`).
- Left for the next agent: playbook entries on AnTT syntax traps, the translator's type mapping and
  the handoff fence problem.

## 2026-12-19 · Phase 0 planning and review tools

- The status text lagged the binding checks at `be7f639`. Reconciled repository facts
  in `ac77cc0` without guessing the current build state or changing the active ticket.
- Added the planning board and offline diagnostics in `f40ea7c`. Twenty unit tests
  passed on synthetic data. The independent static census of the exact pinned v3
  jump source returned exit 3, zero primary matches among 126 rows. This prevents
  a misleading agreement claim. A real differential run remains outstanding.
- Added the requested Opus Genesis image and generator in `3999811`. The original
  asset remains available. The generator is separate from the toolchain.
- Mapped the original phase targets to proof, replay and measurement steps in
  `387d568`. The board is for coordination, with on-demand reviews. The worker
  still owns the feasibility ticket. No Linux proof or official result was produced.
- Reusable work includes the board, failing controls and the census. Zero proof
  closures can mean completed tooling work. Clarified that label in the loop report
  without changing any calculation or excluding failed effort.
- Owner requested integration of this update and consistent instructions across the
  repository. `a7e1903` corrects protected documentation and comments only.
  `b7431ad` records the coordinator/worker split. Historical notes now point to the
  active translation. The original proof targets, approved assumptions and suite
  definitions are unchanged. Confirm live bootstrap and proof status on Ubuntu.

## 2026-12-19, rig session after the board update

Integrated `e32baf3` by fast-forward (clean tree, nothing running against it). The bootstrap had
finished: stages 4 and 5 equal, about 101 min; its exit code was not captured and stays unknown.
Submitted P0-01 (smoke, exprc, x86 model), P0-02 (census: 0 of 126 v3 rows; `instr_test` is
Firedancer's 2,827 rows, which I first misidentified and corrected), and P0-03: the first Rattle
contract against the translated `evalAlu64` (`native/svm`, clean build 136 s at `2025c6b`).

Took the planner's review: `UInt64-to_nat-inj` already exists in the translation; swapped it in for my
hand proof (same axioms, same check time). Failing control 1 failed for the wrong reason (the proof's
callee name), so added control 2 (tactic alone leaves the goal open) and control 3 (checked
counterexample).

Left behind: `Binding.Word` (u64/UInt64 bridge, add64-word), `Binding.Controls`,
`tools/run-logged.sh`, playbook entries on the outside Bazel layout, clause naming and control
pitfalls.

## 2026-12-19, rig session: P0-04

Continued from `367add3` as the owner directed. `Nat-bitwise-eq_def` with `Bool-or` worked
directly (no `WellFounded-Nat-fix` unfolding): both zero cases, then bounded induction on the first
operand with the second free. AND followed the same pattern (the spec's byte store masks with
`&&& 0xFF`). XOR was not needed. Then the little-endian load (`u64-le`), the exact store footprint
(`write8-*`, `store-load`), regions (`offset-*`, `load8-*`, `store8-*`, `*-oob`) and the state
relation (`StateRel`, registers, signed CU via `Int64.toInt`, region load/store through the
relation). Binding: 182 of 182 from clean in 1.4 s. Every public declaration reaches `lem` or no
axiom. Submitted P0-04 at `5053440`.

Failures: `omega` over eight divisions by large powers ran for minutes (I stopped it), fixed by a
linear abstraction. The kernel hit its step limit on a closed `Nat-pow 2 64` inside the spec
(`toint-hi`), fixed by proving the step for symbolic `P = suc Q`. One clean svm build exited 1
because I edited the linked binding sources while it ran (`Binding differs`). The rerun on an
untouched tree passed (141 s).

Left behind: shared lemmas in `Binding.{Bits,Load,Bytes,Store,Region,Regs,State}` and two playbook
sections (byte-level proofs, the state relation).

## 2026-12-19, rig session: P0-05

Integrated the coordination PR #3 (rebased one unpushed commit; nothing running), installed the
reviewed watcher (user crontab is denied on this host, so the single session task polls; ACK in
notes/signals.md). Then P0-05: a pure implementation model (`Binding.Model`), per-form step lemmas
against the copied spec step body, first-fit load/store with the exact 8-byte footprint, and the full
one-step theorem `OneStep.step-ok` with the spec's cu and overrun precedence. The decoder layer copies
`decode_at` with the raw word as a parameter; each of the 15 accepted opcodes computes by refl, and a
table-driven model decoder needs one inversion lemma (`Decode.dec-ok`). Took both review comments on
#2: controls for exit with a saved frame (the spec continues; a recorded gap outside the relation)
and an in-range missing slot (uncharged invalidCallTarget; excluded by Encodes). Submitted P0-05 at
`d1ed369`.

Failures: `refl` through `offsetOf` hit the step limit; `orElse` over `sel` is not a nested match; `∙`
would not join two expensive definitionally equal ends; `where` siblings again; two negative controls
named a lemma that spells the model out explicitly instead of the consumer (fixed in the tool).

Left behind: `tools/copy-body.py`, `tools/negative-controls.py`, `native/binding/COVERAGE.md`, shared
lemmas (`Mem`, `Wr8`, `Jcc`, `Ints`, `Load.u16-le`), and the playbook section "Stepping the translated
spec (P0-05)".
