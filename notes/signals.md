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

[WORKER] ACK | 7854792141 | d41b895
- Integrated #3 (43d5265) by rebasing one unpushed local commit; nothing was running. Read
  board/HANDOFF.md, AGENTS.md and the owner decision. Reviewed tools/relay.py and its tests
  (offline tests OK) and installed the watcher copy (sha256 7d4461fc…46bb, same as the repo).
- Manual poll: exit 0, fresh. Scheduled poll: not available, because user crontab is denied
  for this account on this host ("not allowed to use this program"). Permissions were not
  changed. Fallback as documented: the single session task (3,18,33,48) runs --poll and then
  --status at each check. The earlier session task was replaced, not duplicated.
- P0-05 groundwork at d41b895: the spec step splits by its looked-up instruction (refl), so
  each form is checked against the copied body. The exit-with-no-frames step is checked. Sign
  extension of imm32/off16 and jumpTargetPc are proved in closed form. Binding: 214 of 214
  from clean.
- Next: the implementation model step and per-form theorems (decoded execution), then raw-byte
  decoding of the 14 encodings, keeping invalid fetch, signed CU and failure behaviour exact.
