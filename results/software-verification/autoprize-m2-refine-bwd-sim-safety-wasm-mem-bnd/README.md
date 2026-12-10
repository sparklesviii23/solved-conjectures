# Backward Simulation Safety Preservation: WASM Linear Memory Page Bounds

**Proved for the AutoPrize model.** A successful arithmetic bounds test a+l ≤ 65536*p implies a ≤ 65536*p and a+l ≤ 65536*p.

[Original specification](https://autoprize.org/challenges/m2-refine-bwd-sim-safety-wasm-mem-bnd) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=7108) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
