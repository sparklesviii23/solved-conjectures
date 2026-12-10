# Region Evacuation In-Flight Drain -> 0: Pod Disruption Budget Min-Available Guard

**Proved for the AutoPrize model.** If the Boolean eviction test succeeds, one fewer ready instance still meets the minimum.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-region-drain-0-pdb-min-avail) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6631) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
