# Pod Disruption Budget Min-Available: Cross-Region Replication Lag RPO Bound

**Proved for the AutoPrize model.** If a natural backlog difference is at most the allowed lag, the primary count is at most replica plus lag.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-pdb-min-avail-rpo-bound) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6644) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
