# The Chronoglass Visibility Prism

**Proved for the AutoPrize model.** A version visible at one snapshot remains visible at any later snapshot strictly before its upper endpoint.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-btree-key-order-mvcc-vis-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4484) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: B+-Tree Sorted Key Invariant: MVCC Snapshot Visibility Monotonicity](https://autoprize.org/challenges/s2-mvcc-lsm-btree-key-order-mvcc-vis-mono) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
