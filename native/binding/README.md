# Binding lemmas (Phase 0, question B)

AnTT lemmas that connect Rattle's view of machine integers (native naturals) with the translated
lean-svm-jit specification. Each lemma says in plain language what it claims, next to it.

The `ml` mount points at the translation in an ignored work folder. To reproduce it, from the
repository root, with lean-svm-jit at its pin in `vendor/`:

```
W=native/lean-route/work
mkdir -p $W/spec/LeanSvmJit
cp vendor/lean-svm-jit/LeanSvmJit/{Sbpf,SbpfSem}.lean $W/spec/LeanSvmJit/
echo 'leanprover/lean4:v4.35.0' > $W/spec/lean-toolchain
printf 'import LeanSvmJit.Sbpf\nimport LeanSvmJit.SbpfSem\n' > $W/spec/LeanSvmJit.lean
printf 'import Lake\nopen Lake DSL\npackage spec\n@[default_target] lean_lib LeanSvmJit\n' > $W/spec/lakefile.lean
native/lean-route/translate-any.sh $W/spec LeanSvmJit $W/spec-all \
  LeanSvmJit.Sbpf.runFuel LeanSvmJit.Sbpf.stepInsn LeanSvmJit.Sbpf.defaultSyscallHandler \
  LeanSvmJit.Sbpf.verifyProgram LeanSvmJit.Sbpf.parseElf LeanSvmJit.Sbpf.decodeAt LeanSvmJit.Sbpf.evalAlu64
(cd native/binding && ../../vendor/rattle/antt/target/release/antt check --no-cache src)
```

These are AnTT results, not yet a Rattle contract: a Rattle function whose contract is stated with
these definitions waits for the Rattle bootstrap.
