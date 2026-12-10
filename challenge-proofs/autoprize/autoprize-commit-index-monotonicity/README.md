# Commit index monotonicity

**Proved for the AutoPrize model.** A sequence of maximum-with-candidate updates cannot decrease the modeled commit index.

[Original specification](https://autoprize.org/challenges/s3-consensus-raft-commit-mono-commit-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3629) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Induct on the list of candidates and generalize the starting index.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
