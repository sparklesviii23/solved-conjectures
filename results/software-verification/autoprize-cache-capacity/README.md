# Cache capacity

**Proved for the AutoPrize model.** Any sequence of modeled insertions and evictions preserves a capacity bound of 1,000 from an initially valid count.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-mvcc-gc-horizon-cache-cap-inv) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3367) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Induct on operations, generalizing the initial count. Insertion is capped by min and eviction cannot increase the count.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
