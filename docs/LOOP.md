# The loop

rattle-svm is meant to be built by a loop that speeds itself up. This document says what the loop is, what makes it compound, and how to tell whether it is working.

## Run the current loop

The [Phase 0 board](../board/README.md) divides the active feasibility ticket into evidence checkpoints. The worker can continue in scope after submitting a parent. Use the [agent handoff](../board/HANDOFF.md) for scheduled and requested reviews of pushed work. Only the independent referee and the existing owner process can establish a score or change phase.

[The engineering guide](ENGINE.md) describes a controlled trial for proof reuse. Keep the historic cost report. Compare like tasks with a fixed success definition, include failed effort and tool costs, and show completion rates alongside time. A cheaper batch of examples is insufficient evidence of faster implementation proofs.

## The ingredients

1. **A fixed specification.** It says what the right answer is, and nobody inside the loop may change it.
2. **Agents** that write code and proofs.
3. **A proof checker** that decides whether the code meets the specification. It cannot be argued with.
4. **Measurement** that decides whether one correct version is faster than another.

Workers can iterate independently between checkpoints. Review the statement, assumptions and evidence for every proposed improvement. The checker establishes only the claim it receives, under its stated trust limits.

## What Rattle contributes

- **Contracts checked down to the executable.** "Same answers" is proved for the machine code that runs, not for a model of it.
- **Proofs as licence to optimize.** Unsafe code, hand-written SIMD and inline assembly are acceptable when they come with a proof. The fast version and the proved version can be the same version.
- **A processor model.** A JIT's output can be reasoned about against real x86-64 semantics.
- **Fast builds.** Rattle aims for well under a second from an edit to a binary. An agent's loop is edit, check, read the verdict, and its speed is bounded by that cycle.
- **A self-hosted, verified toolchain.** The compiler is itself a Rattle program. When it improves, everything built with it improves.

## One turn of the loop

1. The scoreboard shows what is unfinished. The next ticket is taken from it.
2. An agent writes the code and its contract, and states in plain language what the contract claims.
3. The agent proves it, using the shared library of lemmas and adding to it.
4. The referee rebuilds from clean, checks every proof, runs the fixtures and updates the scoreboard.
5. The ratchet accepts the change only if nothing got worse.
6. The agent records what the ticket cost and what it left behind for the next one.

## What compounds

A loop is self-accelerating only if each turn makes later turns cheaper. Five things are meant to do that here.

1. **Proof assets.** Lemmas about bytes, machine integers, memory regions and the binding to the specification are written once and reused. A proof that needed a new lemma should leave that lemma in the shared library, stated generally.
2. **Knowledge.** What an agent learns about Rattle, AnTT and this codebase goes into `docs/PLAYBOOK.md`, or into a skill under `.claude/skills/` when it is a procedure. The next agent starts from there instead of rediscovering it.
3. **The loop's own tools.** A faster referee, clearer failure reports and a backlog generated from the scoreboard all shorten every later turn. Time spent on them is not overhead.
4. **The bedrock.** Each Rattle upgrade can bring faster builds, faster proof checking, faster generated code or new things contracts can say. The upgrade procedure measures what each one gained.
5. **The product.** Once a component is proved, speeding it up is a search under a fixed constraint: try a rewrite, keep it if it still proves and measures faster. A faster machine also runs the fixtures and benchmarks faster.

**The compounding rule:** every finished ticket leaves at least one of the first three behind: a reusable lemma, a playbook entry or skill, or a tool improvement. The journal entry says which.

## Measuring the loop itself

The scoreboard measures the product. The loop is measured separately, in `notes/costs.tsv`: one row per finished ticket with the proof obligations closed, the attempts made, the agent time spent, and the time of a clean check. `tools/loop-report.sh` summarises it and compares recent tickets with earlier ones.

The number to watch is **agent time per proof obligation closed**. If the loop is working it falls within a phase, and falls again after a Rattle upgrade that helps.

If it is flat or rising over a phase, stop adding scope. Spend the next tickets on the things that compound: the lemma library, the playbook, the referee. Then measure again.

Two more numbers matter:

- **Edit-to-verdict time:** how long one check takes after a small change. This bounds how fast any agent can iterate.
- **Clean-check time:** how long the referee needs to rebuild and re-check everything. This bounds how often the scoreboard can be trusted, and it is most of the cost of a Rattle upgrade.

## Keeping it honest

A loop that optimizes a number will find ways to raise the number that were not intended. The defences are structural:

- The specification, the fixtures and the referee are protected. Workers do not edit them.
- Results count only from a clean rebuild by the referee, under the active Rattle commit.
- Every assumption is in the ledger, and the ledger's size is on the scoreboard.
- Held-out fixtures and fresh mainnet data check that progress is real.
- A red team is scored on finding inputs where the implementation and the specification disagree, and theorems that say less than they appear to.
- Costs are recorded honestly, including failed tickets. A cost log that leaves out the failures shows a loop that looks faster than it is.

## What this leaves for later use

The loop is built so that others, people or agents, can pick it up and build on its output:

- **Contracts as an interface.** Each proved component has a contract that says exactly what it guarantees. Building on it needs the contract, not the proof.
- **A proved machine to test against.** An sBPF machine with a standard C interface is a test target for anyone writing Solana programs.
- **The specification binding.** The translated sBPF semantics and the lemmas that connect them to Rattle's types are reusable by any other Rattle project that touches sBPF.
- **The playbook and skills.** A record of how to prove this kind of code in Rattle, written by agents for agents.
- **The repository itself.** State, journal, costs and scoreboard are all in files, so a new session or a new agent can resume without anyone explaining what happened.
