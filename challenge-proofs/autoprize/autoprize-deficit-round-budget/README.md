# Deficit-round budget

**Proved for the AutoPrize model.** The deficit returned by the service step does not exceed the prior deficit plus 256.

[Original specification](https://autoprize.org/challenges/e2-lb-rl-rl-drr-deficit-drr-quantum) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3728) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Split on whether the packet can be served and bound each branch.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
