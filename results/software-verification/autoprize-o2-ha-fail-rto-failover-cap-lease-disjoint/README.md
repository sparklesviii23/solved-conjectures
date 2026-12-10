# Automated Failover RTO Time Bound: Leader Lease Non-Overlap Exclusion

**Proved for the AutoPrize model.** An old expiration strictly precedes a start that is greater than the expiration plus nonnegative skew.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-rto-failover-cap-lease-disjoint) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6805) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
