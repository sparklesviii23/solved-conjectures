# Doublewrite Buffer Torn-Page Fix: WAL LSN / Generation Strict Monotonicity

**Proved for the AutoPrize model.** Two positive record lengths produce two consecutive strict increases of the log position.

[Original specification](https://autoprize.org/challenges/s1-wal-wal-doublewrite-buf-lsn-strict-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6812) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
