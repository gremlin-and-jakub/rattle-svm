# Phase 0 spike

The current implementation target is the [translated lean-svm-jit specification](../../spec/TRANSLATION.md) via [the binding module](../binding/README.md). Follow [the spike theorem](../../notes/spike-theorem.md), [contract board](../../board/README.md) and [engineering guide](../../docs/ENGINE.md).

The hand-written model in `spec/` and its 23 example checks are historical experiments. Do not import them into the active correctness claim. Using a replacement specification would need an explicit owner decision and a project trust entry. Keep the new implementation and proofs visibly separate from that experiment.
