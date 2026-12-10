# Multi-Step Trace Inclusion Impl <= Spec: WASM / Interpreter Fuel Termination Bound

**Proved for the AutoPrize model.** If the optional fuel-decrement step returns a value, that natural number is strictly smaller than the input.

[Original specification](https://autoprize.org/challenges/m2-refine-fwd-sim-star-wasm-fuel) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6881) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
