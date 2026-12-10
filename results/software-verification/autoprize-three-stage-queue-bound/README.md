# Three-stage queue bound

**Proved for the AutoPrize model.** If each of three modeled queue occupancies is at most cap, their sum is at most 3·cap.

[Original specification](https://autoprize.org/challenges/r3-e2e-comp-e2e-wal-raft-mvcc-e2e-backpress) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3642) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Add the three upper bounds. The spec counts queue entries rather than bytes of real memory.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
