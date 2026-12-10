# SLO Error-Budget Auto-Rollback Trigger: Region Evacuation In-Flight Drain To Zero

**Proved for the AutoPrize model.** Applying n saturating decrements to initial count n returns zero.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-slo-auto-rollbk-region-drain) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4694) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
