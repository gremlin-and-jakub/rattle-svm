# Design

This document says what rattle-svm is meant to be. Facts about other projects are as read at the commits in `PINS`. The component map describes targets. See [current progress](../notes/STATE.md) for completed experiments and remaining checks.

For implementation order, the draft state relation, proof boundaries and evidence design see the [engineering guide](ENGINE.md). [The board](../board/README.md) coordinates worker submissions and [scheduled or requested reviews](../board/HANDOFF.md). It has no scoring authority.

## 1. What exists

**lean-svm** (Anatoly Yakovenko) compiles Lean 4 programs to sBPF. It is the program side: you write and prove a program in Lean and get bytecode. rattle-svm does not overlap with it.

**lean-svm-jit** (same author, Apache-2.0, Lean 4 with no dependencies) is the machine side. It contains:

- `Sbpf.lean` and `SbpfSem.lean`: the sBPF v0 to v3 instruction set, loader, static verifier, and an executable operational semantics with memory regions, call frames, compute metering and syscalls. About 1,200 lines.
- A reference sBPF-to-x86-64 JIT in Lean with proofs of safety properties and of refinement for single instructions and for some whole programs.
- Its own model of a 77-instruction subset of x86-64.
- A fast optimizing JIT written in dependency-free Rust, about 29,000 lines in its main file, and a Lean translation validator that checks the code that JIT emits.
- `SvmStepEquiv.lean`: a proof that its sBPF semantics agree, instruction by instruction, with an internal reference model written to mirror the step function of the Asymmetric Research model.
- The `equiv-asymmetric-svm` package: a bridge that imports the Asymmetric Research model itself, at an earlier commit than the one in `PINS`, and proves parts of the correspondence against the real definitions: arithmetic, conditions and memory mapping.

Its README lists what remains trusted: the hand-written x86-64 model, the Rust compiler, hand-written assembly helper stubs, and the roughly 15% of code blocks in mainnet programs that the validator checks only structurally.

**lean-svm** (Asymmetric Research, AGPL-3.0) is an executable Lean model of the whole runtime, through transactions and blocks to the bank hash. By its own report it has zero mismatches against Firedancer on the fixture suites it runs and reproduces the cluster's bank hash for 562 consecutive mainnet blocks.

## 2. What rattle-svm is

An sBPF virtual machine written in Rattle, first an interpreter and then a JIT, with one kind of theorem throughout:

> For every program, input and compute budget, the observable result produced by the rattle-svm executable equals the result the specification gives.

"The executable" is the point. The statement is about the compiled x86-64 program running on Rattle's processor model, reached through Rattle's verified backend. It is not about a function in a proof assistant that an unverified compiler later turns into machine code.

The scope grows by phase: the instruction set, then the JIT, then loading and syscalls, then programs and transactions, then blocks. See `ROADMAP.md`.

## 3. The specification

The specification for the machine is lean-svm-jit's `Sbpf.lean` and `SbpfSem.lean`, translated into AnTT so that Rattle contracts can refer to it.

Reasons for this choice:

- **Licence.** It is Apache-2.0, like Rattle. Its definitions, and a translation of them, can be committed here with attribution.
- **It is already tied to a tested model.** lean-svm-jit carries proofs connecting its semantics to the Asymmetric Research model. rattle-svm inherits that link without touching AGPL code.
- **Tooling fit.** It builds on a Lean release with no dependencies.
- **It is the model its author and the projects around it already use.** A result stated against it is directly comparable with theirs.

The chain of evidence, once built:

```
rattle-svm executable
   = lean-svm-jit sBPF semantics             proved here, checked by AnTT
   = a mirror of Asymmetric Research's step  proved in lean-svm-jit, checked by Lean
   ~ the Asymmetric Research definitions     proved in part, by lean-svm-jit's bridge package
   ~ Firedancer and mainnet                  tested by Asymmetric Research, not proved
```

Only the first link is this project's work. The others are as strong as their sources make them, and each is recorded in `ledger/TRUST.md`.

The licence boundary is strict. The Asymmetric Research model may be fetched, built and run as an oracle. It is never copied, translated or imported here.

For the later phases there is no chosen specification yet. Syscall behaviour, accounts, transactions and blocks are specified most completely by the Asymmetric Research model, which this repository cannot derive from. See the open questions.

## 4. What it adds

1. **A smaller trusted base for the machine.** Each row of lean-svm-jit's trusted list has a Rattle counterpart: a processor model validated by booting Linux in place of a hand-written subset; a verified backend in place of the Rust compiler; a proof about the JIT in place of validating each output; proved inline assembly in place of trusted stubs.
2. **Speed under proof.** Once a component is proved, making it faster is a search: try a rewrite, keep it if it still proves and measures faster. The optimizing JIT is built this way, one pass at a time.
3. **A natural port.** lean-svm-jit's Rust JIT has no dependencies and Rattle follows Rust's syntax, type system and standard library. Its structure is a reference for the Rattle implementation, with attribution.
4. **A loop that compounds.** See `docs/LOOP.md`.

## 5. Component map

