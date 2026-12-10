# Multi-Region Quorum Split-Brain Guard: Pod Disruption Budget Min-Available Guard

**Proved for the AutoPrize model.** If the Boolean eviction gate accepts, the minimum available count is at most the ready count minus one.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-split-brain-quor-pdb-min-avail) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4693) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
