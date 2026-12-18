# Roadmap

Each phase has a target and a signal that decides it. The signals are mechanical: a proof checker's verdict, a fixture pass count, a measured time. `referee/score.sh` prints them. `tools/loop-report.sh` reports whether the work is getting cheaper as it goes.

Nothing below has been started.

## Phase 0: is this feasible?

Answer two questions before the project depends on Rattle.

| Question | Decided by |
|---|---|
| Can an agent prove real code in Rattle at a tolerable cost? | A verified interpreter for a small sBPF subset, proved to the executable |
| Can a Rattle contract refer to the specification? | Translating lean-svm-jit's sBPF semantics into AnTT and proving one arithmetic operation against it |

Exit: a written go or no-go in `notes/phase0-report.md`, with costs measured. Details in `AGENTS.md`.

## Phase 1: the sBPF machine

| Target | Signal |
|---|---|
| Decode, verifier, interpreter and compute metering for sBPF v0 to v3 | `instr_test` vectors all pass |
| Agreement on multi-instruction programs | `vmdiff` random programs all agree |
| Proved equal to lean-svm-jit's sBPF semantics | Proofs check from clean; no project entries in the ledger |
| A shared lemma library for bytes, machine integers and memory regions | Later tickets cost less than earlier ones |

## Phase 2: the JIT

| Target | Signal |
|---|---|
| A reference sBPF-to-x86-64 JIT, proved against Rattle's x86 model | Proofs check from clean |
| No observable change | Every Phase 1 suite still passes |
| Optimizing passes, added one at a time, each with its proof | Measured faster than the pass before, with compile time reported separately |
| Comparable numbers | The same benchmark programs lean-svm-jit reports on, same host, against Agave and lean-svm-jit |

## Phase 3: loading and syscalls

| Target | Signal |
|---|---|
| Input serialization and memory mapping | `vm_serialization` fixtures |
| ELF loader | `elf_loader` fixtures |
| Syscalls and their cryptography | `syscall` fixtures |
| A specification chosen for Phases 4 and 5 | Written decision, approved by the owner |

## Phase 4: programs and transactions

| Target | Signal |
|---|---|
| Program execution, cross-program invocation, account rules | `instr/vm-programs` fixtures |
| Native programs | `instr/system`, `bpf-loader-v3`, `vote`, `precompile`, `zk_sdk` and the smaller groups |
| Transaction processing | `txn` fixtures |
| A C interface compatible with lean-svm-jit's | Its C integration test runs against rattle-svm |

## Phase 5: blocks

| Target | Signal |
|---|---|
| Block execution to the bank hash | `block` fixtures |
| Mainnet replay | Bank hash matched per slot on recorded blocks, then on fresh slots |
| Parallel execution equal to serial | Proof checks from clean |
| A busy block inside its slot time | Measured |

## Horizon

Not planned, and dependent on upstream: an sBPF backend for Rattle, so on-chain programs can be written in a Rust-like language with proofs and run on the proved machine.

## Rules for every phase

- Every result is for the active Rattle commit in `PINS`. Changing that commit means re-checking every proof and re-running every suite before the change lands.
- A change lands only if no scoreboard metric regresses and at least one improves.
- The ledger never grows without the owner's approval.
- A faster result that computes something different is a failure.
- Every finished ticket records its cost and leaves something reusable behind. If the cost per proved piece is not falling within a phase, the next tickets go to the things that compound before more scope is added. See `docs/LOOP.md`.
- Held-out fixtures and fresh mainnet data are used to check that progress is real.
