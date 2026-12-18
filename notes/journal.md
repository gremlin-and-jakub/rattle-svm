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
