# Rattle-SVM • Engineering handoff for the build agent

**19 December 2026 | veryvanya/rattle-svm | Engineering plan and working instructions**

Start with a single versioned sBPF execution claim. Make it possible for a second agent to reproduce a result, understand its limits, diagnose a mismatch and propose an improvement without private conversation history. Use Rattle and AnTT for the code and proofs. Build the evaluator, replay protocol and learning tools beside them.

This is an execution brief. Read it once, inspect the current repository, then make the smallest meaningful set of changes that gets the active phase closer to a real verdict. Preserve work in progress. Keep the working tree, tested source and reported evidence aligned.

## 1. Your first session

### 1.1 Immediate priorities

1. Reconcile the live branch, running build, active ticket and owner decisions. The Linux build rig is the authority on processes running there. A fresh checkout cannot establish the state of a local bootstrap, test database or warmed build.
2. Check whether the roadmap and status text match current evidence. Preserve the existing numbered phases, targets and stop rule. Add development infrastructure and agent-facing tools as parallel workstreams with their own evidence.
3. Preserve the live Phase 0 proof effort. If the compiler is ready, prioritize a real `add64` contract against the mounted translation and record the build exit status. If it is still building, do the coverage census, define an input/output example, test the evaluation logic and prepare the smallest independent build target.
4. Fix the evidence gap in Phase 0. Measure the v3 overlap, track the exit-encoding discrepancy, create separately labeled v3 comparisons and define nonempty acceptance criteria. A successful enumerator is not a passing interpreter.
5. Implement the first vertical slice. A runnable command must connect an immutable case to a built artifact and a typed outcome. Require a failing control. Do not spend the first three days building an orchestrator.
6. Update the task records, cost log and current state. At the Phase 0 checkpoint deliver the report and await the owner's actual decision. Later work in this document is a roadmap, not advance permission to cross a gate.

**What success looks like today.** Someone can point to one tested revision, explain exactly what was checked, run one command to replay the evidence and see a useful failure if the wrong artifact or a changed expectation is supplied. A short honest report on an incomplete proof is more valuable than a green dashboard based on empty suites.

### 1.2 Authority, coordination and work in progress

Read the current `AGENTS.md`, `CONTRIBUTING.md`, `notes/owner-decisions.md`, `notes/STATE.md`, `PINS`, `ledger/TRUST.md`, `tickets/README.md` and applicable task first. Read the existing design, roadmap, loop, playbook, harness and referee notes before changing their claims. This brief proposes architecture. It records no new owner decisions, approvals, deadlines, successful builds or permission to publish.

Keep the Linux worker on its existing checkout and branch while its build runs. Use a separate checkout or worktree for independent edits, with a distinct build output root. Coordinate through the repository's actual ticket process. The reference revision has a claimed `phase0-feasibility` ticket. Continue it if it is yours. If someone else owns it, agree on a separable ticket before working on their files. Do not duplicate the claim or interrupt their bootstrap. Preserve local uncommitted work. Never force a branch reset, discard a workspace, rewrite remote history or clean a shared cache as a setup step.

| Owner of work | Primary responsibility | Coordination boundary |
|---|---|---|
| Linux proof agent | Active toolchain, AnTT and Rattle proofs, native implementation, oracle runs, measured logs | Owns live runs and their exact source identity |
| Windows or second development agent | Docs, platform-neutral case format, tests, reviewable orchestration changes and independent source review | Works in a separate branch or checkout. Reports ordinary tests separately from Linux proof checks |
| Referee | Rebuilds frozen candidates and produces the official result records under a fixed policy | Does not trust a worker's summary, cache or generated acceptance file |
| Repository owner | Scope, protected assumptions, phase changes, disputed semantics, merging policy and release status | An agent can propose a decision. A proposal has no effect until approved |

Agree on one writer for shared state, especially `notes/STATE.md`, `notes/costs.tsv` and the active ticket. When independent branches land, the referee evaluates the combined revision. A proof from branch A and passing tests from branch B do not certify their merge.

### 1.3 Inspect first on the Linux rig

Run from the intended checkout after reviewing the local scripts. Treat the following as inspection commands. A network check may fail offline. Log the failure and use the local pin for work that does not require network access.

```sh
git status --short --branch
git rev-parse HEAD
git log -8 --oneline
git worktree list
cat PINS
cat notes/owner-decisions.md
cat notes/STATE.md
cat tickets/phase0-feasibility.md
tools/state-check.sh
tools/tickets.sh
tools/loop-report.sh
referee/score.sh
referee/check-host.sh
tools/check-rattle-upstream.sh
```

Use the existing local run log and process status to establish whether a bootstrap is live or finished. An old log line is not a success result. If a clean checkout needs upstream sources, inspect `tools/fetch-upstreams.sh` first and fetch the named pins required for that task. Do not update `PINS` to match a convenient checkout. Keep machine-specific logs local and redact machine, home, account and network identifiers from anything committed.

Before editing, record the current Git revision and source tree, branch, effective working changes, tool versions, available disk and memory, active Rattle commit, comparison pins and unresolved owner reviews. Check that newer work has not already delivered a proposed file or command. Reuse equivalent code. If the repository has moved past this document, retain the newer evidence and convert the remaining work into a focused delta.

### 1.4 Baseline inspected for this handoff

| Item | Recorded snapshot |
|---|---|
| rattle-svm | `be7f6392400032317a019e57e5f1efc50e2ca4d4` |
| Rattle | `3237c1496bb7566637d2bacf51c67d8c984d4e56` |
| lean-svm-jit | `ec0f91e5554dedd1ac675e524960830e1af5ca2e` |
| Firedancer | `1cebc9c1da1c3f52749baf2c370846766d490089` |
| test-vectors | `b69ffda57cc9032162d548ec93c1ba5eb088dcd2` |
| Asymmetric Research reference | `23b1d07a9cd711a4a6f90e971d9ef19cdd4f9dd4`, external oracle only |
| Stage | Phase 0. Check current build state before reporting progress. |
| Evidence in repository | 2,338 translated declarations reported accepted by both AnTT kernels. Binding README reports 13 of 13 checks and a per-lemma dependency audit. No whole-interpreter verdict follows from either count. |

The original checked-in state at the inspected base still focuses on addition. `native/binding/README.md` and `notes/costs.tsv` already include subtraction, move and the per-lemma review. Keep the status aligned as new work lands. Do not infer that a bootstrap finished overnight. The checked-in status and a build rig's actual status can legitimately differ.

### 1.5 Owner decisions to carry forward

The 18 December decision approves `Prim.Axiom.lem`, `Prim.Axiom.ac` and `ml.Base.Choice.eps` as inherited translation assumptions, T2–T4. Preserve T1, the unproved correspondence between the translated and original definitions. Maintain a list of what a crate may assume and, where the checker exposes it, which declarations the theorem actually reaches. If the usage is unknown, write `unknown`. Never turn a missing report into an empty dependency set.

No new project assumption about sBPF, arithmetic, memory, program execution or implementation correctness is authorized by this guide. Keep the existing axiom-reduction research ticket separate from the critical path. Continue direct comparisons with Lean and Firedancer. Retain the explicit fuel/CU relation, every precondition and each observable. If a proposed optimization requires weakening the statement, stop that change and present the issue. Preserve the original no-go and upgrade procedures.

### 1.6 How to use this document

The repository includes a planning board and offline diagnostics. Review them before use. The tools have no deployment, signature, credential, agent-launch or push mechanism. Use the complete project checkout for the live work. Archive extracts are for inspection and offline tests.

**Navigation**

- Section 2 gives the roadmap and owner gates.
- Sections 3–4 give the migration plan and operational instructions.
- Sections 5–6 define the core proof and conformance work.
- Sections 7–8 define records and the independent referee.
- Sections 9–10 cover the development loop and controlled measurements.
- Sections 11–12 define the external product and later runtime work.
- Sections 13–15 contain backlog, runbooks, stop conditions and references.

## 2. Roadmap

Use the [project roadmap](../ROADMAP.md) for the current targets and phase decisions. The [contract board](../board/README.md) subdivides the active Phase 0 ticket and the [offline diagnostics](../tools/phase0/README.md) exercise proposed evidence rules. Later work stays conditional on each phase decision.

