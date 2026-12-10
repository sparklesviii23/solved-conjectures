# Single-Decree Paxos Quorum Overlap: Strict Majority Quorum Intersection

**Proved for the AutoPrize model.** If q is a strict majority of n and both a and b are between q and n, then a + b > n.

[Original specification](https://autoprize.org/challenges/s3-consensus-paxos-quorum-inter-quorum-overlap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4682) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
