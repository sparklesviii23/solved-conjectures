# Log Compaction Tombstone Retention: High-Watermark <= Log-End-Offset Invariant

**Proved for the AutoPrize model.** If the old watermark h is at most log end l, then min(max(h,c),l) lies between h and l for every candidate c.

[Original specification](https://autoprize.org/challenges/q1-msg-log-compact-tomb-hwm-le-leo) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5005) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
