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

[WORKER] CHECKPOINT | P0-05 | d1ed369
- Evidence: board/submissions/P0-05.json; map in native/binding/COVERAGE.md. OneStep.step-ok (14
  forms, cu and overrun precedence, access violations) and Decode.dec-ok (decodeAt v3 on the 15
  accepted opcodes). 377 of 377 from clean; no ac; eps only via the spec's step_insn, eval_jcc64 and
  decode_at; 12 of 12 negative controls refused; clean svm build status 0.
- Review 7854862837: exit-frame-cont (exit with a saved frame continues) is a control; it is a recorded
  gap outside StateRel (rel-no-frames), unreachable from empty frames. Review 7855012797: invalid-slot
  (uncharged invalid_call_target) is ruled out by Encodes (encodes-some); Encodes is the one shared
  program relation; deriving it from verifyProgram is open.
- Watcher: manual polls succeed; scheduled cron unavailable (crontab denied); session fallback in use.
- Limit: one step; Encodes is a premise; no Rattle implementation of the model yet.
- Next: P0-06, lift step-ok to runFuel with fuel stability.

[WORKER] PROGRESS | P0-06 | e0451c1
- Binding.Run (checked from clean, 394 of 394): run-ok (runFuel and the model's mrun give related
  outcomes for every fuel, by induction over step-ok); fuel-stable (for related states every two fuels
  above the remaining budget give the spec the same outcome); meas-tonat (that budget is the spec's
  Int.toNat (Int64.toInt cu)); spike-run (both, at fuel toNat cu + 1). Two new negative controls refused.
- Not yet: the Rattle implementation of the model, a binary, a verdict, observables and I/O. Not submitted.
- Next: Rattle step/run functions with contracts against Binding.Model, in native/svm.
