# Two-choice load selection

**Proved for the AutoPrize model.** The modeled selector returns one of two loads and is no larger than either.

[Original specification](https://autoprize.org/challenges/e2-lb-rl-rl-drr-deficit-p2c-min-bound) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3631) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Its definition is minimum on natural numbers.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
