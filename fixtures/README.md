# Fixtures

**Protected.** Changes here need the owner's approval.

No fixtures are committed. They are fetched at the commits in `PINS`:

```
tools/fetch-upstreams.sh test-vectors   # public conformance fixtures
tools/fetch-upstreams.sh firedancer     # needed for the instr_test vectors
tools/fetch-upstreams.sh ar-lean-svm    # the Asymmetric Research model, as an oracle
```

The pins for `test-vectors` and `firedancer` are copied from the Asymmetric Research model's own `PINS` file, so results are comparable with the counts it reports.

## Oracles

Three outside programs can be run on the same inputs for comparison: Firedancer, through the expected results recorded in the fixtures; the Asymmetric Research model; and lean-svm-jit. Each is run as a separate program from `vendor/`. A disagreement is a finding to investigate. It does not by itself say who is wrong.

The Asymmetric Research model is AGPL-3.0. Run it. Do not copy from it.

## What will go here

- The list of held-out fixtures and mainnet data used to check that progress is real. Workers do not see results on these.
- Records of any generated fixtures: the generator, its seed and the oracle that produced the expected results.

## Rules

- Fixtures are never edited, filtered or re-recorded to change a score.
- A fixture the implementation cannot handle is reported as failing or skipped, with the reason. It is not removed.
- The public fixtures are thin in places, for example successful cross-program invocations. Passing them is necessary and not sufficient.
