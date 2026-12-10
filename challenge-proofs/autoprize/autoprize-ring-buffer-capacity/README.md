# Ring-buffer capacity

**Proved for the AutoPrize model.** A push preserves head ≤ tail and occupancy ≤ 1,024 in the bounded enqueue model.

[Original specification](https://autoprize.org/challenges/r1-runtime-spsc-ring-bounds-ring-non-overwrite) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3282) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Split on whether space remains. A successful push adds exactly one to the tail; a refused push leaves the state unchanged.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. This establishes only the theorem in that specification, not a property of a production implementation. The solution was developed with AI assistance and submitted as `sparklesviii23`.
