# Backward Simulation Safety Preservation: Forward Simulation Single-Step Commutation

**Proved for the AutoPrize model.** Summing the coordinates after adding one to the first equals adding one to their sum.

[Original specification](https://autoprize.org/challenges/m2-refine-bwd-sim-safety-fwd-sim) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6868) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
