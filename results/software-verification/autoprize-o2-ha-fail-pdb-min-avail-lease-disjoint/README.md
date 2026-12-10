# Pod Disruption Budget Min-Available: Leader Lease Non-Overlap Exclusion

**Proved for the AutoPrize model.** For natural-number times and skew, if old expiry plus skew is strictly earlier than new start, old expiry is earlier than new start.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-pdb-min-avail-lease-disjoint) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4690) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
