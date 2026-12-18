# Host requirements check (2026-12-18)

> Historical pre-installation check. Later setup is recorded in [the spike log](spike-log.md) and [state](STATE.md). Run the current host check before a new bootstrap.

| Requirement | Found | Status |
|---|---|---|
| x86-64 Linux | x86_64 | OK |
| AVX2 | present on all 48 logical CPUs | OK |
| 32 GiB RAM | 125 GiB total | OK |
| 100 GB free disk | 173 GB free | OK |
| Kernel >= 6.7 | 7.0.0-42-generic | OK |
| gcc | 13.3.0 | OK |
| Bazelisk as `bazel` | not installed | MISSING |
| rustup | not installed (no ~/.cargo) | MISSING |
| Bash >= 4.4 | 5.2.21 | OK |
| GNU coreutils >= 8.31 | 9.4 | OK |
| elan | not installed (no ~/.elan) | MISSING |
| Python >= 3.10 | 3.12.3 | OK |
| Network | github.com reachable | OK |

Also: git has no user identity configured, so local commits fail until one is set.

Result: stopped at step 1 to report the missing tools to the owner.
