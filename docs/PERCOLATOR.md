# From serialized effects to sBPF execution

**Proposed work after the Phase 0 decision.** The [roadmap](../ROADMAP.md) and [owner gates](../AGENTS.md) remain in force. This page adds no active ticket, score, dependency, fixture, promise of compatibility or permission to start another phase.

Can a second handler inherit the first handler’s proof about machine execution? Use two external consumers to measure that directly. The eventual query for an agent is which program bytes implement a specific promise, under which conditions, and how to reproduce the result.

## Why this boundary

[Percolator Lean #232](https://github.com/aeyakovenko/percolator-lean/issues/232) asks for reusable compiled-code refinement in Lean. Application promises should depend on functional models. [svm-antt](https://github.com/aeyakovenko/svm-antt) expresses handler conditions, effects and serialized account changes in AnTT. [percolator-rattle](https://github.com/aeyakovenko/percolator-rattle) uses those to state properties of a real application.

Rattle-SVM can independently connect ordered byte writes to the pinned sBPF semantics, signed budget, failure behavior and eventually the checked x86 host. Keep the existing semantic authority. A theorem about the host interpreter and one about a guest binary answer different questions.

## First experiment

Read the [AnTT action](https://github.com/aeyakovenko/percolator-rattle/blob/b4a6a5dd37e9f359fce88b5a4c8d50d31245b602/src/Ins/Module.antt#L330-L349), [Lean action](https://github.com/aeyakovenko/percolator-lean/blob/d1a497b93c031641474f554f46f6d8a00735c548/Percolator/InsuranceModule.lean#L833-L849) and [serialized layout](https://github.com/aeyakovenko/svm-antt/blob/be3e62356b872c96851b62b2b9bf2d30de214a31/src/Serial.antt#L41-L76). The two actions describe the same ordered five 64-bit stores for Insurance CancelWithdraw. One value comes from Clock, which is separate from serialized account input. A single receipt in the first full account is a useful starting point.

An external Python exploration of a hand-encoded fragment suggests three controls. Reproduce them independently on the rig. Keep synthetic cases separate from compiled programs, official fixtures and blind tests.

- Change only Clock by 2^32. Detect a truncated high word even with identical serialized input.
- Leave enough budget for every store but none for exit. Compare termination and residual CU even if precommit memory matches.
- Move a store outside its permitted field. Compare untouched bytes and the ordered effects, including writes that happen to preserve the previous value.

This exploration is unscored. It assumes selected addresses, guard success and an available Clock result. It establishes no VM, runtime, compiler or application theorem.

## Proposed evidence gates

| Gate | Required result | Falsifying check |
|---|---|---|
| A. One store | Prove an in-bounds eight-byte list write satisfies the existing memory relation for all canonical byte lists, offsets and words. Expose reached axioms. | Reject an invalid span, a shadowing read-only region and an incorrect inside byte. |
| B. Ordered effects | Lift A through a list, threading intermediate states. Check a synthetic CancelWithdraw fragment through the pinned Lean semantics and the Rattle executable, then prove its exact scope for all admitted states, slots and budgets. | Retain budget and Clock controls, errors, observable masks and a concrete success witness. |
| C. Reuse | Apply the same theorem to [RequestWithdraw](https://github.com/aeyakovenko/percolator-rattle/blob/b4a6a5dd37e9f359fce88b5a4c8d50d31245b602/src/Ins/Module.antt#L318-L327). Derive the receipt location again. Initially pass calculated values explicitly, then justify their arithmetic. | Report any new field-specific memory proof. Compare agent time, failed attempts, proof lines and clean-check cost at matched scope. |
| D. Compiled path | Identify one reproducible compiler artifact, source, digest, feature profile, loaded bytes, PC range and reachable entry state. Decode real instructions and justify live registers. | Reject a changed digest or path. Report unsupported instructions precisely. The compiler may choose another sequence. |
| E. Handler and commit | Derive dispatch, guards, rejection order, Clock provenance, logs, address calculations, writeback and rollback from entry. Include success and failure witnesses. | Compare both error and committed state. Account for aliases, CPI and histories before extending the claim to them. |

### Start with a proof small enough to reuse

1. Check [svm.Bytes](https://github.com/aeyakovenko/svm-antt/blob/be3e62356b872c96851b62b2b9bf2d30de214a31/src/Bytes.antt#L18-L63) for existing results. Use `length-wr` and `byte-wr_out`. Derive the inside byte if missing. With `i < n` and `off + n ≤ length d`, the byte at `off + i` in `wr n d off v` equals `(v / 256^i) % 256`.
2. Relate `get_or` to `at`. The former is reduced modulo 256 in `byte` and the latter reads raw naturals. Establish canonical input, preservation and out-of-range behavior separately. A default zero never authorizes memory access.
3. Instantiate [State.rel-store](../native/binding/src/State.antt) with `wr 8`. Discharge length, outside equality and inside arithmetic. For instruction success also prove address representability, no wrap, correct first region, writability and bounds.
4. Compose with [Serial.execB-apply](https://github.com/aeyakovenko/svm-antt/blob/be3e62356b872c96851b62b2b9bf2d30de214a31/src/Serial.antt#L323-L330). Do not assume disjointness, reorder writes without a proof or silently equate parameter ABI and ISA versions. Check duplicate slots, alignment and realloc space.

Keep optional integration downstream. Check licenses and obtain pin decisions before vendoring or mounting new dependencies. Preserve upstream’s axiom boundary. Keep T1 explicit and audit actual reachability of `lem`, `ac` and `eps` in composed results. Avoid any new project assumption. Prepare a self-contained, axiom-free lemma or regression case for owner review if useful. All upstream monitoring is read-only.

## What compounds

Track one reusable theorem across two handlers and then a second program. Record scope, source hashes, inputs, environment, budget, observations, proof dependencies, unsupported operations and a reproduction command. Return the first missing obligation when a claim is incomplete. Rank repeated obligations by distinct consumers unblocked and measured effort. Re-run affected consumers when a dependency changes. A replay, a theorem under premises and a claim about deployed bytes must remain distinguishable.

Use [the handoff](../board/HANDOFF.md) to flag upstream changes that alter this plan. Keep experimental evidence outside the official scoreboard. The next planning decision belongs at the feasibility report.