| Phase | Deliverable |
|---|---|
| 0 | Prove feasibility, demonstrate replay and report cost |
| 1 | Decode, verify, interpret and meter the sBPF machine |
| 2 | Prove the reference JIT and measure incremental optimizations |
| 3 | Specify and check loading, memory and syscalls |
| 4 | Extend to programs, CPI, native behavior and transactions |
| 5 | Replay blocks, compare bank hashes and prove parallel equivalence |

Keep proof reuse, independent evaluation and the agent interface moving alongside these phases. A better tool never changes the semantics by itself.

## 3. Migrate the repository without splitting the source of truth

### 3.1 Keep one answer to each question

| Question | Authoritative location | Action |
|---|---|---|
| What phase are we in and what stops work? | `AGENTS.md` and current owner decisions | Preserve existing rules. Propose wording changes in review, never change the gate in a proof patch. |
| What has actually happened? | `notes/STATE.md`, journal, checked source, reproducible output | Repair stale statements. Split last known host status from the current tree and tested revision. |
| What should the worker do next? | `tickets/` for ownership, `board/contracts.json` for the current ticket's steps | Use cards as checkpoints within `phase0-feasibility`. Avoid a second set of claims. |
| What is being proved? | Rattle contracts and the transitively referenced definitions | Align prose in `notes/spike-theorem.md` with each changing clause. Preserve its revision history. |
| Whose semantics? | `PINS`, `spec/TRANSLATION.md` and `spec/translated/` | Bind to the translated definitions. Never reference the hand-written spike as if it were the translation. |
| Which assumptions? | `ledger/TRUST.md`, theorem dependency reports and `notes/owner-decisions.md` | Show all three levels together. Every new assumption needs a decision. |
| Did it count? | The approved referee and its existing ratchet | Keep the board and offline comparison outside official scoring. |
| Did the engine get cheaper? | `notes/costs.tsv`, `tools/loop-report.sh` and matched trials | Keep raw attempts. Separate descriptions of the past from controlled comparisons. |

For documents, bring `README.md`, `ROADMAP.md`, `docs/DESIGN.md`, `native/README.md` and `harness/README.md` into agreement. Link to the evidence instead of copying its numbers everywhere. Keep a short section for goals and another for confirmed results. The original snapshot contained stale pre-build language in `PINS`, the specification overview and the ledger. Keep corrections to protected documentation separate from implementation work. No change in wording warrants a silent pin change or ledger edit.

For source, keep the current directory boundaries. Start small. `native/binding` holds facts about the translated types. The spike holds the actual Rattle code and its proofs. Generalize into `native/lemmas` when a second use becomes clear. Prefer distinct `specs/`, `proofs/` and implementation files as the crate grows. External scripts in `harness/` translate inputs and observations, while `tools/` contains development-only conveniences. The protected referee rebuilds and measures independently. Keep candidate-selected policy out of it.

### 3.2 Review boundaries

1. Classify changed paths before executing them. Separate policy, specification, build logic, statements, proof bodies and ordinary code. A public claim can be changed from a source annotation, a definition, a type, a mount or a build flag. Inspect meaning as well as filenames.
2. Preserve the repository's mode. In the reference solo setup, the active worker owns work on main. Independent planning changes go through a review branch to avoid interrupting that live run. Follow the current instructions for any new ticket or change in mode. Integration is owner-directed. Do not infer future merge authority.
3. Use separate `protected:` commits for permitted additions under `PINS`, `spec/`, `fixtures/` or `referee/`. List them for review in `notes/STATE.md`. Never combine a logic change with a lower target or loosened comparator. Check owner review paths in `.github/CODEOWNERS` as well.
4. Keep the Asymmetric Research implementation outside the tree as an external process only. Do not copy, translate, import or transcribe it. For permitted upstream material preserve notices and record origin, commit and affected files in `NOTICE`. Keep external checkouts, caches, raw fixtures, output files, sensitive logs and binaries out of commits.
5. Use `git diff --check` and an explicit staged-file review. Reconcile shared records at integration. Never replay an older state file over the active worker's newer report. Re-run the independent checks on the resulting revision.

## 4. Run the contract board

The owner sets priorities. The planner evaluates pushed evidence hourly and on request using the [agent handoff](../board/HANDOFF.md). One worker can iterate on implementation details continuously within an active contract and its approved resource budget. The owner retains authority over phase transitions, scope, trust and releases. A review is possible only for pushed work or explicitly supplied evidence. There is no live access to an Ubuntu terminal from the board.

### 4.1 Worker loop

Read `board/README.md` and inspect `tools/board.py`. The board tool only reads local files and prints a recommendation. It can be used without a server, model API, new database or GitHub write credentials. The worker uses its existing repository workflow to publish records.

```sh
python3 -B tools/board.py
python3 -B tools/board.py --json
python3 -B tools/board.py --template P0-01
python3 -B -m unittest discover -s tools/phase0 -p 'test_*.py' -v
```

- Reconcile running jobs first. A fresh board starts with two ready cards because it has no signed-off evidence records. This is a planning view. Never start a second bootstrap just to populate it.
- Work on one measurable improvement. Read the first failing obligation and state the proposed fix. Use local targeted checks between changes. When a candidate is ready, compare the complete result on the same source. Keep failed attempts in the cost history.
- Submit a revision and evidence at a meaningful checkpoint. Use `board/submissions/ID.json`, one current record per card. Run the template command to the terminal or a temporary file outside the board. Fill all fields and validate before staging. The source evidence commit can precede the submission commit. Keep exact commands as data. Never execute arbitrary commands copied out of submissions.
- `submitted` lets the same worker begin exploratory dependent work in the same phase. `blocked` makes a local obstacle visible and leaves independent work available. `stop` invokes the standing stop procedure. If a parent changes, recheck affected children. `stale` means recompute and re-submit the evidence. Editing the context alone misrepresents what was checked.
- Refuse to continue through an owner stop. At any earlier stop condition, write the report regardless of which cards are still locked. At the final card stop for the decision. This is a workflow convention backed by review. A local script cannot prevent an authorized Git writer from changing it.

### 4.2 Review loop

Compare the upstreams in the [Percolator plan](PERCOLATOR.md) with the last observed revisions. Flag changes that affect the current theorem or an integration boundary. Never move a pin to follow upstream automatically. The handoff thread carries advisory findings.

At each review, read the main branch, the worker's branch if different, the last reviewed SHA, the latest submissions, tests, score and cost deltas. Check whether a change to the task, theorem, fixture selection or evaluator could explain apparent progress. Verify the submitted SHA is present and corresponds to the relevant code. Read every contract change, including dependencies and builds. Examine why the proposed evidence answers the question. Record what still requires a clean Linux run.

A review file in `board/reviews/` names the card and exact submission fingerprint. `accepted` recognizes the planning milestone. `changes` should identify the smallest missing piece and a test that would resolve it. `hold` pauses the board for a material issue. A worker cannot supply an acceptance state in its submission. A shared account could nevertheless edit a review file. Check authorship and the diff outside the working tree. For stronger separation later, use independent reviewers and owner-approved repository rules.

Return a compact assessment on each review.

| Field | Required content |
|---|---|
| Since last review | Base and head, changed claims, files and meaningful evidence |
| Assessment | Accepted milestone, repair needed, incomplete evidence or owner decision |
| Most important gap | One concrete discrepancy with a reproducible check |
| Direction | One next contract and a reason it dominates other available work |
| Economics | Attempts, cost and evidence of reuse, with a caveat if the sample is small |
| Stop conditions | Which checks were actually run, missing prerequisites and remaining effort window |

### 4.3 Avoid a shared-state race

If the build agent is already on main, keep planning changes separate until owner-directed integration. Review the PR in a clean worktree and reconcile any new commits. Main's worker ticket, logs and caches remain untouched. Before integration the worker can read the board and cite card IDs in the journal. After integration use the board commands from the merged tree. The review queue does not trigger background jobs. The owner can ask for a review whenever a checkpoint has been pushed.

## 5. Build the proof from one arithmetic operation outward

### 5.1 Check the actual links in the chain

Use the active Rattle checkout. Read the guide, threat model, implementation reference, AnTT primer and pinned upstream skills. Inspect the external module example under `rattle/tests/outside` before deciding where the Bazel targets live. Keep implementation sources under `native/`. If work must occur inside the upstream workspace, record the linkage and an exact reconstruction method without committing vendor files.

