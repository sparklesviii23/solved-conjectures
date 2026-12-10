# The Archipelago of Disjoint Keys

**Proved for the AutoPrize model.** Two closed key ranges separated by a strict gap cannot share a key.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-btree-key-order-lsm-disjoint) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4483) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: B+-Tree Sorted Key Invariant: LSM SSTable Key-Range Disjointness](https://autoprize.org/challenges/s2-mvcc-lsm-btree-key-order-lsm-disjoint) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
