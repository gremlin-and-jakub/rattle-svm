# Owner decisions

Decisions the owner has made that bind later work. Newest first.

## 2026-12-19 · Recurring coordination

The owner requested a shared handoff and recurring checks, superseding the earlier on-demand-only arrangement. The Ubuntu worker should check every 15 minutes. The owner selected hourly Codex reviews until stopped, covering pushed worker progress, aeyakovenko/svm-antt and aeyakovenko/percolator-rattle. Use [issue #2](https://github.com/veryvanya/rattle-svm/issues/2) for reviewer feedback and `notes/signals.md` for worker replies under the [handoff protocol](../board/HANDOFF.md). The worker installs its own watcher and keeps one implementation session.

The owner authorized merging this specific coordination and roadmap PR after checks. No future merge, automatic acceptance, phase advance, new assumption, upstream posting or pin change is approved. The proposed application bridge remains outside the active Phase 0 ticket.

## 2026-12-19 · Planning and review coordination

The owner requested a common roadmap and contract board on main, with the Ubuntu Claude Code instance continuing implementation and the planning agent maintaining direction and reviewing pushed work on demand. No recurring review was requested. See [the board](../board/README.md) and [standing instructions](../AGENTS.md).

The instruction to integrate this update is specific to this change. It grants no new assumptions, phase transition, lowered criterion, automatic acceptance, future merge authority or access to the Ubuntu machine. The existing feasibility ticket remains with its current holder.

## 2026-12-18: inherited classical axioms (Phase 0, question B)

Approved: option 1. `Prim.Axiom.lem`, `Prim.Axiom.ac` and `ml.Base.Choice.eps` are recorded as inherited
translation assumptions (ledger T2–T4), with their relation to Lean's axioms. Conditions:

1. No project-specific axioms about sBPF semantics, memory, execution, arithmetic or implementation
   correctness without the owner's explicit approval.
2. Distinguish the axioms a crate is permitted from the axioms each theorem actually needs. Record both
   where the tooling permits (the checker prints what each check rests on).
3. Keep the translation-equivalence assumption (T1) explicit. Deterministic reproduction and kernel
   checking do not prove semantic equivalence with the Lean original.
4. Keep differential testing against the original Lean spec and Firedancer, independently of the proofs.
5. State the relation between `runFuel`'s fuel and `VmState.cu`, including exhaustion and errors
   (see `notes/spike-theorem.md`).
6. Document every precondition, exclusion and observable output of each theorem. Do not weaken a theorem
   to make it easier.
7. A research ticket for reducing the inherited axioms (`tickets/axiom-reduction.md`), not blocking Phase 0.

Report for the spike: the exact theorem proved, its actual dependencies, clean check time, and the
remaining trust assumptions.
