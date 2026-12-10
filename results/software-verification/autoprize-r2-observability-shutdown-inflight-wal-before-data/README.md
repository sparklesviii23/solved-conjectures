# Graceful Shutdown In-Flight -> 0: WAL-Before-Data Flush Invariant

**Proved for the AutoPrize model.** If a page position passes the flush test at one flushed position, it passes at every greater flushed position.

[Original specification](https://autoprize.org/challenges/r2-observability-shutdown-inflight-wal-before-data) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5141) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
