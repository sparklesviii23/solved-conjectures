# Fencing -> Raft -> WAL -> FS Closure: Zero-Downtime Rolling Upgrade Monotonicity

**Proved for the AutoPrize model.** The upgrade predicate returns true only when the generation does not decrease and available capacity meets the stated minimum.

[Original specification](https://autoprize.org/challenges/z1-closure-full-raft-fence-closure-upgrade) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4666) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
