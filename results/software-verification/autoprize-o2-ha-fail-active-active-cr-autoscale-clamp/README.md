# Active-Active Conflict-Free Merge: Autoscaler Replica Min/Max Bounds

**Proved for the AutoPrize model.** Clamping a natural-number replica target between ordered lower and upper bounds stays within both.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-active-active-cr-autoscale-clamp) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6804) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
