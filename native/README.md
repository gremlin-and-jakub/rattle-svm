# Native implementation

Phase 0 uses [binding](binding/README.md) for lemmas over the translated specification. The earlier [Lean translation trial](lean-route/) and [hand-written subset](spike/spec/) are experiments. The latter has no authority over the implementation. See [owner decisions](../notes/owner-decisions.md) and the [draft spike theorem](../notes/spike-theorem.md).

Planned layout:

| Folder | Proved against | Reference for the port (lean-svm-jit's Rust) | Phase |
|---|---|---|---|
| `lemmas/` | nothing; it is the shared library other proofs use | none | 1 onward |
| `sbpf/` | `Sbpf.lean`, `SbpfSem.lean` | `sbpf.rs` | 1 |
| `jit/` | the Phase 1 interpreter, on Rattle's x86 model | `jit.rs`, then `opt_jit.rs` and `sbpf_jit.rs` | 2 |
| `loader/`, `memory/` | `Sbpf.lean` for the loader | `elf_so.rs`, `memory.rs` | 3 |
| `syscall/`, `crypto/` | to be chosen | `syscalls.rs`, `crypto.rs` | 3 |
| `runtime/`, `program/`, `txn/` | to be chosen | `runtime.rs`, `builtins.rs` | 4 |
| `block/` | to be chosen | none yet | 5 |

Rules for this folder:

- Every function with a contract says in plain language, next to the contract, what the contract claims.
- A fact that more than one proof could use goes in `lemmas/`, stated generally.
- Code ported from lean-svm-jit keeps that project's notices, and the port is recorded in `NOTICE`.
