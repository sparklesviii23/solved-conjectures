# WAL 2PC Prepare-Before-Vote: Monotonic Counter / Histogram Cumulative Bound

**Proved for the AutoPrize model.** Folding addition over any finite list of natural-number increments never reduces the starting counter.

[Original specification](https://autoprize.org/challenges/s1-wal-wal-2pc-prepare-counter-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4707) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
