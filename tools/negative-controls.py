#!/usr/bin/env python3
"""Negative controls for the binding proofs: each control makes one deliberate,
wrong change to a statement or to the model, and the checker must reject a named
declaration. A control that is *accepted* means the proofs do not pin down what
they appear to, and the script exits 1.

It works on a temporary copy, native/.binding-negative (removed afterwards, also
on failure), at the same depth as native/binding so the project's relative mounts
resolve. The working tree is never modified. Every check runs with --no-cache.

Run from the repository root:  python3 -B tools/negative-controls.py
"""
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'native', 'binding')
TMP = os.path.join(ROOT, 'native', '.binding-negative')
ANTT = os.path.join(ROOT, 'vendor', 'rattle', 'antt', 'target', 'release', 'antt')

# (name, file, old text, new text, declaration that must be rejected)
CONTROLS = [
    ('decoder: 0x07 decodes to sub', 'src/Decode.antt',
     'Except-ok-con (Insn-alu64_imm-con AluOp-add-con d (record { to_u_int32 = i }))',
     'Except-ok-con (Insn-alu64_imm-con AluOp-sub-con d (record { to_u_int32 = i }))', 'dec-07'),
    ('decoder table: 0x9d is ja', 'src/Model.antt',
     '(157, λ d s o i. exit)', '(157, λ d s o i. ja o)', 'allq'),
    ('decoder table: 0x04 (alu32 add) accepted as add64', 'src/Model.antt',
     '(7, λ d s o i. addi d i) ∷', '(7, λ d s o i. addi d i) ∷ (4, λ d s o i. addi d i) ∷', 'allq'),
    ('step: add64 leaves pc unchanged', 'src/Model.antt',
     'exec (addi d i) M = mcont (setpc (setreg M d ((at M.regs d + sx32 i) % 2 ^ 64)) (M.pc + 1))',
     'exec (addi d i) M = mcont (setpc (setreg M d ((at M.regs d + sx32 i) % 2 ^ 64)) M.pc)', 'addi-ok'),
    ('step: add64 imm not sign-extended', 'src/Model.antt',
     'exec (addi d i) M = mcont (setpc (setreg M d ((at M.regs d + sx32 i) % 2 ^ 64)) (M.pc + 1))',
     'exec (addi d i) M = mcont (setpc (setreg M d ((at M.regs d + i) % 2 ^ 64)) (M.pc + 1))', 'addi-ok'),
    ('step: jne branches on equality', 'src/Model.antt',
     'exec (jnei d o i) M = mcont (setpc M (ifb (eqb (at M.regs d) (sx32 i)) (M.pc + 1) (jt M.pc o)))',
     'exec (jnei d o i) M = mcont (setpc M (ifb (eqb (at M.regs d) (sx32 i)) (jt M.pc o) (M.pc + 1)))', 'jnei-ok'),
    ('step: out of compute only at cu = 0 (signed cu ignored)', 'src/Model.antt',
     'ifb (orb (eqb M.cu 0) (leb (2 ^ 63) M.cu))', 'ifb (eqb M.cu 0)', 'case-neg'),
    ('memory: load tries input before stack', 'src/Model.antt',
     '    ifb (fits M.st a) (mcont (setpc (setreg M d (le8 M.st.1.0 (a - M.st.0))) (M.pc + 1)))\n   (ifb (fits M.inp a) (mcont (setpc (setreg M d (le8 M.inp.1.0 (a - M.inp.0))) (M.pc + 1)))',
     '    ifb (fits M.inp a) (mcont (setpc (setreg M d (le8 M.inp.1.0 (a - M.inp.0))) (M.pc + 1)))\n   (ifb (fits M.st a) (mcont (setpc (setreg M d (le8 M.st.1.0 (a - M.st.0))) (M.pc + 1)))', 'ldx-ok'),
    ('memory: store ignores the writable flag', 'src/Model.antt',
     '(ifb M.st.1.1 (mcont', '(ifb true (mcont', 'stx-ok'),
    ('memory: 8-byte write puts byte 7 at offset 6', 'src/Model.antt',
     '(k + 7) ((v / 2 ^ 56) % 2 ^ 8)', '(k + 6) ((v / 2 ^ 56) % 2 ^ 8)', 'wr8-in7'),
    ('exit with a saved frame halts', 'src/OneStep.antt',
     '    → is-cont (step-body (v3p prog) sys st (Option-some-con (enc exit))) ≡ true',
     '    → is-cont (step-body (v3p prog) sys st (Option-some-con (enc exit))) ≡ false', 'exit-frame-cont'),
    ('in-range missing slot charges cu', 'src/OneStep.antt',
     '    → step_insn (v3p prog) sys st ≡ StepOutcome-halt-con ExitCode-invalid_call_target-con st',
     '    → step_insn (v3p prog) sys st ≡ StepOutcome-halt-con ExitCode-invalid_call_target-con (chg st)', 'invalid-slot'),
    ('run: fuel 0 reports ok', 'src/Run.antt',
     'mrun zero P M = mhalt ExitCode-out_of_compute-con M', 'mrun zero P M = mhalt ExitCode-ok-con M', 'run-ok'),
    ('run: any positive fuel is stable', 'src/Run.antt',
     '    → (n m : ℕ) (st : VmState) (M : MState) → SRel st M → meas M < n → meas M < m',
     '    → (n m : ℕ) (st : VmState) (M : MState) → SRel st M → 0 < n → 0 < m', 'fuel-stable'),
]


def run_check(path):
    p = subprocess.run([ANTT, 'check', '--no-cache', path], cwd=TMP, capture_output=True, text=True, timeout=1800)
    return p.returncode, p.stdout + p.stderr


def main():
    only = sys.argv[1:]
    if not os.path.exists(ANTT):
        sys.exit('antt not built at ' + ANTT)
    failures, ran = 0, 0
    try:
        for name, rel, old, new, decl in CONTROLS:
            if only and not any(o in name for o in only):
                continue
            ran += 1
            shutil.rmtree(TMP, ignore_errors=True)
            shutil.copytree(SRC, TMP)
            path = os.path.join(TMP, rel)
            text = open(path, encoding='utf-8').read()
            if text.count(old) != 1:
                print(f'SETUP  {name}: the text to change occurs {text.count(old)} times in {rel}')
                failures += 1
                continue
            open(path, 'w', encoding='utf-8').write(text.replace(old, new))
            code, out = run_check('src')
            rejected = re.search(r'(?m)^src/\S+:\d+:\d+: \w+: in `' + re.escape(decl) + '`', out) or \
                re.search(r'depend[s]? on `[^`]*`[^\n]*: [^\n]*\b' + re.escape(decl) + r'\b', out) or \
                re.search(r'(?m)in `' + re.escape(decl) + '`', out)
            if code != 0 and rejected:
                print(f'REJECTED (good)  {name}: `{decl}` refused')
            else:
                refused = sorted(set(re.findall(r'in `([^`]+)`', out)))
                print(f'ACCEPTED (bad)   {name}: exit {code}, `{decl}` not refused; refused: {", ".join(refused) or "none"}')
                failures += 1
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
    print(f'{ran - failures} of {ran} controls rejected as expected')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
