# MemSafe -> FFI -> WASM -> Spec Closure: Vertical Multi-Layer Refinement Composition

**Proved for the AutoPrize model.** The composition of three pointwise non-increasing natural-number maps is pointwise non-increasing (f x ≤ x, not antitonicity).

[Original specification](https://autoprize.org/challenges/z1-closure-full-mem-refine-closure-refine) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6625) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
