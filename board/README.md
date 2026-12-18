# Phase 0 contract board

**Goal** — obtain a credible executable result for the agreed v3 subset and a decision on cost. [Standing rules](../AGENTS.md) and [owner decisions](../notes/owner-decisions.md) govern the work. These planning cards subdivide [the existing ticket](../tickets/phase0-feasibility.md). Keep its current owner and branch. A card is a work request, distinct from a mathematical contract in Rattle.

[Agent handoff and setup](HANDOFF.md) · [Shared issue #2](https://github.com/veryvanya/rattle-svm/issues/2) · [Proposed application bridge](../docs/PERCOLATOR.md)

## Start here on Ubuntu

```sh
python3 -B tools/board.py
python3 -B tools/board.py --json
python3 -B tools/board.py --template P0-01
```

Run these from a reviewed checkout. Read the current state, check the active build and reconcile any work already done before starting. Reuse existing evidence that still matches the current source. No duplicate bootstrap or new ticket claim is needed for the current holder. If the compiler is busy, take the independent census. If a stop condition has been reached, write the report now.

| ID | Deliverable | Depends on |
|---|---|---|
| P0-01 | Establish the build and proof baseline | Independent |
| P0-02 | Measure real v3 test coverage | Independent |
| P0-03 | Bind a Rattle add64 contract | P0-01 |
| P0-04 | Prove the state and memory relation | P0-03 |
| P0-05 | Prove one-step equivalence | P0-04 |
| P0-06 | Lift the step proof to a run | P0-05 |
| P0-07 | Replay across independent implementations | P0-02, P0-06 |
| P0-08 | Rebuild and score independently | P0-06 |
| P0-09 | Deliver the owner decision packet | P0-07, P0-08 |

[contracts.json](contracts.json) sets each goal, work item, dependency and evidence request. Card order breaks ties. The board reports everything actionable. If a higher item is waiting on a long build, work on the next independent item. A dependency permits exploratory follow-on work once the parent is submitted. Acceptance waits for parent acceptance. Preserve the current proof and cost priorities.

## Operating agreement

- **Owner** decides assumptions, pins through the existing process, scope, rule changes, phase decisions and releases. The owner can stop the run at any time.
- **Planner and reviewer** maintain the roadmap and criteria, compare new evidence with the fixed claims, and give the next bounded objective. Check pushed work and both upstream repositories hourly and on request. Use the handoff only for material updates.
- **Ubuntu worker** selects implementation, proof decomposition, tactics, tests and local iteration. It submits evidence. It never reviews its own submission, edits criteria to clear a task or promotes a result.
- **Independent referee** reproduces official results from a clean checkout. Only the approved referee affects the scoreboard. No board operation runs a submitted command or writes a result.

The board is a coordination aid. File ownership is conventional unless enforced separately. A shared GitHub identity cannot authenticate which agent wrote a file. Review the diff against the last owner-approved version, including rules, scripts, tests, policy and board. A changed criterion, forged review or missing record invalidates any apparent progress until reconciled. The board alone does not verify a commit, a proof, a binary or a check result.

## Submit a checkpoint

1. Test a specific clean revision. Keep a failed attempt in the cost history. Work locally between submissions. Push once per meaningful checkpoint under the repository workflow. If the code is committed at A, use A in the later evidence commit B. Avoid a self-referential commit ID.
2. Print `python3 -B tools/board.py --template P0-01` for the relevant ID. Copy the JSON to **a temporary file outside the repository** and fill it in. Never redirect over the current record, as the shell truncates files before launching the command.
3. Set `state` to `submitted` for a complete worker result, `blocked` for a local problem, or `stop` when a standing stop rule applies. Use the full tested commit. Supply a factual summary, check commands with statuses, artifact descriptions or digests, precise limitations and a cost-row reference or in-progress effort. No raw logs, user or machine details, fixture payloads or binaries. Keep the generated context unchanged.
4. Put the record at `board/submissions/ID.json`, creating the directory if needed. Validate with `python3 -B tools/board.py --json`. Check the diff and push following the existing rules. Keep historical revisions in Git. Source changes after A require a new review of affected results.
5. Continue on ready work in Phase 0. If a reviewer asks for changes, repair and submit a new revision. A stop, the final submission or a Phase 0 report takes precedence over this queue. Do not wait to write the report because a card is blocked. Do not continue past a stop by deleting records.

## Review pushed evidence

Separate advisory signals from formal reviews. Inspect the shared branch and active worker commits, compare the tested SHA to the current tree, check evidence and statements, and review relevant policy and evaluator changes separately. Do not run a worker's scripts on a trusted host. Keep new reviews out of worker commits. A reviewer can record the following shape at `board/reviews/ID.json` after inspection. Replace the placeholder with the 64-character `submission` value from the current JSON view.

```json
{
  "id": "P0-01",
  "submission": "<current submission digest>",
  "decision": "changes",
  "reason": "The smoke test is recorded. Supply the exit status and artifact identity for exprc."
}
```

Use `accepted` for a reviewed planning milestone, `changes` to request a specific repair or `hold` for a global stop. The matching digest binds the review to one submission. A hold survives a replacement until the reviewer resolves it with the owner. Recheck the entire combined revision before any official claim. An accepted feasibility report still needs the owner's explicit decision.

The context covers the board schema, owner gate, text of `PINS`, the card and immediate parent submission fingerprints. A revised parent or pin makes affected evidence stale. The board cannot detect arbitrary implementation changes, trust edits, deletion or a malicious rewrite. Verify those independently through Git. An older accepted submission describes only its tested commit.

## Meaning of output

`ready`, `changes` and `stale` are worker actions. `waiting` indicates dependencies. `blocked` needs a local resolution, recheck or escalation. `submitted` is provisional. `accepted` describes human or coordinator review only. `hold` and `stop` suspend work. The JSON `stop` flag overrides every row. Exit 0 means readable, 2 indicates invalid data or arguments and 3 signals a stop. The tool prints recommendations and never starts an agent.

For the coverage check and negative controls see [Phase 0 diagnostics](../tools/phase0/README.md). For the full program see [the roadmap](../ROADMAP.md).
