# Local patches to Rattle

Empty. Patches to the active Rattle commit go here, one file per patch, applied in name order on top of the commit in `PINS`.

Rules:

- A patch exists only because a toolchain bug blocks work and upstream has no fix.
- Each patch file starts with a note: what it fixes, how the bug was found, and which upstream commit, if any, would make it unnecessary.
- A patch that touches the compiler, the logic or the proof checker changes the trusted base. It needs a `P` entry in `ledger/TRUST.md` and the owner's approval before any result built with it counts.
- `vendor/rattle` must contain the active commit plus exactly these patches and nothing else. Apply them with `git apply` and leave them uncommitted there, so the checkout's head stays at the active commit and `tools/check-rattle-upstream.sh` still recognises it.
- When the active version changes, re-check every patch: drop the ones upstream has fixed and re-apply the rest.
