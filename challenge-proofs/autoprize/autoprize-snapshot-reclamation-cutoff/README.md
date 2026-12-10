# Snapshot reclamation cutoff

**Proved for the AutoPrize model.** An eligible snapshot cutoff is no greater than the active bound if the oldest snapshot is no greater than that bound.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-bloom-no-false-neg-gc-horizon) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3729) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Unpack the Boolean eligibility check and apply transitivity.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
