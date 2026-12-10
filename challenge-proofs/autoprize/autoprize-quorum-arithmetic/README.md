# Quorum arithmetic

**Proved for the AutoPrize model.** The sum of two modeled group sizes of at least 2f+1 is at least (3f+1)+(f+1).

[Original specification](https://autoprize.org/challenges/s3-consensus-raft-commit-mono-byz-3f1) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3369) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Add the two lower bounds. Inclusion–exclusion explains the corresponding overlap interpretation; the Lean challenge itself states only the arithmetic inequality, not a theorem about a deployed consensus protocol.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
