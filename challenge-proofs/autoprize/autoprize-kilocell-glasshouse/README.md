# The Kilocell Glasshouse

**Proved for the AutoPrize model.** Every finite sequence of saturated insertions and truncated removals preserves the bound of 1024 on the cache count.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-bloom-no-false-neg-cache-cap-inv) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4486) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Bloom Filter Zero False-Negative: Cache Eviction Capacity Invariant](https://autoprize.org/challenges/s2-mvcc-lsm-bloom-no-false-neg-cache-cap-inv) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
