# Vendored Rattle

- Source: https://github.com/anthropics/rattle
- Commit: 3237c1496bb7566637d2bacf51c67d8c984d4e56 (2026-12-17, "Initial release")
- Cloned: 2026-12-18 into vendor/rattle/ (not a submodule; vendor/ is gitignored, the commit above is the pin)

## Differences from the earlier instructions found so far

- rattle/README.md: bootstrap needs the x86 model *sources* in ../x86-model (it checks
  them against lock files); it does not need the model built first. The bootstrap can run before the x86 model is built.
- antt pins its own Rust toolchain: nightly-2026-08-15 (antt/rust-toolchain.toml). rustup fetches it on demand.
- The checkout has its own CLAUDE.md/AGENTS.md (pointers to skills/). Read as reference only. The project's own [agent instructions](../AGENTS.md) govern this checkout.
