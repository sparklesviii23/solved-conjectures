# Priority Inheritance Inversion Fix: Priority Scheduler Aging Safety (0 < maxPrio)

**Proved for the AutoPrize model.** Priority Inheritance Inversion Fix: Priority Scheduler Aging Safety (0 < maxPrio)

[Original specification](https://autoprize.org/challenges/r1-runtime-prio-inherit-chain-prio-aging-safe) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=7121) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
