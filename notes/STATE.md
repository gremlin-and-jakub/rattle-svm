# State

The agent updates this at the end of every session. Keep it short and current. A new session starts by reading it.

| | |
|---|---|
| Last updated | 2026-12-18 |
| Phase | 0 |
| Current step | Phase 0, step 3 (bootstrap running); step 6 next |
| Ticket in hand | phase0-feasibility |
| Active Rattle commit | `3237c1496bb7566637d2bacf51c67d8c984d4e56` (see `PINS`) |
| Rattle built on this host | in progress: stage 0 done, stage 1 running (started 22:25 local) |
| lean-svm-jit built on this host | yes: `lake build` at its pin, 84 jobs, 0 warnings, 2 min 20 s |
| Upstream Rattle has moved | no (checked 2026-12-18) |

## Scoreboard at last update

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
- Step 3: bootstrap running in the background (`notes/logs/bootstrap.log`).
- Step 5: exprc read; building it waits for the bootstrap.
- Step 6: the specification itself translates: both lean-svm-jit files compile unchanged under
  Lean 4.35.0, and the translation of the whole semantics passes both kernels (2338 of 2338),
  resting on `lem` and a choice axiom `eps`, both of which Lean itself reports the spec uses
  (`Classical.choice`). AnTT binding lemmas for add64 check from clean (`native/binding`, 1.5 s).
  A Rattle contract against them waits for the bootstrap.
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
- Decision for the owner, before a contract relies on the translated spec: it rests on `lem` and
  `eps` (Lean's `Classical.choice`), which come from lean-svm-jit's own use of Lean's standard
  axioms, not from this project. Proposed: record them as inherited `T`/`S` rows, not `P` rows.
- Reminder: `docs/OWNER.md` recommends a ruleset on `main` that blocks force pushes and deletions.
  Only the owner can set it.
- The handoff's fences arrived as seven tildes while its unpack script expects eight. A copy was
  normalised before unpacking; file contents are as received.
- Rattle's own checkout (`vendor/rattle`, not committed) contains a `CLAUDE.md` of its own. It was
  left alone, as the handoff asks for the checkout.
- `native/spike/spec` was written under the earlier brief; if it becomes the fallback, its names
  should be changed to mirror lean-svm-jit's.
