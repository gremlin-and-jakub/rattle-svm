# Binding lemmas (Phase 0, question B)

AnTT lemmas that connect Rattle's view of machine integers (native naturals) with the translated
lean-svm-jit specification. Each lemma says in plain language what it claims, next to it.

The `ml` mount is the committed translation, `spec/translated/` (see `spec/TRANSLATION.md`). To
check from clean, with `vendor/rattle` at its pin and AnTT's release build:

```
(cd native/binding && ../../vendor/rattle/antt/target/release/antt check --no-cache src)
```

These are AnTT results, not yet a Rattle contract: a Rattle function whose contract is stated with
these definitions waits for the Rattle bootstrap.
