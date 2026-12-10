# Blue/Green Canary Weight Conservation: Region Evacuation In-Flight Drain To Zero

**Proved for the AutoPrize model.** The recursively defined n-step unit drain of an initial count n reaches zero.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-canary-weight-sum-region-drain) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6634) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
