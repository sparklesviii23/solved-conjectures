# The Evacuation Hourglass

**Proved for the AutoPrize model.** Starting with n in-flight operations, n drain steps leave zero; the auxiliary theorem gives the remainder for any step budget.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-region-drain-0-region-drain) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4469) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Region Evacuation In-Flight Drain -> 0: Region Evacuation In-Flight Drain To Zero](https://autoprize.org/challenges/o2-ha-fail-region-drain-0-region-drain) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
