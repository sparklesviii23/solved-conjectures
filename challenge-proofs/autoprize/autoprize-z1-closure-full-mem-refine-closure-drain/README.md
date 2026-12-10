# MemSafe -> FFI -> WASM -> Spec Closure: Zero-Loss Graceful Shutdown Closure

**Proved for the AutoPrize model.** The abstract stop transition returns ready = false and inflight = 0, with committed ≤ flushed.

[Original specification](https://autoprize.org/challenges/z1-closure-full-mem-refine-closure-drain) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6603) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
