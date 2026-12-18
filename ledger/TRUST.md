# Trust ledger

Every assumption that a rattle-svm result rests on. If something is trusted and is not listed here, that is a bug in this file.

Rules:

- An entry states what is assumed, where it comes from, and what would remove it.
- `P` entries are this project's own. Adding one needs the owner's approval. The scoreboard counts them, and the count must not grow unnoticed.
- `R`, `T` and `S` entries are inherited from upstream. They are listed so nobody mistakes the result for more than it is.

## Inherited from Rattle

Source: Rattle's README and threat model, read 2026-12-18. Re-read the threat model at the active commit before relying on this list, and again at every version change.

| ID | Assumption | Removed by |
|---|---|---|
| R1 | The compiler frontend, from Rattle source to MIR, is trusted. The surface language has no formal semantics. | Upstream work |
| R2 | The AnTT proof checker is correct. It is unverified and has known holes. | Upstream work; an independent checker |
| R3 | The `rattle` executable statically links AnTT and musl, so theorems about the compiler do not strictly carry over to it. | Upstream work |
| R4 | The x86 and Linux model matches real processors and kernels. This is tested, not proved, and assumes no processor or kernel bugs, no attached debugger and no writes to the process's memory from outside. | Not removable; narrowed by testing |
| R5 | The program does not exhaust its stack or heap. Rattle models these aborts but cannot rule them out. | Resource bounds in contracts (an open question upstream) |
| R6 | Any contract declared on a foreign function is an axiom. | Using no foreign functions |
| R7 | Build files and build caches are honest. The checker does not defend against forged caches. | Clean rebuilds by the referee; no shared caches |

## Inherited from the translation

| ID | Assumption | Removed by |
|---|---|---|
| T1 | A definition translated from Lean into AnTT means the same thing as the Lean original. Nothing proves this. Deterministic reproduction (`spec/translate.sh --verify`) and acceptance by both kernels show the translation is stable and well-typed, not that it means the same. | A checked correspondence proof. Independent runs on matching inputs provide evidence but cannot discharge T1 |
| T2 | `Prim.Axiom.lem`, excluded middle. The translator reads Lean propositions classically, and lean-svm-jit's spec uses Lean's `propext` and `Classical.choice` (Lean's `#print axioms` on every root). No published model shows AnTT with `lem` and `ac` consistent (Rattle `antt/mathlib/TRUST.md`). Approved by the owner 2026-12-18 as inherited. | Proving the definitions the theorems use compute without it (ticket `axiom-reduction`) |
| T3 | `Prim.Axiom.ac`, choice, which `eps_exists` uses. Same source and status as T2. | As T2 |
| T4 | `ml.Base.Choice.eps`, a choice function declared as an axiom: the translation's form of Lean's `Classical.choice`. `eps_exists` proves from `ac` and `lem` that such a function exists; declaring a particular one is a separate step, which Rattle's TRUST.md argues adds nothing for statements that do not name it, as an argument and not a checked proof. Approved by the owner 2026-12-18 as inherited. | As T2 |

Approved axioms are permitted, not necessarily used: each theorem's report names the axioms its own check printed (rule: `notes/owner-decisions.md`).

## Inherited from the specification

Source: lean-svm-jit's README at the pinned commit, and the Asymmetric Research model's status report.

| ID | Assumption | Removed by |
|---|---|---|
| S1 | lean-svm-jit's sBPF semantics (`Sbpf.lean`, `SbpfSem.lean`) describe what Solana's sBPF machine computes. This rests on that project's tests and on the links in S2 and S3. | More fixtures, differential runs against the other models |
| S2 | lean-svm-jit's proofs connecting its semantics to the Asymmetric Research model are checked by Lean, not by AnTT. The full step-equivalence is to a mirror of that model's step function; the bridge to the real definitions covers arithmetic, conditions and memory mapping, at an earlier commit of that model. | Re-checking those proofs under AnTT; a complete bridge |
| S3 | The Asymmetric Research model matches Solana where its fixtures and mainnet replay reach, with Firedancer as the oracle, and no further. | Longer replay, more fixtures, mutation testing upstream |
| S4 | Nothing yet specifies behaviour beyond the sBPF machine for this project: syscall semantics, accounts, transactions, blocks. | The decision due before Phase 3 ends |

## This project

No project assumptions are recorded. The existing [binding checks](../native/binding/README.md) rely on the inherited assumptions above. A board submission, source inventory or offline diagnostic adds no theorem and cannot grant a new assumption.

| ID | Assumption | Where | Why | Plan to remove |
|---|---|---|---|---|
