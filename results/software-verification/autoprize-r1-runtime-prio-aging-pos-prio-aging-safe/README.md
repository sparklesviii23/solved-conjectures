# Priority Scheduler Aging (0<maxP): Priority Scheduler Aging Safety (0 < maxPrio)

**Proved for the AutoPrize model.** A single saturating priority increment never lowers a valid priority or exceeds its positive maximum.

[Original specification](https://autoprize.org/challenges/r1-runtime-prio-aging-pos-prio-aging-safe) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5055) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
