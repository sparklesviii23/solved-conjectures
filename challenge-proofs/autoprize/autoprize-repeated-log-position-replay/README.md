# Repeated log-position replay

**Proved for the AutoPrize model.** Applying the same record position twice has the same result as applying it once.

[Original specification](https://autoprize.org/challenges/r2-observability-prom-label-card-replay-idemp) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3731) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

After the first maximum, the record position no longer exceeds the stored one.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
