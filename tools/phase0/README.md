# Phase 0 offline diagnostics

Python 3.10+ and the standard library. These are ordinary development tools. They cannot produce an official proof or suite result, change the ratchet or run submitted commands.

## Primary-opcode overlap

After reviewing the tools, run this from the project root with the pinned Firedancer checkout available. Check the commit against `PINS` first. Review the file list and runner selection again if it changes.

```sh
fd=$(awk '$1=="firedancer" {print $3}' PINS)
git -C vendor/firedancer ls-tree -r --name-only "$fd" -- src/flamenco/vm/instr_test/v3
git -C vendor/firedancer show "$fd:src/flamenco/vm/instr_test/v3/jump.instr" |
  python3 -B tools/phase0/coverage_v3.py
```

The parser accepts only the exact source bytes at the inspected pin. Exit 3 is the expected `NO_DIRECT_COVERAGE` for this file. It contains 126 primary rows across 22 opcode bytes. The source labels total 39 ok, 40 err and 47 vfy. Zero primary rows use a covered byte. Inspect a nonzero overlap before treating any row as eligible. Exit 2 means an input problem. The tool does not reproduce the verifier, interpret an added exit or inspect any other source. A source count is separate from executing `instr_test`.

## Shadow comparison

`python3 -B tools/phase0/evidence_check.py POLICY.json RUN.json` compares two small, externally supplied JSON records. Exit 0 means the projected digests match, 1 means different observations and 2 means blocked evidence or invalid input. No baseline is inferred. The policy must be independently frozen for this candidate. This is a prototype for a complete interpreter projection only. Do not adapt partial native observations by filling unavailable fields with zero.

Both objects have exactly `schema` set to `rattle-svm.shadow.v1`, five lowercase 64-hex SHA-256 digests (`source`, `pins`, `claim`, `suite`, `binary`), a unique list of `permitted` axiom names and a nonempty `cases` list. Each case has a 64-hex `id` and a `fields` object with one digest per canonical field value. Required keys are `outcome`, `r0`, `cu`, `registers` and `memory`. Optional `pc` and `frames` must agree in presence. Unknown keys are rejected.

The run also needs `executed` matching `binary`, boolean `clean` and `full_check` set to true, an empty `project_assumptions` array and a unique `used` list within the approved allowance. No missing or duplicate case can match. These are assertions in a file. This checker cannot establish their truth, verify hash preimages, enforce who supplied them, prove that the expected projection is correct or detect identical lies in both inputs. The future referee must derive the fields itself.

## Tests

```sh
python3 -B -m unittest discover -s tools/phase0 -p 'test_*.py' -v
```

`test_phase0.py` builds synthetic policy and run objects with `example()`. It also simulates board transitions, checks rejection of incomplete observations, and tests the parser with artificial rows. It never imports upstream code, fetches dependencies or modifies project records. No fixture is committed.
