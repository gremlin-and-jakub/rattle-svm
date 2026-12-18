# axiom-reduction

Status: open
Owner: none
Claimed: none
Branch: main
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

The add64 binding (`native/binding`) rests on `lem` and `eps`, though its proof is a computation.
Owner decision 2026-12-18 (`notes/owner-decisions.md`).
