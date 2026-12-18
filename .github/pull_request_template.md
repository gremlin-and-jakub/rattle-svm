## What this changes

<!-- One or two sentences. Name the ticket. -->

Ticket:

## Statements added or changed

<!-- List every contract or theorem you added or changed, and say in plain language what each claims.
     If one replaces an earlier statement, say whether it claims more, the same, or less. Write "none" if none. -->

## Checks

- Rattle commit used (must be the `rattle` line in `PINS`):
- [ ] Every proof checks from a clean state, with no `--unproved` build and nothing admitted
- [ ] `referee/score.sh --ratchet` holds
- [ ] No change to `PINS`, `spec/`, `fixtures/` or `referee/` (or: this pull request changes only those, and says why)
- [ ] No new ledger entry (or: the owner agreed to it, and it is in `ledger/TRUST.md`)
- [ ] Build files and scripts are unchanged (or: each change is explained below)
- [ ] Nothing here is AGPL-licensed or derived from AGPL-licensed material
- [ ] I have the right to contribute this under Apache-2.0

## Left behind for the next ticket

<!-- A general lemma, a playbook entry, a tool improvement. Write "nothing" if nothing. -->

## Anything the reviewer should know