| Phase | Component | Specification | Reference for the port | Judged by |
|---|---|---|---|---|
| 1 | `native/sbpf`: decode, verifier, interpreter, metering | `Sbpf.lean`, `SbpfSem.lean` | `sbpf.rs` | `instr_test`, `vmdiff` |
| 2 | `native/jit`: reference JIT, then optimizing passes | the Phase 1 interpreter | `jit.rs`, then `opt_jit.rs` and `sbpf_jit.rs` | the Phase 1 suites, plus speed |
| 3 | `native/loader`, `native/memory`, `native/syscall`, `native/crypto` | `Sbpf.lean` for the loader; to be chosen for syscalls | `elf_so.rs`, `memory.rs`, `syscalls.rs`, `crypto.rs` | `elf_loader`, `vm_serialization`, `syscall` |
| 4 | `native/runtime`, `native/program`, `native/txn` | to be chosen | `runtime.rs`, `builtins.rs` | `instr/*`, `txn` |
| 5 | `native/block` | to be chosen | none yet | `block`, mainnet replay |

Phase 1 comes first because it has the smallest specification, everything else depends on it, and it has the same shape as Rattle's shipped `exprc` demo, where the specification is an interpreter.

The JIT changes no observable behaviour, so the Phase 1 suites judge it.

## 6. Harness and oracles

`harness/` will hold a driver that runs the implementation over the public fixture suites in `firedancer-io/test-vectors`. Observable results are defined by the fixture formats themselves: what each fixture records as the expected effect.

Three outside oracles are available for comparison, each run as a separate program: Firedancer through the recorded fixtures, the Asymmetric Research model, and lean-svm-jit. A disagreement with any of them is a finding to investigate. It does not by itself say who is wrong.

Fixture decoding is input handling outside the proved core at first. The proved statement covers the library function. A theorem about the whole process, from bytes read to bytes written, needs a specification of the fixture encoding and comes later.

A later goal is a C interface compatible with the one lean-svm-jit exposes, so the proved machine can be dropped into the same places.

## 7. Open questions

Phase 0 separates the translation experiment from the end-to-end Rattle contract and its cost.

1. **Can the specification be translated?** The [pinned translation](../spec/TRANSLATION.md) reports both kernels accepted 2,338 declarations under the translator's Lean 4.35.0. The original project uses Lean 4.36.0. Semantic fidelity remains a separate assumption, T1.
2. **Can a Rattle contract refer to the translated specification?** The semantics are written over Lean's fixed-width integers and byte arrays. A contract has to relate Rattle's machine integers and slices to those. [AnTT lemmas](../native/binding/README.md) establish arithmetic facts. The next evidence is a real Rattle contract that uses them and the cost of proving memory access.
3. **What is the fallback if translation fails?** Writing the Phase 1 specification by hand in AnTT, mirroring lean-svm-jit's names, and recording that in the ledger. This would require explicit approval of a new project assumption about correspondence. Keep using the translated definitions while they are available.
4. **What specifies the later phases?** The complete runtime model is AGPL-3.0. The options are a permissive model (Solana Foundation's Solanalib and lean-svm-jit's own boundary models are candidates, both less complete), asking Asymmetric Research for other terms, or writing one. Decide before Phase 3 ends.
5. **Specification drift.** lean-svm-jit changes quickly. Moving its pin means re-proving whatever depends on the changed definitions. Measure the cost of the first move.
6. **Aborts.** Rattle models stack and heap exhaustion but cannot yet rule them out. The theorem reads "if the program does not abort, its result equals the specification" until that changes.
7. **Fixture reach.** The public fixtures are thin in places. Passing them is necessary and not sufficient.
8. **Whether full proof beats validation in practice.** lean-svm-jit validates each output of a fast unverified JIT. rattle-svm bets that proving the JIT itself is affordable with Rattle. If it is not, a proved validator written in Rattle is the fallback, and still shrinks the trusted base.

## 8. A moving toolchain

Rattle is days old and may change quickly. Its language, logic, checker and stated trust base can all move, and a proof that checks under one commit may not check under the next.

The project therefore works against one active Rattle commit at a time, recorded in `PINS`. Results are tied to that commit and are not carried across a change. Changing it is a separate piece of work: build the candidate alongside, re-check everything under it, and switch only when nothing has regressed. The procedure is in `AGENTS.md` and each change is logged in `notes/rattle-upgrades.md`.

Two consequences follow. The cost of a version change grows with the amount of proved code, so it is measured from the first change onward. And every improvement upstream, in build time, proof-checking time, generated code or expressiveness, is one this project collects by upgrading, so each change is also measured for what it gained.

## 9. Out of scope, and the horizon

Out of scope: consensus, gossip, block propagation and ledger storage; a new specification of Solana; constant-time guarantees, which Rattle cannot prove.

On the horizon, not planned: an sBPF backend for Rattle. Rattle targets x86-64 Linux only today. With such a backend, on-chain programs could be written in a Rust-like language with proofs and run on the proved machine, and the translated sBPF semantics built here would be its target model.
