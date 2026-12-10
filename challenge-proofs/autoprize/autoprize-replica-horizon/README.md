# The Replica Horizon

**Proved for the AutoPrize model.** The write gate accepts exactly when the primary position is at most the replica position plus allowed lag.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-active-active-cr-rpo-bound) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4036) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

The write gate accepts exactly when the primary position is at most the replica position plus allowed lag.

[Original challenge title: Active-Active Conflict-Free Merge: Cross-Region Replication Lag RPO Bound](https://autoprize.org/challenges/o2-ha-fail-active-active-cr-rpo-bound) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
