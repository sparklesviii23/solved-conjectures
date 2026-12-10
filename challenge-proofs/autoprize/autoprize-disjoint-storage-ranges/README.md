# Disjoint storage ranges

**Proved for the AutoPrize model.** If the first upper endpoint is below the second lower endpoint, no key can lie in both inclusive ranges.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-bloom-no-false-neg-lsm-disjoint) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3632) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

A key in both would have to be simultaneously at most the first upper endpoint and at least the second lower endpoint.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
