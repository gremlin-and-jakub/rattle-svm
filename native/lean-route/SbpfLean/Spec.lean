/-
The Phase 0 spike specification, stated again in Lean 4: a pure interpreter for a subset of
SBPFv3 (solana-sbpf 0.27.0). It follows native/spike/spec/src/Sbpf.antt definition by definition, to test
translating a Lean spec to AnTT (AGENTS.md, Phase 0 step 6, question B). Only core Lean, no Mathlib.
-/
namespace Sbpf

def wordSize : Nat := 2 ^ 64

def sext32 (imm : Nat) : Nat := if imm < 2 ^ 31 then imm else wordSize - 2 ^ 32 + imm
def sext16 (off : Nat) : Nat := if off < 2 ^ 15 then off else wordSize - 2 ^ 16 + off
def add64 (a b : Nat) : Nat := (a + b) % wordSize
def sub64 (a b : Nat) : Nat := (a + (wordSize - b)) % wordSize

def fromLe : List Nat → Nat
  | [] => 0
  | b :: bs => b + 256 * fromLe bs

def toLe : Nat → Nat → List Nat
  | 0, _ => []
  | n + 1, v => v % 256 :: toLe n (v / 256)

structure Insn where
  opc : Nat
  dst : Nat
  src : Nat
  off : Nat
  imm : Nat

def decode (text : List Nat) (pc : Nat) : Insn :=
  let b := fun (i : Nat) => text.getD (8 * pc + i) 0
  { opc := b 0, dst := b 1 % 16, src := b 1 / 16, off := b 2 + 256 * b 3,
    imm := b 4 + 256 * (b 5 + 256 * (b 6 + 256 * b 7)) }

structure Region where
  start : Nat
  bytes : List Nat
  writable : Bool

def locate (regions : List Region) (addr : Nat) : Option (Region × Nat) :=
  match regions[addr / 2 ^ 32]? with
  | none => none
  | some r => if r.start ≤ addr ∧ addr - r.start + 8 ≤ r.bytes.length then some (r, addr - r.start) else none

inductive ErrorKind where
  | exceededMaxInstructions | executionOverrun | accessViolation | unsupportedInstruction | invalidRegister

inductive Status where
  | returned : Nat → Status
  | failed : ErrorKind → Status

structure Outcome where
  status : Status
  consumed : Nat
  regions : List Region

structure State where
  regs : List Nat
  pc : Nat
  regions : List Region
  consumed : Nat

inductive Step where
  | continue : State → Step
  | stop : Status → List Region → Step

def validReg (r : Nat) : Bool := r < 11

def execute (s : State) (i : Insn) : Step :=
  let reg := fun (r : Nat) => s.regs.getD r 0
  let fail := fun (e : ErrorKind) => Step.stop (.failed e) s.regions
  let goto := fun (t : Nat) => Step.continue { s with pc := t }
  let next := goto (s.pc + 1)
  let jump := goto (add64 (s.pc + 1) (sext16 i.off))
  let regsOk := fun (usesSrc : Bool) => validReg i.dst && (if usesSrc then validReg i.src else true)
  let write := fun (usesSrc : Bool) (v : Nat) =>
    if regsOk usesSrc then Step.continue { s with regs := s.regs.set i.dst v, pc := s.pc + 1 }
    else fail .invalidRegister
  let compare := fun (usesSrc : Bool) (taken : Bool) =>
    if regsOk usesSrc then (if taken then jump else next) else fail .invalidRegister
  let load :=
    if regsOk true then
      match locate s.regions (add64 (reg i.src) (sext16 i.off)) with
      | none => fail .accessViolation
      | some (r, o) => write true (fromLe ((r.bytes.drop o).take 8))
    else fail .invalidRegister
  let store :=
    let addr := add64 (reg i.dst) (sext16 i.off)
    if regsOk true then
      match locate s.regions addr with
      | none => fail .accessViolation
      | some (r, o) =>
        if r.writable then
          Step.continue { s with
            regions := s.regions.set (addr / 2 ^ 32)
              { r with bytes := r.bytes.take o ++ toLe 8 (reg i.src) ++ r.bytes.drop (o + 8) },
            pc := s.pc + 1 }
        else fail .accessViolation
    else fail .invalidRegister
  if i.opc == 7 then write false (add64 (reg i.dst) (sext32 i.imm))
  else if i.opc == 15 then write true (add64 (reg i.dst) (reg i.src))
  else if i.opc == 23 then write false (sub64 (reg i.dst) (sext32 i.imm))
  else if i.opc == 31 then write true (sub64 (reg i.dst) (reg i.src))
  else if i.opc == 183 then write false (sext32 i.imm)
  else if i.opc == 191 then write true (reg i.src)
  else if i.opc == 121 then load
  else if i.opc == 123 then store
  else if i.opc == 5 then jump
  else if i.opc == 21 then compare false (reg i.dst == sext32 i.imm)
  else if i.opc == 29 then compare true (reg i.dst == reg i.src)
  else if i.opc == 85 then compare false (!(reg i.dst == sext32 i.imm))
  else if i.opc == 93 then compare true (!(reg i.dst == reg i.src))
  else if i.opc == 149 then Step.stop (.returned (reg 0)) s.regions
  else fail .unsupportedInstruction

def step (text : List Nat) (s : State) : Step :=
  if text.length < 8 * s.pc + 8 then Step.stop (.failed .executionOverrun) s.regions
  else execute s (decode text s.pc)

def run : Nat → List Nat → State → Outcome
  | 0, _, s => { status := .failed .exceededMaxInstructions, consumed := s.consumed, regions := s.regions }
  | fuel + 1, text, s =>
    let charged := { s with consumed := s.consumed + 1 }
    match step text charged with
    | .continue after => run fuel text after
    | .stop status regions => { status := status, consumed := charged.consumed, regions := regions }

def interpret (text regs : List Nat) (regions : List Region) (meter : Nat) : Outcome :=
  run meter text { regs := regs, pc := 0, regions := regions, consumed := 0 }

/-- The same check as `arith-returns` in native/spike/spec/src/Examples.antt: mov64 r0, 5; add64 r0, -2; exit. -/
def arith : List Nat :=
  [183, 0, 0, 0, 5, 0, 0, 0,  7, 0, 0, 0, 254, 255, 255, 255,  149, 0, 0, 0, 0, 0, 0, 0]

def zeros : List Nat := List.replicate 11 0

def returnedValue : Status → Option Nat
  | .returned v => some v
  | .failed _ => none

theorem arith_returns : returnedValue (interpret arith zeros [] 10).status = some 3 := by rfl

end Sbpf
