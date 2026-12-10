# Paxos Phase-2b Value Safety: Commit Index / Tree Head Monotonicity

**Proved for the AutoPrize model.** Starting from any natural-number index, a left fold of maximum over a finite list returns at least that index.

[Original specification](https://autoprize.org/challenges/s3-consensus-paxos-p2b-value-commit-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4685) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
