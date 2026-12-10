# Blue/Green Canary Weight Conservation: Cell-Based Blast Radius Fraction Bound

**Proved for the AutoPrize model.** For k ≥ 1 cells and one failed cell, subtracting one from k and then adding one yields k.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-canary-weight-sum-cell-blast-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4692) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
