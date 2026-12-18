# Notes

Working records. Keep entries short and dated. Start with [the standing instructions](../AGENTS.md), [owner decisions](owner-decisions.md) and [current state](STATE.md). Use the [board](../board/README.md) for checkpoints. The spike log, early host check and translation trial are historical observations. Recheck the rig before inferring live status.

| Path | Contents |
|---|---|
| `owner-decisions.md` | Approved assumptions, operating model and decision boundaries |
| `spike-theorem.md` | Draft statement, fuel obligation and remaining proof work |
| `spike-semantics.md`, `spike-log.md` | Original comparison notes and early experiment log |
| `lean-route.md`, `vendor.md`, `host-check.md` | Historical translator, setup and host evidence |
| `STATE.md` | Where the work stands. Read at the start of every session, updated at the end |
| `journal.md` | Append-only log, one entry per session |
| `costs.tsv` | One row per ticket: what it cost. Read by `tools/loop-report.sh` |
| `rattle-upgrades.md` | One entry per change of the active Rattle commit |
| `phase0-report.md` | Decision or stop report. Its presence pauses the board. Do not create a placeholder |
| `spec-proposals/` | Suspected spec errors and proposed pin changes, for the owner |
| `logs/` | Output of long-running commands. Log files are not committed |

Record here: the upstream commits actually built, any place the upstream checkouts disagree with this repository's documents, every toolchain bug and its workaround, and measured costs.
