# The ARIES Chronometer

**Proved for the AutoPrize model.** Folding any finite list of natural increments over an initial count never lowers it; the final count is precisely the initial count plus the list sum.

[Original specification](https://autoprize.org/challenges/s1-wal-wal-aries-redo-counter-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4482) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: ARIES Repeating-History Redo: Monotonic Counter / Histogram Cumulative Bound](https://autoprize.org/challenges/s1-wal-wal-aries-redo-counter-mono) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
