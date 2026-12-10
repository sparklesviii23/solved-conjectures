# Newest-version selection

**Proved for the AutoPrize model.** The chosen pair carries the maximum of the two supplied sequence numbers.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-bloom-no-false-neg-lsm-newest-wins) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3630) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Split on their order; the model says nothing about network delivery or conflict semantics.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
