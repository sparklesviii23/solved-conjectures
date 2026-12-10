# Raft Joint-Consensus Intersection: Quorum Distinct-Operator Diversity Floor

**Proved for the AutoPrize model.** Passing the operator-count gate with threshold 4 implies that one more than the count is strictly greater than 4.

[Original specification](https://autoprize.org/challenges/s3-consensus-raft-joint-quorum-sct-diversity) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4683) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
