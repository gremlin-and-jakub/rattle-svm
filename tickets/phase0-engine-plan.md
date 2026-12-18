# phase0-engine-plan

Status: done
Owner: codex
Claimed: 2026-12-19
Branch: ticket/phase0-engine-plan
Phase: 0

## What

Document the route from the current bindings to a reproducible sBPF replay.
Reconcile the roadmap with the evidence and add a small, independent check
of the Phase 0 evidence rules using synthetic inputs.

## Done when

The roadmap retains the existing gates. The guide gives a runnable next step,
bounded proof obligations, coverage and cost checks, and a sequenced backlog.
Standalone tests distinguish complete, incomplete and conflicting records.
No new assumption, fixture target, phase change or official result.

## Notes

Independent planning work requested by the owner. The existing feasibility
ticket, its Linux build, and the production referee remain with their owners.

The planning deliverables are in ROADMAP.md, docs/ENGINE.md, board/ and
tools/phase0/. Twenty offline tests passed and the exact pinned v3 jump
file gave zero direct matches. This closes the planning ticket only.
No Linux proof, score increase or phase change is claimed.
