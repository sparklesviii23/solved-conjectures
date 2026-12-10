# The Meridian of Twin Epochs

**Proved for the AutoPrize model.** The resolved pair has the larger of the two sequence numbers; when the sequence numbers tie the first value is retained.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-btree-key-order-lsm-newest-wins) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4485) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: B+-Tree Sorted Key Invariant: LSM Highest-SeqNo Version Dominance](https://autoprize.org/challenges/s2-mvcc-lsm-btree-key-order-lsm-newest-wins) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
