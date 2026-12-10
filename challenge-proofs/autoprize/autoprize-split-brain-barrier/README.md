# The Split-Brain Barrier

**Proved for the AutoPrize model.** If two groups fit in a population without overlap, they cannot both hold a strict majority.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-active-active-cr-split-brain-quor) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4032) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

If two groups fit in a population without overlap, they cannot both hold a strict majority.

[Original challenge title: Active-Active Conflict-Free Merge: Multi-Region Strict-Majority Split-Brain Guard](https://autoprize.org/challenges/o2-ha-fail-active-active-cr-split-brain-quor) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
