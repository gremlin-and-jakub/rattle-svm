# State

The agent updates this at the end of every session. Keep it short and current. A new session starts by reading it.

| | |
|---|---|
| Last updated | 2026-12-19 (repository evidence only, last rig report 2026-12-18) |
| Phase | 0 |
| Current step | Phase 0, confirm bootstrap status on the rig. Step 6 has AnTT bindings, Rattle contract pending |
| Ticket in hand | phase0-feasibility |
| Active Rattle commit | `3237c1496bb7566637d2bacf51c67d8c984d4e56` (see `PINS`) |
| Rattle on build rig | Last committed report had stage 1 running. Check the rig before resuming |
| lean-svm-jit on build rig | yes: `lake build` at its pin, 84 jobs, 0 warnings, 2 min 20 s |
| Upstream Rattle has moved | no (checked 2026-12-18) |

## Scoreboard at last build-rig update

```
rattle-svm scoreboard

active Rattle       3237c1496bb7566637d2bacf51c67d8c984d4e56
proofs              not run
ledger, project     0
ledger, inherited   12

phase suite                  pass / total                   reference
1     instr_test             not run                        2827
1     vmdiff                 not run                        380000
3     vm_serialization       not run                        1000
3     elf_loader             not run                        1955
3     syscall                not run                        7571
4     instr_vm_programs      not run                        3342
4     instr_system           not run                        7400
4     instr_bpf_loader_v3    not run                        2850
4     instr_vote             not run                        8486
4     instr_misc             not run                        2690
4     instr_precompile       not run                        19292
4     instr_zk_sdk           not run                        3124
4     txn                    not run                        7727
5     block                  not run                        607
5     mainnet_blocks         not run                        562
```

## Done so far

- Step 1: `referee/check-host.sh` passes (0 failed, 0 warnings).
- Step 2: `tools/fetch-upstreams.sh`: rattle already at the pin, lean-svm-jit fetched at its pin.
  Also present: `ar-lean-svm` (built under an earlier brief; oracle only) and `firedancer`, both at pin.
- Step 4: lean-svm-jit builds and its proofs check: `lake build`, 84 jobs, exit 0, no warnings (so no
  `sorry`), no `axiom` declarations in `LeanSvmJit/`. Log in `notes/logs/` (not committed).
- Step 3: bootstrap started in the background (`notes/logs/bootstrap.log`).
- Step 5: exprc read; building it waits for the bootstrap.
- Step 6: the specification itself translates: both lean-svm-jit files compile unchanged under
  Lean 4.35.0, and the translation of the whole semantics passes both kernels (2338 of 2338),
  with inherited assumptions T2–T4 and translation fidelity T1. At `be7f639` the
  [binding notes](../native/binding/README.md) report 13/13 clean checks (about 1.5 s)
  covering add64, sub64 and mov64. Their per-lemma audit reaches lem and eps, with
  no ac reported for those lemmas. A Rattle contract is still a separate step.
- Step 6 groundwork: the translator works end to end on our own small Lean file (`native/lean-route`,
  `notes/lean-route.md`), with a caveat: the output rests on excluded middle.
- Step 7 groundwork: SBPFv3 chosen; semantics read from solana-sbpf 0.27.0; a hand-written AnTT spec
  of the subset with checked examples (`native/spike/spec`), the fallback if translation fails.
  Not used by any contract, so no `P` entry yet.

## Next

1. After the bootstrap: a Rattle `add64` with a contract stated through `native/binding` against the
   translated `evalAlu64` (step 6), then smoke test, x86 model, exprc (steps 3 and 5).
2. Meanwhile: start the Rattle side of the spike as far as is possible without a built `rattle`.

## For the owner

- `protected:` commit awaiting review: `2ea6b08`, the translated spec in `spec/translated/` and
  `spec/translate.sh` that reproduces it (an addition AGENTS.md allows). `spec/README.md`'s "Why this
  folder is empty" is now out of date; I left the owner's text alone.
- `protected:` commit awaiting review: the follow-up's `referee/score.sh` and `referee/README.md`
  (the ratchet guard), unchanged from the follow-up.
- Decided 2026-12-18: `lem`, `ac`, `eps` approved as inherited (ledger T2–T4), with seven conditions
  in `notes/owner-decisions.md`. Ledger rows added; ticket `axiom-reduction` opened.
- Reminder: `docs/OWNER.md` recommends a ruleset on `main` that blocks force pushes and deletions.
  Only the owner can set it.
- The handoff's fences arrived as seven tildes while its unpack script expects eight. A copy was
  normalised before unpacking; file contents are as received.
- Rattle's own checkout (`vendor/rattle`, not committed) contains a `CLAUDE.md` of its own. It was
  left alone, as the handoff asks for the checkout.
- `native/spike/spec` was written under the earlier brief; if it becomes the fallback, its names
  should be changed to mirror lean-svm-jit's.
