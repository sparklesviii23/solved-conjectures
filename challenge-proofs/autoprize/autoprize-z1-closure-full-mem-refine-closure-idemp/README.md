# MemSafe -> FFI -> WASM -> Spec Closure: End-to-End Multi-Retry Exactly-Once Closure

**Proved for the AutoPrize model.** For any positive retry count, starting the abstract natural-number write counter with done = false increments it exactly once.

[Original specification](https://autoprize.org/challenges/z1-closure-full-mem-refine-closure-idemp) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6618) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