From the project root on the rig, after inspecting scripts and verifying the pins, reproduce the translation and binding checks. Keep the initial Lean build on its own toolchain. Use the translator's toolchain for the reproducibility check.

```sh
spec/translate.sh --verify
(cd native/binding && ../../vendor/rattle/antt/target/release/antt check --no-cache src)
(cd native/binding && ../../vendor/rattle/antt/target/release/antt print --standalone src/Alu.antt add64-val)
```

Mount the translated library as `ml`, followed by `Binding` and the dependent Rattle logic in the same order. Verify the module paths, `rattle_logic` provider, import order and declared axioms with a minimal contract before widening the target. Reuse `Nat-mod_native`, `le_native`, `val-lt`, `add64-some` and `add64-val`. The existing audit reports `lem` for some bindings and `lem` plus `eps` for others. Re-audit the actual top-level theorem after composition.

Start with two full-width operands. State that the operation returns the image of translated `evalAlu64` for the named version and form. Derive the independent arithmetic projection of the result modulo 2^64. Prove a pure function. Add a caller and a minimal input/output path when ready. Catch a plausible wrong implementation, such as a saturating addition in place of wrapping addition, in a disposable local test with the original contract. No changes to shared source or official output from the failing control.

Use `bazel run //PACKAGE:NAME.dev -- --only PREFIX` for fast feedback where the actual target supports it. Replace the package, name and prefix with those of the new crate. `NAME.tests.dev` and a successful focused proof are progress indicators. Run the full binary build and inspect the actual result before asserting an executable claim. Record the exact commands that worked in the crate README. A successful empty target or an unproved compilation is inadequate.

### 5.2 Pick the right upstream examples

| Upstream | Borrow this approach | Check separately |
|---|---|---|
| `rattle/examples/exprc` | Specify the operation by an AnTT contract, then prove the actual implementation against it | Identify the specific function that has the theorem. CLI safety alone does not establish the semantics of every byte read or written. |
| `rattle/examples/zlib` | Share one semantic statement across implementations. Express the allowed I/O prefix and the completed trace separately. | A resource abort or short output cannot be counted as a correct answer. |
| `rattle/tests/outside` | Start from a working external Bazel layout using the pinned compiler | Prove the real `ml` and `Binding` mount order and check reproducibility without a developer's private cache. |

Rattle connects verification of an intermediate program, its compilation and its claim through a conditional backend statement. Record which concrete artifacts satisfy the relevant `IsVerified`, `IsBuiltFrom` and `MeetsClaim` clauses, where exposed. Review the actual generated claim. Never use the phrase “proved to the executable” solely because a project contains a verified compiler.

### 5.3 Make the state relation explicit

The following is mathematical pseudocode for the desired theorem. It is neither checked syntax nor a completed proof.

```text
For each in-scope program P, legal version V, initial machine state S
and corresponding concrete representation C of S:

    F(S) = toNat(S.cu) + 1
    model_result = translated.runFuel(P, sys, F(S), S)

    represent_program(bytes, P, V) and represent_state(C, S)
      imply observe(run(C, bytes, V)) = observe_model(model_result)

Separately establish representation coverage, termination, no panic,
the permitted I/O traces and every remaining resource assumption.
```

Write down the quantifiers before defining helpers. Every covered input with a defined specification result remains in scope. A representation predicate can hide an exclusion as easily as an explicit precondition. Prove a construction for every source-domain input or report the gap. If the executable takes a more restricted representation, state the unresolved obligation and seek a decision before changing the promised theorem.

| Component | Binding and proof obligation |
|---|---|
| Program | Identify byte order, version, slot count, entry point, declared features, supported forms and the exact translation into the spec program. Keep verifier acceptance separate. A record named `VerifiedProgram` alone gives no provenance. |
| Registers | Relate all 11 translated `UInt64` entries and each index. Prove reads, writes and preservation of untouched entries. Include register aliasing and immediate sign extension. |
| PC | Represent slot units and the conversion from byte positions. Deal explicitly with the spec's natural-number operations, branch targets and out-of-range PCs. |
| Compute | Relate signed `Int64` CU to its concrete representation. Treat nonpositive input as nonpositive. Never cast a negative budget to a huge unsigned one. |
| Frames | Map return PC, saved registers and any restored stack state. If the source permits nonempty frames, `exit` may continue by restoring one. |
| Memory | Map stack, input, heap and read-only data with bases, sizes, contents and write permissions. Prove each region's byte-array relation, including empty arrays. |
| Outcome | Preserve the exact tagged result, r0, full registers, remaining CU and final memory on success and failure. Keep PC and frames when visible or used to prove iteration. Explain any projection. |

### 5.4 Order of proof obligations

1. Start with a scalar conversion and array lookup. Prove the vector length and extensionality facts once. Show a single register update preserves the relation. Generalize from one index to all in-range indices.
2. Bind one complete eight-byte memory span. Relate each byte and little-endian reconstruction. Reproduce address formation, signed offset and wrapping exactly where specified. Check the complete span in one region. Include the last valid span and a crossing by one byte. A base-address check alone is insufficient.
3. Follow source precedence for overlapping regions. Check stack, input, heap and read-only data as specified for loads. Preserve write restrictions for stores. Prove no unintended changes on a successful store and the correct failure state on an invalid one. Avoid assuming non-overlap unless derived from the input domain.
4. State a one-step simulation. Under the relation, both sides continue to related states or both halt with related outcomes. Split instruction fetch, budget, overrun, decode, arithmetic, branch, memory and frame cases. Keep the exact charge location and any partial effects on failure.
5. Prove the step relation for each agreed encoding. Then factor the shared dispatch proof. Add coverage checks so extending an enum cannot silently fall into a default implementation.
6. Prove stability for extra fuel. If `cu ≤ 0` the next step halts. A continuing step consumed one unit, so `toNat(cu)` strictly decreases. Induction yields equal results for all `n ≥ toNat(cu) + 1` on the covered subset. The extra step lets the model report exhaustion itself. Keep that bound in mathematical naturals. The maximum positive signed value plus one cannot be stored in a signed 64-bit counter.
7. Lift simulation through iteration. Prove totality of the bounded pure core separately from the permitted platform aborts. Re-open this argument whenever syscalls, calls or a new metering regime can affect CU.
8. Specify request framing, rejection, exact output length, error tags and permissible I/O prefixes. Model successful completion explicitly. A run that prints an incomplete response and then stops has no usable success record.

### 5.5 What cannot be inferred at this pin

The upstream standalone bootstrap recheck path has stricter constraints than the inherited-axiom Rattle experiment. Inspect `rattle/bootstrap/recheck/recheck.sh` and `claim.sh`. The final listings are expected to have no axioms. The preliminary allowances do not cover `eps`. Selecting both kernels does not change those guards. Rechecking via a different backend may produce a different artifact. Record this as a separate limitation and try an axiom-free pure control if time permits. Never remove a guard to obtain a green status.

If a contract only describes normal return, report it as conditional. Inspect allowed aborts, stack and heap limits, host execution assumptions and I/O. Treat foreign integration and unproved assembly separately. A linked C wrapper, an unproved assembly build or a distinct optimized binary inherits no proof automatically. The upstream checker remains research software with known limitations. Keep this caveat with every result.

## 6. Make the first comparison meaningful

### 6.1 Lock the v3 scope

| Family | Primary bytes in hex | Minimum checks |
|---|---|---|
| add64 | `07 0f` | Immediate and register, sign extension, overflow, same source and destination |
| sub64 | `17 1f` | Underflow, operand order, register alias. Keep v2 immediate reversal as a version-specific test. |
| mov64 | `b7 bf` | Negative immediate, upper bits and unchanged neighbors |
| ja | `05` | Forward, backward, self-loop bounded by compute and overrun |
| jeq64 and jne64 | `15 1d 55 5d` | Taken and untaken paths, high bits, both operand forms |
| ldxdw and stxdw | `79 7b` | Full-width span, read-only region, boundary, address arithmetic, byte preservation |
| exit | `95` | Empty frames, restored frame when supplied, exhausted budget |

These 14 primary bytes describe the canonical initial set. Check any other encoding accepted by the translated decoder for the same instruction before claiming raw-byte coverage. Record disputed cases explicitly. Compare loader and verifier decisions before normalizing to decoded operations.

