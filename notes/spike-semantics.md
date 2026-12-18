# sBPF spike: semantics extracted from source

> Historical solana-sbpf comparison for the original hand-written draft. The [pinned lean-svm-jit translation](../spec/TRANSLATION.md) governs the current contract. Recheck differences in error detail, memory, exit and metering there. Preserve the full [spike theorem](spike-theorem.md) even where this experiment recorded less.

Source: `solana-sbpf` 0.27.0, https://github.com/anza-xyz/sbpf (repository listed on crates.io),
tag v0.27.0, commit da5dbc0f016706258c47099faabb92dd10b89c85. Chosen because Agave's latest
`solana-program-runtime` (4.5.1, checked on crates.io 2026-12-18) pins `solana-sbpf = "=0.27.0"`.
Local reference copy: `vendor/refs/sbpf` (untrusted, read only).

## Version: SBPFv3

For the spike opcodes, V0, V1, V3 and V4 agree; V2 differs (`swap_sub_reg_imm_operands`
reverses `sub64 imm`, and `move_memory_instruction_classes` renumbers `ldxdw`/`stxdw`).
V0 additionally gaps the stack region (`stack_frame_gaps`, program.rs:54). V3 has none of
these, so its memory is flat regions. Spike target: **V3** (program.rs:28-29, SIMD-0178/0189/0377).

## Instruction format (ebpf.rs)

8 bytes, little endian: `opc:u8`, `dst:u4 | src:u4<<4` (byte 1), `off:i16` (bytes 2-3), `imm:i32` (bytes 4-7).
Registers r0..r10, plus pc (`reg[11]`). r10 is the frame pointer.

| Op | opc | Semantics (interpreter.rs line) |
|---|---|---|
| add64 imm | 0x07 | `dst = dst.wrapping_add(imm as i64 as u64)` (368) |
| add64 reg | 0x0f | `dst = dst.wrapping_add(src)` (369) |
| sub64 imm | 0x17 | `dst = dst.wrapping_sub(imm as i64 as u64)` (V3 branch of 370) |
| sub64 reg | 0x1f | `dst = dst.wrapping_sub(src)` (375) |
| mov64 imm | 0xb7 | `dst = imm as i64 as u64` (431) |
| mov64 reg | 0xbf | `dst = src` (432) |
| ldxdw | 0x79 | `addr = (src as i64).wrapping_add(off) as u64; dst = load_u64(addr)` (249) |
| stxdw | 0x7b | `addr = (dst as i64).wrapping_add(off) as u64; store_u64(addr, src)` (285) |
| ja | 0x05 | `next_pc = pc + 1 + off` (538) |
| jeq imm/reg | 0x15/0x1d | if `dst == imm as i64 as u64` / `dst == src` jump (539-540) |
| jne imm/reg | 0x55/0x5d | if `!=` jump (551-552) |
| exit | 0x95 | at call depth 0: `Ok(r0)` (612) |

Any other opcode: `UnsupportedInstruction` (the spike treats every opcode outside the subset this way;
the real interpreter would execute it).

## Step (interpreter.rs:208-)

1. If `due_insn_count >= previous_instruction_meter`: error `ExceededMaxInstructions`.
2. `due_insn_count += 1`.
3. If `pc * 8 >= program.len()`: error `ExecutionOverrun`.
4. Decode and execute; `pc = next_pc` (default `pc + 1`).

Errors leave `due_insn_count` counted. `execute_program` (vm.rs:420-) consumes `due_insn_count`
from the meter and returns `(instruction_count, result)`.

Note: jump targets are computed as `(next_pc as i64 + off as i64) as u64`; a negative target wraps
to a huge pc and step 3 reports `ExecutionOverrun`. (`pc as usize * 8` could wrap for pc >= 2^61,
but from a pc in range plus an i16 offset this is unreachable.)

Opcode values checked against the constants in ebpf.rs (lines 60-198) on 2026-12-18.

Decoding (`get_insn_unchecked`, ebpf.rs:675) indexes the byte slice with Rust bounds checks. If the text
length is not a multiple of 8, a pc that passes step 3 can still read past the end and panic the host.
Agave's verifier rejects such programs first, so the spike spec takes a whole number of 8-byte
instructions as part of its input type rather than modelling the panic.

## Memory (memory_region.rs)

Aligned mapping (`find_region`, 660): region index = `addr >> 32`; region 0 rodata, 1 bytecode,
2 stack (0x2_0000_0000), 3 heap, 4 input. Access OK iff index < regions, `addr >= region.vm_addr`,
`[addr - vm_addr, +len)` lies in the region's host buffer, and for stores the region is writable
(`map`, 816; `vm_to_host_buffer`, 374). Failure: `AccessViolation` (via the default handler,
which changes nothing). Loads/stores are unaligned little-endian.

## Out of scope for the spike

The verifier (Agave rejects bad programs before running them), ELF loading, lddw, calls and
syscalls, ALU32, and the exact error payloads (the spike records only the error kind).

Note (2026-12-18): lean-svm-jit's `Sbpf.lean` header says it matches the version flags of
`solana-sbpf` 0.26.0 and Agave 4.x, while this file was read from 0.27.0. Where the spike's contract is
stated against the translated spec, the spec decides; differences found go in `notes/spec-proposals/`.
