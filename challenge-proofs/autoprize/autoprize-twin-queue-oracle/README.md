# The Twin-Queue Oracle

**Proved for the AutoPrize model.** The chosen load is no greater than either candidate and equals at least one of them.

[Original specification](https://autoprize.org/challenges/e2-lb-rl-lb-p2c-queue-p2c-min-bound) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4506) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Power-of-Two-Choices Queue Bound: Power-of-Two-Choices Load Selection Optimality](https://autoprize.org/challenges/e2-lb-rl-lb-p2c-queue-p2c-min-bound) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
