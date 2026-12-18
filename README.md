# rattle-svm

![Opus Genesis. A golden trace through an alien eye engraved with sBPF bytes.](docs/assets/rattle-svm-opus-genesis.png)

**Phase 0 is in progress.** The [translated sBPF specification](spec/TRANSLATION.md) and [AnTT bindings](native/binding/README.md) are checked in. The worker has submitted the [add64 contract](board/submissions/P0-03.json) and [state and memory relation](board/submissions/P0-04.json) for review. The interpreter proof and a clean executable verdict are separate milestones. See the [current state](notes/STATE.md) and [roadmap](ROADMAP.md).

rattle-svm aims to build a Solana Virtual Machine in [Rattle](https://github.com/anthropics/rattle) that is machine-checked down to the bytes of its x86-64 executable. It also aims to build it with a loop that speeds itself up: agents write the code and the proofs, a proof checker decides correctness, measurement decides speed, and every finished piece is meant to make the next one cheaper. `docs/LOOP.md` describes that loop.

## Start here

- **Building on Ubuntu** — follow [AGENTS.md](AGENTS.md), check [the active ticket](tickets/phase0-feasibility.md) and read the [contract board](board/README.md). Run `python3 -B tools/board.py` to see which checkpoints lack evidence.
- **Coordinating agents** — follow the [handoff](board/HANDOFF.md) and read [worker signals](https://github.com/veryvanya/rattle-svm/blob/main/notes/signals.md) for checkpoints and [issue #2](https://github.com/veryvanya/rattle-svm/issues/2) for reviewer feedback and material upstream changes.
- **Reviewing progress** — use the [engineering guide](docs/ENGINE.md) for proof boundaries, comparison cases and the review procedure. A planning approval cannot advance the official score.
- **Using the machine** — the first proposed interface is offline replay of an explicit, versioned sBPF case. Full transaction simulation, signing and live-network execution are unavailable here.

## Where it sits

AnTT projects [svm-antt](https://github.com/aeyakovenko/svm-antt) and [percolator-rattle](https://github.com/aeyakovenko/percolator-rattle) connect application promises to serialized account effects. Our [proposed first integration](docs/PERCOLATOR.md) would check how sBPF instructions implement those effects and measure how much proof a second handler can reuse.

Three Lean 4 projects already cover parts of this ground.

| Project | What it does | Licence |
|---|---|---|
| [aeyakovenko/lean-svm](https://github.com/aeyakovenko/lean-svm) | Compiles Lean 4 programs to sBPF, the bytecode Solana programs run as | Apache-2.0 |
| [aeyakovenko/lean-svm-jit](https://github.com/aeyakovenko/lean-svm-jit) | A formal sBPF semantics, a reference sBPF-to-x86-64 JIT with Lean proofs, and a fast Rust JIT whose output a Lean validator checks | Apache-2.0 |
| [asymmetric-research/lean-svm](https://github.com/asymmetric-research/lean-svm) | A Lean model of the whole runtime that replays mainnet blocks | AGPL-3.0 |

lean-svm-jit is open about what it still trusts. rattle-svm is aimed at that list.

| lean-svm-jit trusts today | What Rattle offers instead |
|---|---|
| A hand-written model of a 77-instruction subset of x86-64 | A processor model that boots Linux and runs real JIT compilers |
| The Rust compiler, for the fast JIT | A compiler backend proved to preserve the program's meaning |
| A validator that checks each output of the fast JIT, and only structurally for about 15% of the code blocks in mainnet programs | A proof about the JIT itself, covering every program it accepts |
| Hand-written assembly helper stubs | Inline assembly with proofs |

These are intentions. Whether Rattle delivers them at a tolerable cost is what Phase 0 tests.

## The specification

rattle-svm does not write its own definition of sBPF. It proves against the sBPF semantics in lean-svm-jit (`Sbpf.lean` and `SbpfSem.lean`). That project proves its semantics equivalent, instruction by instruction, to a reference model that mirrors the step function of the Asymmetric Research model, and a separate bridge package proves parts of it against the Asymmetric Research definitions themselves. That model in turn is tested against Firedancer and mainnet. So a result here connects, through proofs and tests made elsewhere, to a model that reproduces the live chain. `docs/DESIGN.md` says exactly how strong each link is.

The Asymmetric Research model is used here only as an outside oracle: built and run for comparison, never copied or translated into this repository.

## What is in this repository

| Path | Contents |
|---|---|
| `docs/DESIGN.md` | What rattle-svm is, the target theorem, the component map, open questions |
| `docs/LOOP.md` | The self-accelerating loop: what compounds and how it is measured |
| [Contract board](board/README.md) | Phase 0 checkpoints, evidence and the review queue |
| [Offline diagnostics](tools/phase0/README.md) | Coverage inventory and synthetic checks, separate from official scores |
| `docs/PLAYBOOK.md` | What agents have learned, written for the next agent |
| `ROADMAP.md` | Phases, targets and the signal that decides each one |
| `AGENTS.md` | Working instructions for coding agents |
| `PINS` | Upstream commits and the active Rattle version |
| `ledger/TRUST.md` | Every assumption the results will rest on |
| `tickets/` | One file per piece of work, with who has claimed it |
| `CONTRIBUTING.md` | What a contribution must contain and how it is judged |
| `docs/OWNER.md` | The owner's jobs: access, merge modes, what waits for a decision |
| `referee/` | Host check, scoreboard and ratchet. Protected |
| `spec/`, `fixtures/` | Translated specification, reproduction steps and test vector rules. Protected |
| `native/`, `harness/` | Binding lemmas, feasibility experiments and the planned execution harness |
| `tools/` | Fetches pinned upstreams; reports upstream Rattle movement; reports whether the loop is speeding up |
| `patches/rattle/` | Local patches to the active Rattle commit, if any are ever needed |
| `notes/` | Current state, journal, cost log, Rattle version log, logs and spec proposals |

## How progress is measured

`referee/score.sh` prints a scoreboard: whether every proof checks from a clean state, how many assumptions the project has added, and the pass count on each fixture suite. A ratchet records the best accepted scores, and a change that makes any of them worse is rejected. `tools/loop-report.sh` reports the cost of each proved piece over time, which is how to tell whether the loop is accelerating. `notes/STATE.md` says where the work stands, and `tickets/` says who is doing what.

## The active Rattle version

Rattle is new and may change quickly. Exactly one Rattle commit is active at a time: the `rattle` line in `PINS`. Every proof and score is a result for that commit, and the scoreboard ignores results produced with any other. Moving to a newer commit is a deliberate step with its own procedure (see `AGENTS.md`), logged in `notes/rattle-upgrades.md`.

## Getting started

```
referee/check-host.sh              # does this machine meet Rattle's build requirements?
tools/fetch-upstreams.sh           # clone pinned upstreams into vendor/ (not committed)
tools/check-rattle-upstream.sh     # active Rattle commit, and whether upstream has moved
referee/score.sh                   # print the scoreboard (missing local results read "not run")
tools/loop-report.sh               # cost per proved piece over time (a descriptive measure, sensitive to task mix)
tools/tickets.sh                   # open and claimed work
tools/state-check.sh               # is notes/STATE.md behind the repository?
```

Rattle needs x86-64 Linux, AVX2, 32 GiB of RAM, about 100 GB of disk and several hours for its first bootstrap. See `AGENTS.md` for the Phase 0 plan.

## Warnings

- Rattle is a research preview. It is not security audited and its proof checker has known holes.
- The [trust ledger](ledger/TRUST.md) records inherited assumptions. Reproducing a translation and checking its declarations do not prove equivalence to the original Lean definitions.
- Every number quoted from another project is that project's own report.

## Artwork

[Opus Genesis](docs/assets/rattle-svm-opus-genesis.png) is a procedural print of the spike instruction set and the three-slot example. See the [generator and reproducibility notes](tools/art/README.md).

## Licence

Apache-2.0. See `LICENSE` and `NOTICE`.

This matches Rattle and lean-svm-jit, so their code and definitions can be used here with attribution. AGPL-licensed material, including the Asymmetric Research model and anything translated from it, is never brought into this repository.
