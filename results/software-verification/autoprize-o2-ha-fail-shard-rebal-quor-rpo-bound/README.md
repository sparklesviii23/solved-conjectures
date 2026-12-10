# Shard Rebalance Quorum Preservation: Cross-Region Replication Lag RPO Bound

**Proved for the AutoPrize model.** Acceptance by the truncated natural-number lag test implies the primary index is at most the replica index plus the lag allowance.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-shard-rebal-quor-rpo-bound) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4695) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