### 6.2 A minimal replay

Start at PC 0, v3, 11 zero registers, empty call frames and a fully specified initial memory map. Use little-endian eight-byte instruction slots. Preserve a complete state record even when the example does not access memory.

```text
b7 00 00 00 05 00 00 00    mov64 r0, 5
17 00 00 00 02 00 00 00    sub64 r0, 2
95 00 00 00 00 00 00 00    exit
```

The table contains predictions derived from the pinned semantics. Verify them before recording execution results.

| Starting CU | Expected outcome | r0 | Remaining CU |
|---:|---|---:|---:|
| 0 | Out of compute before move | 0 | 0 |
| 1 | Out of compute before subtraction | 5 | 0 |
| 2 | Out of compute before exit | 3 | 0 |
| 3 | Successful exit | 3 | 0 |
| 4 | Successful exit | 3 | 1 |

A comparison of only r0 would conflate three outcomes. Add a nonpositive CU case with an overrun PC to fix the priority between errors. Check a fetch with positive CU past the final slot directly in the pinned definition before deciding what is charged. Keep overrun, execution failure, out of compute, malformed bytes, unsupported version, unavailable output and host failure independent.

### 6.3 Reproduce the denominator

For the inspected Firedancer revision, the selected v3 file is `src/flamenco/vm/instr_test/v3/jump.instr`. Its 126 primary rows exercise 22 JMP32 bytes. The source labels are 39 ok, 40 err and 47 vfy. The intersection with the spike is zero, including the alternate exit candidate. The harness-added exit does not make the primary instruction eligible. These are source counts. They are neither executions nor a claim about the population of a separate test-vectors revision.

```sh
fd=$(awk '$1=="firedancer" {print $3}' PINS)
git -C vendor/firedancer ls-tree -r --name-only "$fd" -- src/flamenco/vm/instr_test/v3
git -C vendor/firedancer show "$fd:src/flamenco/vm/instr_test/v3/jump.instr" |
  python3 -B tools/phase0/coverage_v3.py
```

The expected diagnostic exit is 3, `NO_DIRECT_COVERAGE`. Exit 2 signals a broken input or an unrecognized snapshot. Check both the active file list and `test_vm_instr.c`. Do not hide this result with an unconditional shell success. A new pin needs a fresh audit. When the actual harness selects a different population, enumerate it independently and report both.

A specific decoder question remains. The pinned Lean decoder names `0x95` and `0x9d` as exit forms. Inspect the applicable Firedancer validation table, dispatch and version checks separately. Source text alone cannot establish runtime disagreement. Preserve the original bytes, profile and entry path. Distinguish a disagreement at admission from one in execution. If this turns into a potential production-client fault, stop public discussion and report privately to the owner.

### 6.4 Build a supplementary corpus

1. Keep the official suite name, selection, count and expected observations. Report discovered, parseable, eligible, executed, matched, mismatched, unsupported and unavailable cases. Make every exclusion explainable by ID. Do not count unexecuted cases as matches.
2. Define a separate development corpus such as `spike-v3-generated-v1`. Derive valid raw programs from the public contract, record a deterministic seed plus generator version and persist the exact case bytes locally. Include each primary byte as the instruction under test. Cover branch outcomes, negative and boundary inputs, metering and memory effects. Keep structural rejections separate.
3. Run independent adapters for the original Lean project and Firedancer on the same frozen cases. Do not use a translated definition as both a generator of expected answers and the independent comparison. Record what each adapter exposes. The examined instruction harness compares status and successful registers. It cannot establish equality of missing memory or compute outputs.
4. Hold out a separate corpus chosen by the evaluator. Freeze before candidate work. Record the selection digest and public methodology without giving a worker the held-out answers. Keep local artifacts available for authorized replay. Promote resolved development failures into regression recipes according to repository rules.
5. Require at least one directly eligible case per advertised capability before crediting its empirical coverage. Include positive and negative controls. A conformance suite and a proof provide different kinds of evidence. Neither silently fills a gap in the other.
6. If any proposed change would replace the existing Phase 0 target, ask the owner with the census, remaining comparison options and cost. A parallel corpus can inform the feasibility decision without rewriting the target.

### 6.5 Triage disagreements deliberately

Freeze exact raw input and references. Reproduce the discrepancy twice. Classify the earliest boundary where comparable data differs, then minimize while preserving the version, admission class, outcome pair, differing field and relevant first step. Keep parent and child IDs. A shorter example that fails for a different reason belongs to a new issue. If a suspected spec discrepancy remains, use `notes/spec-proposals/` subject to the private-report rule. Do not make the implementation choose whichever oracle happened to agree most often.

## 7. Define evidence an independent agent can replay

### 7.1 Separate records by lifetime

| Record | Stable inputs | Changes when |
|---|---|---|
| Case | Canonical program bytes, profile, entry state, complete environment and requested observation set | The execution question changes |
| Population | Ordered unique case identities, selection rules, versions and exclusions | The test population or inclusion rules change |
| Claim | Human-readable statement, formal target, imports and transitive definitions, scope, projections, assumptions and enforcement flags | What is being proved changes |
| Build | Source identity, pins, tools, flags, target, claim, checks, backend, binary digest and environment | An executable is rebuilt or provenance changes |
| Observation | Case ID, build ID, backend, host outcome, VM outcome, available fields, values and trace reference | A named artifact is run on a case |
| Comparison | Observation identities, comparator version, field mask, discrepancy details and replay information | A comparison is made under a different rule or new evidence |
| Board submission | Tested commit, context digest, commands, artifacts, limitations, costs and worker statement | A worker asks for a review or reports a blocker |

Do not insert an oracle answer, mutable path, date, host identifier or candidate code in the case ID. Keep raw cases recoverable behind each digest. Store the exact program bytes even for generated cases. Rebuilding from a seed alone can change output when a generator changes.

Choose a canonical encoding before allowing independent writers. A practical v1 profile uses a closed set of UTF-8 JSON fields with no duplicate keys, fixed lowercase hex for bytes and fixed-width unsigned machine words, and canonical decimal strings for signed CU. Reject unknown fields and invalid lengths. Keep all hash-covered symbolic names in a specified ASCII vocabulary. For unordered sets sort and reject duplicates. Preserve meaningful ordering for byte strings, register files, frames and traces. Publish cross-language test vectors for canonicalization, including zero, negative CU, the maximum word and reordered fields.

For new records, hash a domain and version tag followed by an unambiguous encoding of the fields. Do not rely on language-default string formatting. Keep the Git commit SHA alongside a digest of effective source, generated inputs and build configuration. If a dirty checkout is useful for development, label it as such and exclude it from promotion. One case can be evaluated by many builds. One build can be checked against many cases.

### 7.2 Return the smallest honest result

The following example is an illustrative comparison projection. It deliberately omits full provenance and cannot be submitted to the referee.

```json
{
  "schema": "comparison-preview-v1",
  "profile": "sbpf-v3-spike",
  "stage": "execution",
  "left": "rattle-interpreter",
  "right": "external-adapter",
  "requested": ["outcome", "r0", "cu", "memory"],
  "compared": ["outcome", "r0"],
  "equal": ["outcome", "r0"],
  "unavailable": ["cu", "memory"],
  "decision": "incomplete"
}
```

A user requesting CU cannot be told the policy passed based on equal r0. Compute a required observation mask before execution. Compare only mutually defined values and require all requested fields for a complete match. A real disagreement on a shared field remains visible even when other fields are unavailable. Track completeness and equality separately. Keep raw error codes and any approved normalization mapping. Never erase a verifier refusal by comparing only the executions that follow.

### 7.3 Translate the prototype into a real evaluator

The branch's `tools/phase0/evidence_check.py` is a small deterministic test of rule behavior. It compares an externally frozen policy with one supplied run record. It checks identities, cases, mandatory digests, axiom declarations, used dependencies and booleans. It can reject incomplete records. It cannot detect a worker lying consistently in both files. See `tools/phase0/README.md` for its deliberately narrow schema and test command.

A full evaluator must derive these facts. Authenticate the origin of the policy separately from the candidate. Build the executable in the evaluator's own environment. Calculate field hashes from actual outputs. Check the loaded dependency set against the reviewed allowance. Treat a missing dependency report as unavailable. Bind the case set to the approved population. Keep structural validation and proof verification as different gates.

