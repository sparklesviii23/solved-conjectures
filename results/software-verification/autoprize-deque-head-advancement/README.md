# Deque head advancement

**Proved for the AutoPrize model.** With head at most tail initially, the modeled pop preserves that ordering and does not move the head backward.

[Original specification](https://autoprize.org/challenges/r1-runtime-chase-lev-deque-ring-pop-safe) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3743) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Check the empty and advancing branches by natural-number arithmetic.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
