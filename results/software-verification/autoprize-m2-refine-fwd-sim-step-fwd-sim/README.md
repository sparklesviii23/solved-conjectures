# Forward Simulation Single-Step Commute: Forward Simulation Single-Step Commutation

**Proved for the AutoPrize model.** One increment on the first coordinate changes the sum abstraction by exactly one.

[Original specification](https://autoprize.org/challenges/m2-refine-fwd-sim-step-fwd-sim) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4677) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
