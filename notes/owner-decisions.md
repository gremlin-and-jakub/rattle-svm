# Owner decisions

Decisions the owner has made that bind later work. Newest first.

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
