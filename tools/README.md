# Development tools

Start at [AGENTS.md](../AGENTS.md) and [the board](../board/README.md). Run from the repository root after reviewing the scripts.

| Command | What it tells you |
|---|---|
| `tools/state-check.sh` | Whether the state record has fallen behind Git |
| `tools/tickets.sh` | Ownership and stale claims |
| `python3 -B tools/board.py --json` | Phase 0 dependencies, provisional submissions, stops and the review queue |
| `tools/loop-report.sh` | Recorded effort, including work with no proof closures |
| `tools/check-rattle-upstream.sh` | Local and upstream revisions compared with the active pin |
| `tools/fetch-upstreams.sh` | Fetches the required checkouts. Inspect the script first. Optional projects are selected by name. |

See [offline diagnostics](phase0/README.md) for the v3 census, comparison prototype and tests. The [art generator](art/README.md) is optional and independent. Only the [referee](../referee/README.md) produces official scores.
