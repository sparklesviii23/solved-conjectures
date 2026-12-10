# Priority aging cap

**Proved for the AutoPrize model.** Under the stated assumptions, modeled aging does not reduce priority or raise it beyond the cap.

[Original specification](https://autoprize.org/challenges/r1-runtime-chase-lev-deque-prio-aging-safe) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3744) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Split on the aging condition and check both bounds.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