## 8. Give the independent referee authority over promotion

### 8.1 Proposed runner design

Implement the smallest working proof runner in a separate protected addition following current repository instructions. Keep the existing result reader and score formats compatible. Review evaluator logic independently of any candidate it will judge. A worker may run the same commands locally for feedback. It has no authority to mark an official check as passed.

1. Resolve the candidate once to a full SHA and inspect its diff. Reject unexpected changes to claims, tools, pins, policy, ledger or test selection pending review. Inventory all proof targets, including the target the intended executable actually depends on.
2. Prepare a fresh, isolated build with the active pin and clean generated inputs. Disable imported caches. Record the current Rattle checkout, toolchain, target platform, flags, backend, checker and dependency identity. Treat test inputs and worker build scripts as untrusted. Use a disposable environment when reviewing changed build logic.
3. Assign a fresh run ID and isolate the output directory. A pending or failed run must not expose a success file from an older run. Preserve previous accepted evidence separately. Inspect all effective flags, including those passed through wrappers. Refuse unproved, filtered, skipped or foreign-linked builds for an executable claim they cannot support.
4. Capture the status of every subprocess. A previous `NAME.verdict` can survive a failed build. Verify successful completion before reading or moving an output. Record the literal verdict, target, theorem, approved axiom set and reported dependencies. Bind the reviewed binary digest to the artifact that gets executed.
5. Confirm the program starts, completes expected requests and correctly rejects malformed ones. Run the full eligible frozen population and an independent holdout. Log timeouts, partial writes, crashes, decode failures and disagreements explicitly. Repeat a fixed sample to compare canonical outcomes.
6. Assemble an immutable per-run record. Validate completeness **before** projecting the result into existing scoreboard files. Use a temporary location and atomic publication on the same filesystem. Bind the published result set to one source revision and run ID. A cache keyed solely by Rattle commit cannot distinguish two different candidate builds.
7. For a successful proof projection follow the exact format expected by `referee/score.sh`. At the reviewed pin the proof summary includes `rattle=<full active commit>`, `clean=yes` and `checked=yes` in `referee/results/proofs.result`. Never create this summary by hand. Keep machine-specific files out of Git.
8. Run `referee/score.sh --ratchet`. Verify case membership, observations and semantic claims independently of the counts. Check every previously accepted metric. A held floor without an improvement is insufficient for a new product promotion. The contribution policy distinguishes documentation and tooling from scored work. Missing baselines require owner-reviewed initialization. Never lower the floor automatically.

### 8.2 Failing controls required before relying on the runner

| Deliberate change in a disposable run | Expected behavior |
|---|---|
| Break a proof after a good build and leave the old verdict | Reject the failed invocation and expose no new success |
| Replace a binary after the build | Reject the digest mismatch before crediting observations |
| Keep the Rattle pin but change implementation or contract definitions | Recompute identity and require fresh evidence |
| Replace one passing case with a different passing case | Detect the changed population even though counts match |
| Drop CU, memory or an error path | Reject the missing required field or changed scope |
| Empty population, duplicate case or unknown outcome | Reject or report insufficient coverage, never a pass |
| Broaden the axiom allowance or omit dependency output | Stop for review, retain the previous accepted result |
| Time out after writing only part of the response | Record a host failure and retain no complete VM answer |
| Optimize a case by skipping behavior | Reject the changed outcome before considering speed |
| Interrupt publication between suites | Expose no mixed run as a coherent completed result |

### 8.3 Keep failure categories actionable

`blocked` means there was insufficient comparable evidence. `mismatch` identifies an actual difference in available values. `regression` requires a defined comparison with an approved baseline. `no_change` records equal behavior without a measured improvement. `candidate` means eligible for human or authorized review. The official process alone determines acceptance. Publish reason, scope, input identity, first divergent observation and a replay recipe. Preserve the last fully assessed snapshot as a historical record even when the current build fails.

## 9. Build the engine that makes later work cheaper

### 9.1 A small custom layer is enough

Use Rattle for implementation, contracts, proof obligations and the compiler path. Keep the service that selects work, records evidence and coordinates review outside the trusted semantics. The first version is ordinary files and deterministic commands. A model can suggest a task or a proof. The fixed claim, independent check and deployment decision remain distinct.

```mermaid
flowchart TD
    G["Owner-approved scope"] --> B["Contract board"]
    B --> W["Ubuntu worker"]
    W --> P["Candidate and evidence"]
    P --> R["Clean referee"]
    R --> D{"Review"}
    D -->|Repair| F["Failure class and replay"]
    D -->|Accept| L["Shared proof or tool"]
    F --> B
    L --> W
    D -->|Scope change| G
```

Implement three cycles with different costs.

| Cycle | Trigger | Work | Persistent output |
|---|---|---|---|
| Local | Edit or failed proof | Recheck the smallest affected obligation, inspect the first useful diagnostic, try a bounded repair | An attempt record and a concrete next hypothesis |
| Ticket | Complete candidate | Rebuild from clean, run comparisons, measure, review and preserve one reusable contribution | A tested revision, an evidence record, a disposition and a cost row |
| Portfolio | Several comparable tickets or significant toolchain change | Compare cost cohorts, replay earlier cases, review flaky checks and reprioritize shared work | A documented reason to keep, change or retire a tool or strategy |

### 9.2 What to extract

Start with recurring high-cost boundaries, such as natural-number conversions, modular arithmetic, signed immediates, array extensionality, unchanged bytes outside a store and PC/CU bookkeeping. Search the pinned library and local bindings before adding a theorem. When two consumers need the same fact, define the smallest useful shared statement. Name its assumptions, dependency list and source. Replace the local duplication and recheck both consumers.

For a failed proof, retain a compact record of the goal shape, pinned tools, relevant types, cause, failed approach, successful repair, check time and the commit of a second use. Normalize local variable names only for search. Never turn a matching fingerprint into evidence that the new goal is solved. Retrieve a lemma by name, type, scope and version. Apply it and rerun the checker. Remove low-value index entries when their consumers disappear.

Maintain a small failure taxonomy. Separate missing facts from state invariants, incorrect semantics, proof-search cost, tooling, translation, environment, invalid inputs and incomplete observations. Count time lost, repeat occurrences and downstream work waiting on the same cause. Keep a counterexample only when it can be reproduced under its original assumptions.

### 9.3 Task selection

1. A stop condition, approved trust review or unresolved semantic change takes precedence.
2. Restore clean checks if the baseline broke. Then close the earliest unresolved phase obligation. Keep coverage and validity ahead of performance.
3. Within the eligible group, prioritize a shared failure when the expected downstream saving exceeds the cost of factoring and rechecking. Document the estimate. If there is little evidence, prefer the smallest experiment that resolves a decision.
4. Give the worker a fixed objective and freedom to try alternate implementations. Before an attempt budget is exhausted, decide whether the current approach is producing new information. Repeated identical failures justify a different decomposition or escalation.
5. At the end of the contract, record a new lemma, a playbook entry, a tool improvement or a reproducible failure. Give each one an identified next consumer and later record whether it was actually reused.

For example, a register update proof and a store proof may both need preservation at unrelated indices. Measure the local proof effort first. Generalize a common extensionality fact only if its types and index hypotheses truly match. Compare the second consumer's time, recheck cost and dependency footprint to the original approach. Charges for failed generalization still count.

### 9.4 When to automate more

Add a generated index only after repeated manual searches. Add a local queue when independent work regularly waits on scheduling. Add workers only after the active phase and repository mode allow it, with separate worktrees and private build outputs. Merge common lemmas before downstream changes. Keep the evaluator isolated. Never treat multiple workers repeating the same error as independent corroboration.

Do not start a new proof language, a parallel SVM semantics, an autonomous promotion system or a model-training project as a prerequisite to the first replay. A scheduler should expose proposed ranking, dependency and cost assumptions. Retain the simple manual workflow as the fallback and as the comparison baseline.

## 10. Measure whether the loop is accelerating

### 10.1 Preserve history, correct the interpretation

Keep the existing nine-column cost ledger. Use real tabs. Record date, ticket, phase, short Rattle commit, obligations closed, attempts, active minutes, clean seconds and a note. Include failed and abandoned work. Do not count a synthetic unit test as a theorem. Mark non-proof engineering explicitly. The report at `be7f639` classified every zero-proof row as abandoned. The revised label counts rows with no proof closures. Separate completed tooling from abandoned proof attempts in analysis.

