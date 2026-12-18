# Roadmap

Start with the [current state](notes/STATE.md), [owner decisions](notes/owner-decisions.md) and [working rules](AGENTS.md). The [engineering guide](docs/ENGINE.md) breaks each goal into implementation steps, including the proposed replay and evidence tools. [The scoreboard](referee/README.md) is the authority for product scores. None of the proposed tools can advance it.

## The outcome

A developer or agent can submit a reproducible SVM execution question, get a scoped result, replay the exact case, identify why two implementations differ and see which claims are supported by checked proofs. Each accepted contribution should strengthen that service or reduce the measured cost of the next contribution. Preserve both the VM correctness targets and the proof-cost target. Publish the two independently.

Phase 0 is active at this revision. Only the owner moves the active phase. See `AGENTS.md` for standing rules. Use `notes/STATE.md` for current progress, `PINS` for revisions, `ledger/TRUST.md` for trust and the referee for accepted measurements. An unchecked box below describes a deliverable. It does not erase partial work.

## Phase 0 • Feasibility and one credible replay

Resolve the two original questions.

| Question | Evidence required |
|---|---|
| A. Can an agent verify substantial Rattle code through to the executable at a tolerable cost? | A subset interpreter, full functional claim, clean proof and executable result, precise platform and assumptions, total effort including failed attempts, and enough comparisons to make the limitations visible. |
| B. Can a Rattle contract use the chosen spec? | Reproduce the pinned translation, check it with both AnTT kernels, prove arithmetic bindings, and build a real Rattle function with its contract connected to those definitions. Track AnTT-only and end-to-end status separately. |

- [ ] Verify bootstrap on the required Linux host and reproduce a small upstream example with the full checker. Document the artifact and its actual contract.
- [ ] Start with `add64`. Connect the executable implementation, its contract, the translated operation and the wraparound result. Demonstrate a failing control by changing a local copy of the implementation while keeping the contract fixed.
- [ ] Cover the agreed 14 v3 encodings, the mapped state and error behavior. Prove a step, iteration and the budget-to-fuel relation. Check input/output assumptions and totality separately.
- [ ] Measure direct eligibility in the pinned `instr_test` suite. Preserve empty coverage explicitly. Add an independently labeled set of valid v3 cases and keep a blind set out of development. Get a decision on any change to a phase target.
- [ ] Record source revision, proof target, effective axioms, replay instructions, observed field masks, comparison disputes and cost. Demonstrate one reproducible failure that the evidence checker refuses to accept.
- [ ] Deliver `notes/phase0-report.md` with separate answers to A and B and a go/no-go recommendation. Stop for the owner's decision. Report immediately if bootstrap cannot be completed, if an unapproved assumption would be required, or if the spike theorem remains open after about three working days of effort after bootstrap. Do not extend this window for tooling.

## Phase 1 • The sBPF machine

- [ ] Implement decode, verification, execution and compute metering for v0 through v3. Define the version and feature table once. Show that accepted raw bytes produce the modeled decoded program. Track decoding, verifier acceptance and execution independently.
- [ ] Prove the agreed relation to the pinned lean-svm-jit semantics with clean checks and zero project assumptions. Compare to independent clients, carry every Phase 0 case forward and surface unresolved differences by version.
- [ ] Meet the full `instr_test` and `vmdiff` targets. Reconstruct the exact populations, excluded inputs, seeds and versions behind published reference counts before using them as baselines. Report unique cases and suite membership. The original signals remain all `instr_test` cases passing and all `vmdiff` random programs agreeing. A generated v3 subset cannot discharge this phase.
- [ ] Extract shared machine-integer, byte, memory and control-flow lemmas. Show a second consumer. Measure whether later comparable work actually takes less effort.
- [ ] Ship a local, versioned VM replay and comparison interface with explicit unsupported results, recorded provenance and a stable regression format.

## Phase 2 • The JIT

- [ ] Implement a reference sBPF-to-x86-64 JIT and prove generated-code behavior against the Rattle x86 model. Relate entry state, code layout, branches, memory, error exits, call convention and return state to the interpreter. A proof of the compiler executable alone leaves this goal open.
- [ ] Preserve every Phase 1 suite and every accepted semantic observation. Retain interpreter fallback as a distinct reported path.
- [ ] Add one optimization per proof and measurement. Include a switch to disable it and a regression case that exercises it. Retain only demonstrated improvements under the existing metric rules.
- [ ] Use the benchmark programs reported by lean-svm-jit, with Agave and lean-svm-jit on the same host. Separate compile time, first execution, repeated execution, code size, resources and evidence collection overhead. Publish equivalent inputs and outcomes before speed claims.

