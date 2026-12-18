# Tickets

One file per piece of work. A ticket is claimed before work starts, so two agents never do the same thing. `tools/tickets.sh` lists them and flags stale claims.

## Tickets and board checkpoints

Tickets determine who owns a piece of work. [Board cards](../board/README.md) describe evidence checkpoints inside the existing Phase 0 feasibility ticket. A ready card is not a new claim. The holder of that ticket can continue on the existing branch. Keep the ticket until the actual report or stop condition. Record the cost of each piece once. A board submission does not itself close a ticket.

## Format

A ticket is a file `tickets/<name>.md`. The name is short, lower-case, with hyphens. It starts like this:

```
# <name>

Status: open
Owner: none
Claimed: none
Branch: main
Phase: 0

## What

## Done when

## Notes
```

- **Status** is one of `open`, `claimed`, `done`, `abandoned`.
- **Owner** is a name for whoever holds it: a person, or an agent and where it runs, for example `claude-code@rig`. Use the same name every session.
- **Claimed** is the date of the claim, as `YYYY-MM-DD`.
- **Branch** is where the work is happening.
- **Done when** states the check that decides it, in terms of the scoreboard or a named file.

## Claiming

1. Pull the latest `main`.
2. Set `Status: claimed`, your `Owner` name, today's date and the branch.
3. Commit that one file, with the message `ticket: claim <name>`, and push at once.
4. If the push is rejected, someone pushed first. Pull, look again, and choose another ticket if this one is taken.

The push is the lock. A claim that has not been pushed is not a claim.

If you cannot push to `main`, open a draft pull request whose first commit is the claim. The open draft is the claim.

## Writing a ticket

If the step you are about to take has no ticket, write one first. Tickets come from the scoreboard: a failing group of fixtures, an open proof obligation, a ledger entry to remove, or a step of the current phase. Keep each to something one agent can finish.

## Finishing

- Finished: set `Status: done` and add a line under Notes saying what was left behind for the next ticket. Push it with the work.
- Giving up: set `Status: abandoned` and say why. Then, if the work is still wanted, open a fresh ticket for it so the reason stays on record.

Record the cost in `notes/costs.tsv` either way.

## Stale claims

A claim more than three days old with no commits on its branch is stale. `tools/tickets.sh` flags these. A stale claim is released by the owner, or by an agent the owner has told to: set it back to `open`, clear the owner and date, and note under Notes who held it and when. Do not take over someone else's live claim.
