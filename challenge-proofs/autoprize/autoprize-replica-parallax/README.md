# The Replica Parallax

**Proved for the AutoPrize model.** An accepted lag check implies that the primary position is at most the replica position plus the allowed lag.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-rpo-lag-bound-rpo-bound) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4472) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Cross-Region Replication RPO Ceiling: Cross-Region Replication Lag RPO Bound](https://autoprize.org/challenges/o2-ha-fail-rpo-lag-bound-rpo-bound) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
