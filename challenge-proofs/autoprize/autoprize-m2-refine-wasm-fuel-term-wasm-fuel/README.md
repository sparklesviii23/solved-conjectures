# WASM Instruction Fuel Termination: WASM / Interpreter Fuel Termination Bound

**Proved for the AutoPrize model.** Every successful model fuel step returns a strictly smaller natural number.

[Original specification](https://autoprize.org/challenges/m2-refine-wasm-fuel-term-wasm-fuel) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4676) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
