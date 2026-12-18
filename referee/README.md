# Referee

**Protected.** Changes here need the owner's approval. Implementation work never edits this folder.

The referee decides what counts as progress. It is deliberately mechanical.

| File | Purpose |
|---|---|
| `check-host.sh` | Checks the machine against Rattle's build requirements |
| `targets.tsv` | The fixture suites, in ladder order, with the counts the Asymmetric Research model reports, for reference |
| `score.sh` | Prints the scoreboard; `--ratchet` fails if any metric is worse than the recorded floor |
| `ratchet.tsv` | The recorded floor. Written only by `score.sh`, never by hand |
| `results/` | Result files from the referee's own run. Not committed |

## What exists today

`check-host.sh` and `score.sh` work. Nothing produces result files yet, so every suite reads "not run".

## What is still to build

The part that runs the implementation: rebuild from a clean state with no imported cache, check every proof, run `harness/` over each suite at the pinned fixture commit, and write `results/<suite>.result`. That runner belongs here, and the scoreboard only counts results it wrote.

## Rules

- Every result file names the Rattle commit it was produced with (`rattle=<commit>`). The scoreboard treats a result from any commit other than the active one in `PINS` as stale, and the ratchet fails on stale proofs.
- Results come from a clean rebuild by the referee. A result file written by a worker does not count.
- Checked proofs count only when the check started from clean.
- `score.sh --update-ratchet` raises the floor after a clean run and refuses to lower it. Lowering takes `--lower-ratchet` and is the owner's decision.
- Fixture totals come from the fixtures at run time. The counts in `targets.tsv` are another project's reports, kept as a reference point.
