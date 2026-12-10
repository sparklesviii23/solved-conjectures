# Cross-Region Replication RPO Ceiling: Blue/Green Canary Traffic Weight Conservation

**Proved for the AutoPrize model.** Splitting the weights into 100 − min(w, 100) and min(w, 100) preserves a total of 100.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-rpo-lag-bound-canary-sum-100) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4689) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
