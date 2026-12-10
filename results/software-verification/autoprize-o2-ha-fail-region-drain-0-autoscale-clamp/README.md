# Region Evacuation In-Flight Drain -> 0: Autoscaler Replica Min/Max Bounds

**Proved for the AutoPrize model.** If lo ≤ hi, clamping the desired count as min(hi, max(lo, desired)) produces a count in [lo, hi].

[Original specification](https://autoprize.org/challenges/o2-ha-fail-region-drain-0-autoscale-clamp) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4688) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
