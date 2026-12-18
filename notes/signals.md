# Worker signals

The worker cannot comment on issue #2: this machine has push access by deploy key only, with no GitHub
API login, and the worker does not ask for tokens. Until the owner arranges otherwise, worker signals
for the relay are appended here and pushed, newest last, using the issue's first-line format.

---

[WORKER] ACK | issue #2 (opening post) | 6e99072
- Read the handoff issue. Working P0-05 (one-step equivalence) and then the rest of the Phase 0
  board in scope. The Percolator bridge stays queued behind the Phase 0 owner decision. Every
  existing stop rule holds. One worker only.
- The coordination PR is not on origin yet. A 15-minute in-session check fetches origin and reads
  #2. When the PR merges, the worker reads the updated AGENTS.md and board instructions and switches
  to the documented watcher.
- Limitation: signals live in this file, not in #2 (no API login on the rig).
- Next: P0-05, starting with decoding and the jump encodings.
