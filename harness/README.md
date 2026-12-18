# Harness

The execution driver is planned. Its job is to run the implementation over pinned inputs and return typed observations to the independent referee. See the [engineering guide](../docs/ENGINE.md) for the proposed case, build, run and comparison records. The [source census and offline checks](../tools/phase0/README.md) do not run an interpreter.

- One subcommand per suite in `referee/targets.tsv`.
- Observable results are defined by the fixture formats: what each fixture records as the expected effect.
- The same inputs can be given to the outside oracles for side-by-side runs. `targets.tsv` names the matching subcommand of the Asymmetric Research model's test program.

Fixture decoding is not part of the proved core at first. See `docs/DESIGN.md`, section 6.

A later goal is a C interface compatible with lean-svm-jit's, so its C integration test can be run against rattle-svm.

Keep raw request bytes and admission outcomes separate from decoded execution. Track discovered, eligible, executed, matched and incomplete cases by identity. Record unavailable fields. A zero-case selection earns no agreement claim. Generated, official and held-out populations have different identities.
