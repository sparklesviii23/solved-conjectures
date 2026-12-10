# Multi-Tier Load-Shedding Monotonicity: Multi-Region Strict-Majority Split-Brain Guard

**Proved for the AutoPrize model.** If two natural group sizes sum to at most the total, both cannot have strict majority size.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-load-shed-tier-split-brain-quor) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6636) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
