# Phase 0 spike log

> Early experiment under the previous brief. The 23 examples concern the hand-written subset. They give no verdict on the translated Rattle implementation. See [current state](STATE.md).

Times are the host's local clock. The host runs other jobs too, so wall-clock figures are upper
bounds.

| When | What |
|---|---|
| 22:21 | Host check written (notes/host-check.md) |
| 22:23 | Toolchains installed (rustup 1.29.4, elan 4.5.0, bazelisk 1.31.0 with digest checked) |
| 22:24 | Cloned rattle @ 3237c14, recorded |
| 22:25:10 | `./bootstrap.sh` started in background (notes/logs/bootstrap.log) |
| 22:26-22:28 | Skills copied; read GUIDE, skills, threat model; sBPF semantics extracted from source |
| 22:28-22:33 | Read exprc, Lean-route docs; spec draft written before any checker existed |
| 22:34:38 | Stage 0 done (antt built, ~9.5 min); Stage 1 started |
| 22:34-22:36 | Spec checked with standalone antt: 3 attempts (imports, constructor names, λ types) |
| 22:35-22:36 | 23 hand-derived examples check by `refl` on the first attempt; two wrong values refused |
| 22:36:17 | Spec committed (89b619a) |

Times come from git commits and file modification times, not memory.

## Edit-check cycle (pure AnTT)

`antt check --no-cache native/spike/spec/src`: 0.7-1.0 s for the whole spec library and its examples.
