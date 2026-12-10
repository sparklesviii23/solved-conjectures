# Bloom-filter bitmask

**Proved for the AutoPrize model.** Immediately querying the mask just inserted into the model always succeeds.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-btree-latch-crab-bloom-no-fn) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3370) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Compare natural-number bitsets bit by bit. The Boolean identity (b OR m) AND m = m proves the specification.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
