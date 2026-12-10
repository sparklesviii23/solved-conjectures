# The Broken Constellation

**Proved for the AutoPrize model.** In a nonempty population of k cells, the modeled survivor count after one failure plus one equals k.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-cell-blast-rad-cell-blast-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4468) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Cell-Based Architecture Blast Radius: Cell-Based Blast Radius Fraction Bound](https://autoprize.org/challenges/o2-ha-fail-cell-blast-rad-cell-blast-cap) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