At `be7f639` the four recorded rows total 78 minutes and 36 counted items. That is roughly 2.17 minutes per item. Removing the 23 hand-written specification examples yields 70 minutes over 13 items, roughly 5.38. The two arithmetic binding rows alone yield 55 minutes over 12, roughly 4.58. These aggregates describe different kinds of work. They cannot establish acceleration. Preserve the existing report as a diagnostic.

Use a separate, backward-compatible attempt log if needed. Include an immutable task ID, obligation family, original start revision, model/tool versions, fresh versus warm environment, treatment, operator minutes, waiting time, CPU time, proof attempts, first useful diagnostic, verdict, timeout, dependencies reused, regression costs and final revision. Record effort once, even if the same work closes multiple cards.

### 10.2 First controlled trial

The following is a proposed experimental design, separate from official thresholds.

- Freeze 24 representative tasks before testing the tool, six each for arithmetic, memory, control flow and diagnostic or replay work. Include tasks that require more than an example evaluation. Group equivalent variants to prevent held-out leakage.
- Define success per task before seeing the output. Freeze target statements, coverage masks, active pins, checker, model and effort limit. Keep a separate holdout. If the project cannot support this many independent tasks, report a pilot with the actual count.
- Compare the current playbook with one change, such as indexed retrieval of previously reviewed lemmas. Use the same starting source and comparable budgets. Run separate fresh contexts, randomize order and balance the first treatment across families. Do not expose one attempt's solution to the other.
- Measure completion within budget, total cost including failures divided by accepted tasks, median paired effort for jointly solved tasks, edit-to-verdict time, clean-check cost, human review time, regressions and held-out behavior. Show blocked and censored tasks explicitly. If neither arm completes any task, cost per acceptance is undefined.
- Charge tool construction and upkeep separately, then include them in the break-even estimate. A ten-minute saving on each of six future uses pays for an hour of work only if maintenance and extra checks cost nothing.
- Report sample sizes, family-level results, uncertainty and observed tradeoffs. Use paired resampling or a simple paired win/loss table when samples are small. Do not hide a lower success rate behind faster successful attempts.
- Retain a new method only if the relevant outcomes hold, trust is unchanged and independent work shows a useful cost reduction. Repeat on a fresh set before claiming sustained acceleration. If results are flat, invest in the most expensive recurring failure family before widening scope.

### 10.3 What to show the owner

Publish a short before-and-after table by task family. Show cost per independently accepted task, completion rate, recheck time, cumulative construction costs and useful repeat consumers. Include an example that became easier and an example that did not. Distinguish improvements from faster hardware, warmer caches, a different model, a narrower claim, a new upstream pin and better local tooling. Each has a different decision attached to it.

## 11. Offer a useful interface to other agents

### 11.1 Start with one local command surface

These are proposed interfaces. Only advertise commands once implemented and exercised by a second consumer. Begin with a simple local executable and machine-readable output. Keep deterministic behavior and explicit errors available without an LLM.

| Proposed operation | What the caller supplies | What the tool returns |
|---|---|---|
| `capabilities` | Optional profile name | Available versions, supported encodings and stages, build and claim IDs, observations and limits |
| `replay` | Canonical case or immutable case ID and backend selection | One observation, tagged outcome, available fields, binary identity and reproduction information |
| `compare` | Case, explicit backends or existing observations and required mask | Agreement, differences, missing observations, first comparable divergence and provenance |
| `minimize` | Reproducible disagreement plus target predicate and resource limit | A smaller case, retained predicate, parent ID, attempted reductions and replay recipe |
| `assert` | Named execution observation and versioned predicate | Satisfied, violated, unsupported or incomplete, with the relevant field names |

Start with local files. Use one well-defined request per invocation, structured output on stdout and human diagnostics on stderr. Reserve distinct command-level errors for invalid requests, unavailable implementations, timeout and internal failure. A successfully observed VM error is a legitimate result. A process crash is a separate event. Keep a stable field for schema version and reject incompatible versions explicitly.

### 11.2 First agent journey

A contributor asks why input A executes successfully for three units and fails for two. The tool returns exact version, program digest and available observations. Replaying the two cases shows the same r0 and different exit causes. The comparison points to the missing unit for the exit instruction. The contributor adds a regression with the outcome and CU mask. A second agent can repeat it in a fresh checkout.

A second contributor changes a byte-store helper. Replaying the original population detects a change outside the intended eight-byte span. The contributor minimizes it, fixes the helper, extracts a preservation lemma and rechecks the whole population. The next failure is cheaper to explain because the observation format, reduction procedure and lemma are reusable. Measure that difference.

### 11.3 SDK, tool integrations and trust labels

After two independent consumers agree on the wire format, add one thin SDK that validates the schema and invokes the same command. Generate types from the approved schema when useful. Keep reference examples and golden response tests. Add an MCP interface only when there is real demand. Limit the first interface to named data operations with bounded resource use. No arbitrary shell, network, credential access or file paths chosen by the model.

Display scope separately from evidence. A useful response can say “v3 subset, decoded execution, Rattle artifact identified, library theorem checked, adapter tested, original Lean comparison complete, Firedancer CU unavailable.” Never compress those statements into a universal verified flag. A result digest supports reproducibility. It cannot establish that a remote service actually executed a binary.

Use bounded input sizes, instruction and wall-clock limits, isolated execution and explicit cancellation. Keep private account data and sensitive traces local by default. Do not require wallet access. The service can later evaluate a proposed transaction against supplied state as an offline operation. A policy over a simulated outcome does not guarantee inclusion, state freshness, profitability or a future chain result.

## 12. Expand into the runtime in controlled steps

### 12.1 Preserve the interpreter as a reference

Keep the simple interpreter runnable as new execution paths arrive. For each version, derive a matrix of legal instruction bytes, immediate behavior, verifier restrictions, alignment, feature switches and metering. Track translation, admission and execution separately. Add a case to each side of every version boundary. Re-run v3 before adding a new version. Reuse one authoritative definition per concept.

The Phase 1 reference counts of 2,827 `instr_test` and 380,000 `vmdiff` are comparative context from `referee/targets.tsv`. Use the actual pinned populations at run time. Report changes in generators, inclusion rules and feature sets as population changes. Record executable hashes for every backend.

### 12.2 JIT decision and proof plan

Measure repeated execution demand first. For a program reused N times, a useful initial bound is N multiplied by the interpreter time saved per execution, compared with compilation, validation and cache-management cost. Include cold starts, eviction, hit rates and tail latency. This helps prioritize optimizations without deleting the existing Phase 2 objective.

Start with one straight-line block. Relate guest registers, memory, code locations, PC and CU to the x86 state at entry and exit. State preservation of memory outside allowed writes. Extend to branches, loops, errors, helper calls and returning into the runtime. Prove the executed bytes correspond to emitted bytes. Track code relocation, host ABI, permissions and any foreign helper. Separate the proof of a function that generates bytes from the proof that those bytes implement sBPF.

Order optimizations by measured benefit and proof cost. Keep a disable switch and the preceding implementation for paired comparison. Include workloads from the pinned context and separate held-out programs. Publish compile-only, first-run, steady-state and full replay times. Report fallback frequency. A result obtained by skipping validation, metering or error paths fails the semantics gate.

### 12.3 Loader and host boundaries

Give every effectful boundary a table of accepted inputs, observable outputs, errors, state reads, state writes and cost. Relate guest pointers to complete spans and review ownership at the boundary. Test short buffers, wrong alignment, absent state and feature mismatches. Keep a host library outside a proof until a checked relation or explicitly approved assumption covers it. Preserve the separate C integration test.

For Phase 3 specification selection, compare candidate runtime definitions on supported features, versions, observable precision, licensing, maintainability, reproducibility, trust and expected proof cost. Use one common sample workload. Write the decision with unresolved gaps, migration costs and a fallback. Preserve the existing separation from the external AGPL oracle.

### 12.4 Transactions and blocks

Introduce immutable input snapshots with hashes for account bytes, owners, balances, executable flags, program data, slot or epoch, feature activation, sysvars and other relevant context. State the capture method and freshness. Model aliasing and account privileges across CPI. Separate fees and other retained effects from state rolled back after failure. Report missing dependencies instead of consulting a live endpoint silently.

