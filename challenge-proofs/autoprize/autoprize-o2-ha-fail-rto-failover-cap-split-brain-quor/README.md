# Automated Failover RTO Time Bound: Multi-Region Strict-Majority Split-Brain Guard

**Proved for the AutoPrize model.** Two regional counts with sum at most n cannot each be strictly more than half of n.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-rto-failover-cap-split-brain-quor) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4696) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
