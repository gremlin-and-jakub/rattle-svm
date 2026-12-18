# Binding lemmas (Phase 0, question B)

AnTT lemmas that connect Rattle's view of machine integers (native naturals) with the translated
lean-svm-jit specification. Each lemma says in plain language what it claims, next to it.

The `ml` mount is the committed translation, `spec/translated/` (see `spec/TRANSLATION.md`). To
check from clean, with `vendor/rattle` at its pin and AnTT's release build:

```
(cd native/binding && ../../vendor/rattle/antt/target/release/antt check --no-cache src)
```

These are AnTT binding results. [P0-03](../../board/README.md) requires a real Rattle function with a contract referring to these definitions. Verify the bootstrap status on the build rig. Keep allowed and reached axioms separate.

## What is proved (Rattle 3237c14; `antt check --no-cache src`: 125 of 125, about 1.2 s)

| Lemma | Plain language | Axioms it rests on |
|---|---|---|
| `Nat-mod_native` | Lean's `%` on naturals, translated, is native `%` | lem |
| `le_native` | Lean's `≤` on naturals, translated, gives native `≤` | lem |
| `val-lt` | every translated `UInt64` stands for a natural below 2^64 | lem |
| `add64-some` | the spec's add64 returns `some (a + b)`, every version and form | lem, eps |
| `add64-val` | that sum is `(a + b) % 2^64` | lem |
| `sub64-reg`, `sub64-imm-v0`..`v3` | sub64 returns `some (a - b)`, except the immediate form of v2, which returns `some (imm - dst)` | lem, eps |
| `sub64-val` | Lean's `UInt64` subtraction is `(a + 2^64 - b) % 2^64`, Rattle's wrapping form | lem |
| `mov64-some` | mov64 returns `some src`, every version and form | lem, eps |
| `UInt64-ext` (Word) | two translated `UInt64`s with the same value are equal; it is the translation's own `UInt64-to_nat-inj` | lem |
| `val-of_nat`, `val-of_nat-lt`, `of_nat-val` (Word) | Lean's `UInt64.ofNat n` stands for `n % 2^64`; it keeps any value below 2^64; every `UInt64` is `ofNat` of its value | lem |
| `Nat-lor_native`, `Nat-land_native` (Bits) | Lean's `|||` and `&&&` on naturals, translated, are native `bit_or` and `bit_and`, for all n, m | lem |
| `u64-le` (Load) | the spec's `readU64LE b i` (ldxdw's read) is the sum of b[i+j]·2^(8j), j = 0..7, for any byte array and index | lem |
| `offset-some`, `offset-below`, `offset-over` (Region) | the spec's `offsetOf r vaddr len`: some (vaddr - base) when base ≤ vaddr and it fits; none below the start; none past the end | lem |
| `load8-stack/input/heap/rodata/none` (Region) | ldxdw's load takes the first region of stack, input, heap, rodata whose offsetOf succeeds, and fails if none does | lem |
| `store8-stack/input/heap`, `store8-*-ro`, `store8-none` (Region) | stxdw's store: the first of stack, input, heap containing the span decides; writable → written there; read-only → fails at once (no fall-through); none (incl. rodata-only) → fails | lem |
| `stack-store-ok`, `stack-store-load` (Region) | on a writable stack, an in-range 8-byte store succeeds and a load at the same address then returns the stored word | lem |
| `write8-size` (Store) | the spec's 8-byte store `writeBytesLE b off .b8 v` (stxdw) keeps the array size | lem |
| `write8-outside` (Store) | that store leaves every byte outside [off, off+8) unchanged, in range or not | lem |
| `write8-inside` (Store) | with off + 8 ≤ size, byte off+i (i < 8) is (v / 2^(8i)) mod 2^8 | lem |
| `store-load` (Store) | with off + 8 ≤ size, `readU64LE` at off after that store returns v (uses Load, Bytes and Store) | lem |
| `get-nth`, `bset-*` (Bytes) | the spec's `ByteArray.get!`/`set!` as list reads/writes: in range, out of range (get! gives 0, set! is a no-op) | lem |
| `u32-le` (Load) | the same for `readU32LE` and 4 bytes | lem |
| `u8-lt`, `u32-lt` (Load) | translated `UInt8`/`UInt32` stand for naturals below 2^8 / 2^32 | lem |
| `add64-word` (Word) | if r = (a + b) % 2^64, the spec's add64 on `ofNat a`, `ofNat b` returns `some (ofNat r)`, every version and form, no bound on a or b | lem, eps |

"Axioms it rests on" is from `antt print --standalone src/Alu.antt NAME`. No lemma reaches `ac`.
