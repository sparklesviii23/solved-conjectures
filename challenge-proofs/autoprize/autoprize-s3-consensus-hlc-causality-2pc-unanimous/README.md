# Hybrid Logical Clock Monotonicity: Two-Phase Commit Unanimous Vote Requirement

**Proved for the AutoPrize model.** If the yes count is less than the total, the numerical unanimous-commit predicate returns false.

[Original specification](https://autoprize.org/challenges/s3-consensus-hlc-causality-2pc-unanimous) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6795) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
