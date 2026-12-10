# Rendezvous/HRW Weight Stability: Power-of-Two-Choices Load Selection Optimality

**Proved for the AutoPrize model.** The selected queue load equals one of the two supplied loads and is no larger than either.

[Original specification](https://autoprize.org/challenges/e2-lb-rl-lb-hrw-rendezvous-p2c-min-bound) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4982) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
