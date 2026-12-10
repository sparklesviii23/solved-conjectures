# Unanimous vote gate

**Proved for the AutoPrize model.** The modeled commit gate returns false if the affirmative count is less than the total.

[Original specification](https://autoprize.org/challenges/s3-consensus-raft-commit-mono-2pc-unanimous) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3643) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Strict inequality contradicts the equality required for true.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
