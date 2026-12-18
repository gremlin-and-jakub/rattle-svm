# Contributing

This applies to anyone sending work to this repository, person or agent. Read `README.md` and `AGENTS.md` first. `AGENTS.md` has the goal, the rules and the way progress is measured.

## Before you start

- Check `tickets/` for the work that is open, and claim a ticket before starting. `tickets/README.md` says how. If you cannot push to `main`, open a draft pull request whose first commit is the claim.
- Build against the active Rattle commit, the `rattle` line in `PINS`. A result made with any other commit does not count.
- Ask before starting anything large. An unrequested rewrite is unlikely to be merged.

## Coordinating with the build agent

The [contract board](board/README.md) divides the current feasibility ticket into checkpoints. It does not grant a ticket claim. Do not interrupt the active worker, take over its job, or submit a review on your own work. Choose a separable task under the ticket process. Scope and ownership come from [AGENTS.md](AGENTS.md) and [owner decisions](notes/owner-decisions.md).

Use the board record for a checkpoint on that ticket. For other work, cite the relevant card or explain why it is independent. Record the exact tested revision, limitations, failed attempts and any reusable contribution. A passing diagnostic or a submitted record earns no official score. Report unavailable observations and empty case selections explicitly. Keep changes to success criteria and reviews separate from implementation patches.

## What a contribution must contain

- **The change itself**, kept to one ticket.
- **A plain-language statement of every contract or theorem you added or changed**, written next to it in the source. Say what it claims.
- **A filled-in pull request description.** The template asks what changed, which statements changed, which Rattle commit you used, and whether you touched anything protected.
- **A ledger entry for every new assumption**: an axiom, an admitted or skipped proof, a trusted annotation, a foreign-function contract, a hand-written specification. Contributions that add assumptions need the owner's agreement first.
- **Something reusable**, where the work allowed it: a general lemma in the shared library, or a playbook entry. See "The compounding rule" in `AGENTS.md`.

## How it is judged

Nobody reads your proofs. The checker does that. What a reviewer reads is everything the checker cannot judge:

1. **The statements.** Each new or changed contract and theorem is read to see what it claims, and whether it claims less than what it replaces.
2. **The protected paths.** `PINS`, `spec/`, `fixtures/` and `referee/` are not changed by implementation work.
3. **Build files and scripts.** These are read in full before anything is run.
4. **The ledger.** It must not have grown without agreement.

Then the referee rebuilds from clean on the owner's machine, under the active Rattle commit, with no cache from anywhere else. To be merged:

- every proof checks;
- `referee/score.sh --ratchet` holds, meaning no metric got worse;
- at least one metric improved, or the change is to documentation or tooling.

Your own result files and build output are not used.

## What will be turned away

- A contract or specification weakened to make a proof pass.
- A build made with `--unproved`, or a proof left admitted, presented as done.
- Code that recognises fixtures or test inputs.
- Changes to protected paths mixed in with implementation changes.
- Build-file or script changes with no explanation.
- AGPL-licensed material, or anything translated or transcribed from it. That includes the Asymmetric Research runtime model.
- Results from a Rattle commit other than the active one.

## Licence

This repository is Apache-2.0. Contributions are accepted under the same licence, as section 5 of the licence provides. Only send work you have the right to contribute. If you bring in material from another Apache-2.0 project, keep its notices and add it to `NOTICE`.

## If you find a real fault

If your work turns up what looks like a fault in a production Solana client, do not put it in a public issue or pull request. Contact the repository owner privately, so it can go to the affected project's security contact first.

## What a merge means

Rattle is a research preview and its proof checker has known holes. A merged, checked contribution is research output. It is not a security guarantee, and nothing here should be described as one.
