# Semaphore conservation

**Proved for the AutoPrize model.** A modeled acquire or release preserves the sum of available and in-use permits.

[Original specification](https://autoprize.org/challenges/r1-runtime-mpsc-queue-fifo-sem-permit-conserve) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3301) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

A successful transition moves one permit between the two counters; a blocked transition leaves both unchanged.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. This establishes only the theorem in that specification, not a property of a production implementation. The solution was developed with AI assistance and submitted as `sparklesviii23`.
