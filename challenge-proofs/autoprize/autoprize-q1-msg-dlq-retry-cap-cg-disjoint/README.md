# Dead-Letter Queue Max-Retry Routing: Consumer Group Partition Ownership Disjointness

**Proved for the AutoPrize model.** For a positive number n of consumers, the partition owner computed as part modulo n is strictly less than n.

[Original specification](https://autoprize.org/challenges/q1-msg-dlq-retry-cap-cg-disjoint) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5045) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