For blocks, reproduce the serial path before parallel work. Compare bank hashes at each slot, locate the earliest differing transaction and preserve the minimal authorized snapshot needed for diagnosis. Check equivalence under the same inputs, feature rules, ordering and cost model. Measure end-to-end slot time separately from per-instruction throughput. Keep deployment, voting, networking and production claims outside the replay project until separately authorized.

## 13. Work breakdown and next actions

### 13.1 Execute the current ticket

The following is the initial work breakdown. The live `board/contracts.json` takes precedence over this snapshot for sequencing. Repository rules and owner decisions always take precedence over the board.

#### P0-01 · Establish the build and proof baseline

Restore the exact active toolchain without interfering with an existing build. Check the host, active checkout, bootstrap exit status, smoke test, x86 model and exprc. Record the original Lean build separately.

**Evidence to return** — Record the tested revision, clean commands, claim of the example, artifact identity, elapsed time and any failure. A partial build is a partial result.

#### P0-02 · Measure real v3 test coverage

Give the spike an honest denominator while the bootstrap runs. Inspect the pinned runner and all selected v3 files. Count rows, primary bytes, exclusions and observations. Keep generated cases separate.

**Evidence to return** — Report the primary-opcode intersection and use NO_DIRECT_COVERAGE when empty. Give the missing comparisons a separate plan. Never record a pass for no cases.

#### P0-03 · Bind a Rattle add64 contract

Close question B at the implementation boundary. Reproduce the translation and bindings. Mount ml before Binding. Prove a real Rattle add64 function against translated evalAlu64 for all operands, including wraparound.

**Evidence to return** — Full build succeeds. Preserve the claim, allowed versus reached axioms, clean time, failing implementation control and exact artifact identity. Explain any limits on executable coverage.

#### P0-04 · Prove the state and memory relation

Turn the arithmetic bridge into reusable machine-state lemmas. Relate registers, PC, signed CU, frames and the four regions. Prove full-span little-endian load/store, correct failure and preservation outside the write.

**Evidence to return** — State preconditions explicitly. Show two consumers of a shared lemma, one successful access, one bounds failure and unchanged bytes outside the span.

#### P0-05 · Prove one-step equivalence

Cover every agreed v3 form and preserve failure behavior. Cover the 14 agreed encodings, CU and PC precedence, branches, jumps, memory and both exit paths. Separate the decoder from decoded execution.

**Evidence to return** — Attach a coverage map from each form to the checked theorem, dependency audit and negative controls. State what happens to every unsupported input.

#### P0-06 · Lift the step proof to a run

Resolve question A at the level of the stated interpreter contract. Prove iteration and fuel stability for all n at least toNat(cu)+1. Bind final observations, panic, abort, termination, and input/output assumptions.

**Evidence to return** — Give the exact claim, clean verdict and hash of the binary actually run. Explain every open gap through the executable. A conditional or library-only result stays partial.

#### P0-07 · Replay across independent implementations

Distinguish comparison coverage from theorem coverage. Run eligible official cases and a separately named, nonempty v3 corpus. Compare original Lean, the identified Rattle output and Firedancer within explicit masks. Preserve holdouts.

**Evidence to return** — Report counts per population and field, disagreements, unavailable observations, one replay recipe and a negative control. No silent exclusions or substitution of suites.

#### P0-08 · Rebuild and score independently

Have the referee reproduce the result without trusting the worker. Use an isolated clean rebuild, active pin and full proof target. Follow the existing protected commit procedure. Exercise stale, empty and failing controls.

**Evidence to return** — Review the runner diff, command statuses, source and executable identity, clean time, result freshness and ratchet. Keep failed checks out of passing result files.

#### P0-09 · Deliver the owner decision packet

Make the go or no-go decision possible. Write notes/phase0-report.md with A and B, theorem scope, costs including failures, trust, differential coverage, caveats, open decisions and recommendation.

**Evidence to return** — Push the report, stop and await the owner. On any earlier stop condition write the report immediately even if this card is locked. A review cannot start Phase 1.

### 13.2 Make a meaningful commit at each boundary

| Candidate change | Keep together | Keep separate |
|---|---|---|
| Bind arithmetic | Contract, implementation, proof, explanatory comment and tests | Any change to the translated spec |
| Bind memory | State mapping, region facts and span examples | Loosening an alignment or address rule |
| Extend the interpreter | Instruction implementation, step cases and comparison recipes | An unrelated performance pass |
| Add a harness adapter | Input mapping, field availability, typed failure and round-trip tests | Changes to the official acceptance policy |
| Add the proof runner | Protected new runner and negative controls under the repository process | Candidate feature, change to a target, lowering the ratchet |
| Improve agent productivity | One reproducible technique and paired evidence | Simultaneous model, pin and task changes |

When work is separable, write a ticket in the existing format and follow the claim rules. Keep later-phase proposals in this guide until the owner advances the phase. Never create claimed work for a different agent. A stale claim needs the current repository release procedure.

### 13.3 Suggested instruction for the Ubuntu agent

> Continue your current Phase 0 feasibility ticket. Read the active instructions, owner decisions and state. Reconcile your live build before starting anything. Inspect the contract board and choose the first unresolved action that can run now. If bootstrap is busy, do the primary-opcode census. If ready, reproduce the baseline and prioritize the real Rattle add64 contract. Preserve the translated source of truth, the three approved inherited axioms, signed CU, fuel stability, errors and all defined inputs. Record the tested SHA, claim, dependencies, exact checks, failures, time and one reusable contribution. Submit evidence at meaningful checkpoints and continue within scope. Stop for an unapproved assumption, an applicable stop rule or the final report. Do not promote your own work or start Phase 1.

## 14. Stop rules, report and recovery

### 14.1 Respect the feasibility window

Stop and report if the bootstrap cannot be completed, if the theorem remains open after about three working days of effort following bootstrap, or if completing it would need an unapproved assumption. Record the actual completion time of bootstrap and the relevant effort. The clock is not reset by a new branch, board, planning exercise or retry. Follow the host check and any additional standing stop rule as written. A failed experiment still deserves a reproducible outcome.

When the system may require a narrower claim, write the original statement, the precise obstacle, a minimal counterexample or failing obligation, attempted fixes and consequences. Do not adopt a narrower statement as a success. Keep potentially sensitive client findings out of public files and escalate them privately. For an ordinary negative feasibility result, preserve the last known good revision and state what a future attempt would require.

### 14.2 Contents of the actual Phase 0 report

Write `notes/phase0-report.md` only for the decision checkpoint or a stop. Its existence pauses this board. Use the following headings in the report itself.

1. **Decision requested.** Go, no-go or unresolved. Give the reason and the exact scope of the request. An agent recommendation is distinct from owner approval.
2. **Scope and revision.** Active pins, source SHA, Linux host capabilities without identifiers, approved patches and tested artifact digests.
3. **Question A.** State the strongest result reached, the remaining gap, full proof status, exported theorem, runtime assumptions, termination, resource behavior and observable outputs.
4. **Question B.** Distinguish original Lean build, reproducible translation, two kernel checks, binding lemmas, Rattle contract and executable path. For each give exact evidence or the failure.
5. **Coverage and disagreement.** Present the official population, exclusions, eligible cases, outcomes, generated comparisons, independent holdout, per-field masks and unresolved semantic questions.
6. **Trust.** Summarize Rattle limitations, T1, T2–T4, actual dependency reports, project rows, host assumptions, foreign integration and unchecked boundaries.
7. **Costs.** Per-function attempts and active minutes, failed work, bootstrap and clean time, edit latency, maximum resource use if measured, retry reasons and reusable contributions.
8. **Reproduction.** Minimal clean commands with required inputs, expected statuses, negative controls and how a second agent can check the result without the original cache.
9. **Next decision.** State the smallest useful next action, what would change the recommendation, protected review items and unresolved owner questions. Push under the current rules, then stop.

### 14.3 Recovery scenarios

