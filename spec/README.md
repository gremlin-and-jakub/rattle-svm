# Specification

**Protected.** Changes here need the owner's approval, apart from the additions `AGENTS.md` allows.

This project does not write its own definition of sBPF. The specification is the sBPF semantics in lean-svm-jit, at the commit recorded in `PINS`:

- `LeanSvmJit/Sbpf.lean`: the sBPF v0 to v3 instruction set, the loader and the static verifier.
- `LeanSvmJit/SbpfSem.lean`: the executable operational semantics, with memory regions, call frames, compute metering and syscalls.

lean-svm-jit is Apache-2.0, so these definitions and a translation of them may be kept in this repository, with attribution recorded in `NOTICE`.

## Why this folder is empty

Whether Rattle's Lean-to-AnTT tooling can translate these files is an open question that Phase 0 answers.

## What will go here

- The record of how the specification is translated: the exact commands, tool versions and pinned commits, so the translation can be reproduced from scratch.
- The translated definitions, once the translation works.
- Binding notes: how each Lean type the specification uses corresponds to a Rattle type in contracts.
- If translation proves impossible for some part, a hand-written AnTT specification of that part, with a matching entry in `ledger/TRUST.md`.

## What never goes here

Anything from the Asymmetric Research model, or translated from it. It is AGPL-3.0. It is used only as an outside oracle, run from `vendor/`.

## Rules

- The specification is never changed to make a proof easier.
- A suspected error in it is written up in `notes/spec-proposals/` and raised with the owner, to be taken upstream.
- Moving the lean-svm-jit pin is a specification change. It follows the same shape as a Rattle version change: build against the candidate alongside, re-check everything, switch only if the ratchet holds, and log it.
- No specification has been chosen for behaviour beyond the sBPF machine. That decision is due before Phase 3 ends.
