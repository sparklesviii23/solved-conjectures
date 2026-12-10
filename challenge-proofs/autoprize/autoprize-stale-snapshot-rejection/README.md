# Stale snapshot rejection

**Proved for the AutoPrize model.** A snapshot older than the latest version is rejected by the modeled commit check.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-bloom-no-false-neg-ww-conflict) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3735) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

A strict inequality contradicts the reversed weak inequality tested by the check.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
