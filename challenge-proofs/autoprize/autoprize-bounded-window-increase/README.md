# Bounded window increase

**Proved for the AutoPrize model.** A successful window update strictly increases the window and keeps it at most 4096.

[Original specification](https://autoprize.org/challenges/e2-lb-rl-rl-drr-deficit-window-overflow) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3739) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Extract the returned sum in the successful branch; the failure branch cannot return a value.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
