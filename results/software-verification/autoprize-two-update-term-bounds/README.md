# Two-update term bounds

**Proved for the AutoPrize model.** After two modeled term updates, the final term is at least the initial term and first request.

[Original specification](https://autoprize.org/challenges/s3-consensus-raft-commit-mono-term-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3746) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Apply the maximum bounds for each step and chain them.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