| Symptom | First response |
|---|---|
| A previous success appears after a failed check | Quarantine that run, inspect action status and output root, reproduce from a new clean location |
| The toolchain pin or public theorem changed | Separate the revisions, invalidate derived evidence, re-audit dependencies and run the approved update process |
| The checker accepts a deliberately wrong implementation | Stop promotion. Check whether the proposed mutation actually contradicts the contract, then isolate the tool or specification issue |
| The board appears green but clean evidence is missing | Treat it as a coordination record, freeze any advancement and request a verified run |
| Another worker has pushed concurrently | Re-read state, claims and changed source. Reconcile without force-pushing. Test the integrated revision |
| All official v3 cases are ineligible | Report zero direct coverage, run the separate comparison plan and request a decision if the official target must change |
| A performance result cannot be repeated | Hold the optimization, compare matching environments and publish the variability |
| Check time dominates worker time | Measure dependency invalidation, split independent obligations, then compare targeted and full check times without changing what counts |

### 14.4 Version upgrades

Use a separate candidate checkout and the existing upgrade procedure. Review upstream changes, record affected assumptions and retest every proof and suite without sharing imported caches. Compare edit latency, clean time, runtime and output equivalence. Preserve both version identities. A patch to the logic, checker or compiler raises a trust question and requires the prescribed owner approval. If a new upstream capability removes a known limitation, explain the new opportunity and the evidence needed to revise the plan.

## 15. Pinned reading map and limits

Start with these source locations. The project links describe the inspected base. Compare newer commits before relying on historical statements. The implementation plan, board, example budgets and proposed experiments are engineering guidance. Evidence must come from actual builds and comparisons.

| Decision | Primary sources |
|---|---|
| Scope, authority and status | [project instruction set](https://github.com/veryvanya/rattle-svm/blob/be7f6392400032317a019e57e5f1efc50e2ca4d4/AGENTS.md) · [owner decision](https://github.com/veryvanya/rattle-svm/blob/be7f6392400032317a019e57e5f1efc50e2ca4d4/notes/owner-decisions.md) · [Project pins](https://github.com/veryvanya/rattle-svm/blob/be7f6392400032317a019e57e5f1efc50e2ca4d4/PINS) · [state at the reviewed revision](https://github.com/veryvanya/rattle-svm/blob/be7f6392400032317a019e57e5f1efc50e2ca4d4/notes/STATE.md) |
| Trust, translation and bindings | [trust ledger](https://github.com/veryvanya/rattle-svm/blob/be7f6392400032317a019e57e5f1efc50e2ca4d4/ledger/TRUST.md) · [translation procedure](https://github.com/veryvanya/rattle-svm/blob/be7f6392400032317a019e57e5f1efc50e2ca4d4/spec/TRANSLATION.md) · [arithmetic bindings](https://github.com/veryvanya/rattle-svm/blob/be7f6392400032317a019e57e5f1efc50e2ca4d4/native/binding/src/Alu.antt) · [draft spike theorem](https://github.com/veryvanya/rattle-svm/blob/be7f6392400032317a019e57e5f1efc50e2ca4d4/notes/spike-theorem.md) |
| Current evaluation | [score.sh](https://github.com/veryvanya/rattle-svm/blob/be7f6392400032317a019e57e5f1efc50e2ca4d4/referee/score.sh) · [referee README](https://github.com/veryvanya/rattle-svm/blob/be7f6392400032317a019e57e5f1efc50e2ca4d4/referee/README.md) · [loop report](https://github.com/veryvanya/rattle-svm/blob/be7f6392400032317a019e57e5f1efc50e2ca4d4/tools/loop-report.sh) · [phase plan](https://github.com/veryvanya/rattle-svm/blob/be7f6392400032317a019e57e5f1efc50e2ca4d4/ROADMAP.md) |
| Rattle contracts | [Guide](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/GUIDE.md) · [reference](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/REFERENCE.md) · [exprc](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/examples/exprc/README.md) · [zlib shared claims](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/examples/zlib/common/specs/Claims.antt) · [decompressor](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/examples/zlib/decompress/src/main.rt) |
| End-to-end proof | [IsVerified](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/logic/guarantees/README.md) · [IsBuiltFrom](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/compiler/backend/codegen/specs/Program.antt) · [MeetsClaim](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/compiler/backend/refinement/linux/specs/Claim.antt) · [detailed compiler guarantees](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/compiler/backend/refinement/DETAILS.md) |
| Platform and trust limits | [Rattle version and platform limits](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/README.md) · [Threat model](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/THREAT_MODEL.md) · [AnTT trust scope](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/docs/overview.md) · [AnTT's native extensions](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/docs/native-extensions.md) |
| Toolchain and independent recheck | [Bootstrap](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/bootstrap/README.md) · [bootstrap recheck script](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/bootstrap/recheck/recheck.sh#L164) · [claim loader](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/bootstrap/recheck/claim.sh) · [Recheck design](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/bootstrap/recheck/README.md) |
| Build organization | [tests/outside](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/tests/outside/MODULE.bazel) · [rattle_logic](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/bazel/proofs.bzl) · [Bazel rules](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/bazel/rules.bzl) · [slow-checks.md](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/docs/slow-checks.md) |
| Raw bytes and admission | [Lean decoder](https://github.com/aeyakovenko/lean-svm-jit/blob/ec0f91e5554dedd1ac675e524960830e1af5ca2e/LeanSvmJit/Sbpf.lean#L435) · [verifyProgram](https://github.com/aeyakovenko/lean-svm-jit/blob/ec0f91e5554dedd1ac675e524960830e1af5ca2e/LeanSvmJit/Sbpf.lean#L510-L571) · [Firedancer validation table](https://github.com/firedancer-io/firedancer/blob/1cebc9c1da1c3f52749baf2c370846766d490089/src/flamenco/vm/fd_vm.c#L196-L200) · [dispatch table](https://github.com/firedancer-io/firedancer/blob/1cebc9c1da1c3f52749baf2c370846766d490089/src/flamenco/vm/fd_vm_interp_jump_table.c) |
| State, memory and metering | [VmState](https://github.com/aeyakovenko/lean-svm-jit/blob/ec0f91e5554dedd1ac675e524960830e1af5ca2e/LeanSvmJit/SbpfSem.lean#L139-L151) · [reference region priority](https://github.com/aeyakovenko/lean-svm-jit/blob/ec0f91e5554dedd1ac675e524960830e1af5ca2e/LeanSvmJit/SbpfSem.lean#L47-L123) · [stepInsn](https://github.com/aeyakovenko/lean-svm-jit/blob/ec0f91e5554dedd1ac675e524960830e1af5ca2e/LeanSvmJit/SbpfSem.lean#L356-L376) · [exit](https://github.com/aeyakovenko/lean-svm-jit/blob/ec0f91e5554dedd1ac675e524960830e1af5ca2e/LeanSvmJit/SbpfSem.lean#L470-L489) |
| Arithmetic witness | [swapSubImm](https://github.com/aeyakovenko/lean-svm-jit/blob/ec0f91e5554dedd1ac675e524960830e1af5ca2e/LeanSvmJit/Sbpf.lean#L46-L48) · [evalAlu64](https://github.com/aeyakovenko/lean-svm-jit/blob/ec0f91e5554dedd1ac675e524960830e1af5ca2e/LeanSvmJit/SbpfSem.lean#L223-L228) · [binding table](https://github.com/veryvanya/rattle-svm/blob/be7f6392400032317a019e57e5f1efc50e2ca4d4/native/binding/README.md) |
| Conformance | [Firedancer runner](https://github.com/firedancer-io/firedancer/blob/1cebc9c1da1c3f52749baf2c370846766d490089/src/flamenco/vm/test_vm_instr.c#L617-L662) · [jump.instr](https://github.com/firedancer-io/firedancer/blob/1cebc9c1da1c3f52749baf2c370846766d490089/src/flamenco/vm/instr_test/v3/jump.instr) · [pinned fixture repository](https://github.com/firedancer-io/test-vectors/tree/b69ffda57cc9032162d548ec93c1ba5eb088dcd2) · [Asymmetric Research's pinned comparison report](https://github.com/asymmetric-research/lean-svm/blob/23b1d07a9cd711a4a6f90e971d9ef19cdd4f9dd4/docs/STATUS.md) |

The immediate deliverable is a narrow, reproducible execution result with a truthful explanation of its limits. The long-term objective is to make each new result easier to produce and independently check. Keep those two questions visible, measure them separately and let the evidence determine when to expand.
