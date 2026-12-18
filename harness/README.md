# Harness

Empty. This will hold the driver that runs the implementation over the fixture suites in `firedancer-io/test-vectors` and writes what the referee scores.

- One subcommand per suite in `referee/targets.tsv`.
- Observable results are defined by the fixture formats: what each fixture records as the expected effect.
- The same inputs can be given to the outside oracles for side-by-side runs. `targets.tsv` names the matching subcommand of the Asymmetric Research model's test program.

Fixture decoding is not part of the proved core at first. See `docs/DESIGN.md`, section 6.

A later goal is a C interface compatible with lean-svm-jit's, so its C integration test can be run against rattle-svm.
