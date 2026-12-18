# Specification

**Protected.** Changes here need the owner's approval, apart from the additions `AGENTS.md` allows.

This project does not write its own definition of sBPF. The specification is the sBPF semantics in lean-svm-jit, at the commit recorded in `PINS`:

- `LeanSvmJit/Sbpf.lean`: the sBPF v0 to v3 instruction set, the loader and the static verifier.
- `LeanSvmJit/SbpfSem.lean`: the executable operational semantics, with memory regions, call frames, compute metering and syscalls.

lean-svm-jit is Apache-2.0, so these definitions and a translation of them may be kept in this repository, with attribution recorded in `NOTICE`.

## Active translation

[TRANSLATION.md](TRANSLATION.md) documents the pinned Lean input, translator and checks for the [committed AnTT module](translated/). Regenerate it with [translate.sh](translate.sh) and use `spec/translate.sh --verify` from the repository root for a byte comparison. Never edit generated definitions by hand.

[The arithmetic bindings](../native/binding/README.md) mount this module as `ml`. The [owner's conditions](../notes/owner-decisions.md) preserve T1 and the three approved inherited assumptions. Deterministic output and well-typed declarations leave fidelity to Lean as an assumption. Check the original Lean execution and Firedancer separately.

The earlier small Lean translation and hand-written AnTT spike are historical experiments. Neither defines the target. Any new hand-written replacement would require explicit owner agreement and a ledger entry before use.

## What never goes here

Anything from the Asymmetric Research model, or translated from it. It is AGPL-3.0. It is used only as an outside oracle, run from `vendor/`.

## Rules

- The specification is never changed to make a proof easier.
- A suspected error in it is written up in `notes/spec-proposals/` and raised with the owner, to be taken upstream.
- Moving the lean-svm-jit pin is a specification change. It follows the same shape as a Rattle version change: build against the candidate alongside, re-check everything, switch only if the ratchet holds, and log it.
- No specification has been chosen for behaviour beyond the sBPF machine. That decision is due before Phase 3 ends.
