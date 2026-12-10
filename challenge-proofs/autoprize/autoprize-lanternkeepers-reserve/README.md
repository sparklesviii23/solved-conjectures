# The Lanternkeeper’s Reserve

**Proved for the AutoPrize model.** If the eviction check grants a request, removing one ready pod leaves at least the minimum required count.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-pdb-min-avail-pdb-min-avail) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4467) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Pod Disruption Budget Min-Available: Pod Disruption Budget Min-Available Guard](https://autoprize.org/challenges/o2-ha-fail-pdb-min-avail-pdb-min-avail) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
