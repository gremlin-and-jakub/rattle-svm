# axiom-reduction

Status: claimed
Owner: gremlin-and-jakub
Claimed: 2026-12-19
Branch: ticket/axiom-reduction
Phase: research

## What

Reduce or remove the inherited classical axioms (ledger T2–T4: `lem`, `ac`, `eps`) from the theorems.
Find which translated definitions the theorems use actually depend on them (the checker names what
each declaration rests on), and prove those definitions compute without them, or translate them so
they do not mention them. Does not block Phase 0.

## Done when

A theorem's check prints fewer of the three axioms than before, with nothing else weakened, or a note
in `notes/` explains why a given use cannot be removed.

## Notes

Per declaration (`antt print --standalone FILE NAME`, 2026-12-18): no binding lemma reaches `ac`;
the arithmetic lemmas rest on `lem` only (the translation's encoding of propositions); lemmas that
mention `eval_alu64` also rest on `eps`. A first step: find which part of the spec module brings `eps`
into `eval_alu64`'s closure.
Owner decision 2026-12-18 (`notes/owner-decisions.md`).