## Phase 3 • Loading and syscalls

- [ ] Bind input serialization and memory mapping to `vm_serialization`. Check account layout, permissions, alignment and feature-dependent behavior against the approved source of truth.
- [ ] Bind ELF loading and relocation to `elf_loader`. Keep malformed-input outcomes separate from interpreter outcomes. Record loader version and source bytes.
- [ ] Cover `syscall` fixtures, including cryptographic operations through reviewed interfaces. Specify input domains, deterministic host inputs, output buffers, error mapping, CU and side effects. Expose every external dependency and unproved implementation.
- [ ] Before leaving this phase, select and approve a specification for the remaining runtime. Record version, maintenance, redistribution limits, comparison strategy, proof plan and residual assumptions. A good sBPF spec alone cannot answer account or bank questions.

## Phase 4 • Programs and transactions

- [ ] Define account state transitions, ownership and signer rules, CPI and nested invocation, native programs, shared state, fees, failure and rollback in the approved runtime model.
- [ ] Preserve coverage for `instr_vm_programs`, `instr_system`, `instr_bpf_loader_v3`, `instr_vote`, `instr_misc`, `instr_precompile`, `instr_zk_sdk` and `txn`. Track partial adoption by suite, feature set and observation.
- [ ] Deliver the planned C interface compatible with lean-svm-jit and run its C integration test against rattle-svm. Keep foreign code, marshaling and host integration explicitly outside the theorem until separately checked. Compare complete post-state on both successful and failed transactions.
- [ ] Expose offline transaction replay with captured account data, feature set, slot inputs and sysvars. Return account changes, charges and assumptions. Missing state yields an explicit incomplete result.

## Phase 5 • Blocks

- [ ] Pass the `block` fixtures through the bank hash. Reproduce `mainnet_blocks` against pinned snapshots and fresh held-out data. Compare bank hashes at each required slot. Retain the first divergence and an independently reproducible context.
- [ ] Establish a serial reference. Add parallel scheduling only with a clean proof of equivalence to serial execution and checks covering dependencies, conflict resolution, order and adjustments on failure. Report serial and parallel wall times and resource use on comparable hardware. Measure whether a busy block completes within its slot time.
- [ ] Publish a scoped compatibility matrix. A successful replay concerns that state, rules and slot range. Live validator operation, network consensus, voting and custody require separate decisions.

## Proposed integration after the Phase 0 decision

Test whether a real application can reuse the machine proof. The [Percolator plan](docs/PERCOLATOR.md) connects ordered serialized effects in svm-antt and percolator-rattle to checked sBPF stores. Start with CancelWithdraw and measure the second use on RequestWithdraw. Distinguish a synthetic fragment, a reachable compiled block and a complete handler with commit. A deployed claim needs its own artifact and environment checks.

Bring a bounded proposal to the owner gate. Preserve all current phase targets and score definitions. Follow [the handoff](board/HANDOFF.md) for upstream observations and worker review. Monitoring by itself adds no application or compiler dependency.

## Parallel workstreams

| Workstream | First useful output | Expansion condition |
|---|---|---|
| Proof library | One checked arithmetic bridge and its second use | Promote the smallest shared lemma that removes measured duplication |
| Evidence | Immutable case, independent inputs, proof target, output digest and field comparison | Connect a clean referee only after failing controls catch stale and partial evidence |
| Agent tools | Capability discovery, deterministic replay and precise differences | Add reduction, assertions and a small SDK after a second consumer reproduces results |
| Development economics | Existing cost ledger plus comparable tasks and failed attempts | Automate retrieval or scheduling only when controlled trials show benefit |
| Infrastructure | One build rig and independent replay | Scale workers when check queues or task independence justify it and repository mode allows it |

## Gates across all phases

Every result belongs to the active Rattle commit. A change of that pin requires checking every proof again and rerunning all suites before landing. Every completed ticket records cost and leaves a reusable improvement. If cost per proved piece stalls or rises within a phase, invest in reuse before adding scope. Follow `docs/LOOP.md`. No tracked metric regresses and at least one improves. Follow the project's decision process when the score is undefined, the change is documentary, the work establishes a first baseline or the metrics conflict. Document the proposed improvement without inventing a positive score. Keep owner control over the ledger, pins, phase changes, scoreboard definitions, ratchet changes and exceptions. Keep testing on held-out fixtures and fresh mainnet data wherever applicable. A faster wrong answer fails.

Retain the longer-term possibility of a Rattle backend targeting sBPF, contingent on upstream progress and a separate engineering decision. The proposed agent-facing replay service can deliver value much earlier. Keep this horizon outside the funded critical path until there is evidence to change it.
