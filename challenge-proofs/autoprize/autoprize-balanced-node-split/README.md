# Balanced node split

**Proved for the AutoPrize model.** Splitting an even modeled node size 2m gives two sizes m and preserves their sum.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-lsm-tombstone-gc-btree-split-sum) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3559) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Use exact natural-number division by two, then add the two halves. Only node counts are modeled, not tree ordering or concurrent access.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
