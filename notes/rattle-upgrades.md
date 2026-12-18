# Rattle version log

One entry per change of the active Rattle commit, newest last. See "Changing the active version" in `AGENTS.md`.

Each entry records: the date, the old and new commit, why the change was made, what upstream changed that affects this project, what broke and how it was fixed, the hours spent, and whether the ratchet held.

## 2026-12-18: initial pin

- Commit: `3237c1496bb7566637d2bacf51c67d8c984d4e56`, the head of upstream's default branch when this repository was set up.
- Not yet built or tested on any host when recorded.
- 2026-12-18: cloned on the Ubuntu host at exactly this commit, so step 9 of the handoff needed no
  change to `PINS`. `./bootstrap.sh` started 22:25 local in the background; stage 0 (AnTT) took about
  9.5 minutes; stage 1 still running at the time of the first push.
