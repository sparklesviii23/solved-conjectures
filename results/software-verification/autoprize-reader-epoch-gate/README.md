# Reader epoch gate

**Proved for the AutoPrize model.** If the modeled reclamation gate opens, the retired epoch is strictly below the minimum reader epoch.

[Original specification](https://autoprize.org/challenges/r1-runtime-chase-lev-deque-ebr-grace) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3737) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Unpack the Boolean decision into its defining inequality.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
