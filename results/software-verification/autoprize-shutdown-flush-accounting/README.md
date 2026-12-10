# Shutdown flush accounting

**Proved for the AutoPrize model.** The modeled shutdown clears the in-flight count and raises the flushed position to at least the committed position.

[Original specification](https://autoprize.org/challenges/r3-e2e-comp-e2e-backpress-full-e2e-drain-durability) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3734) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

The reset is definitional; the flush bound follows from the maximum.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
