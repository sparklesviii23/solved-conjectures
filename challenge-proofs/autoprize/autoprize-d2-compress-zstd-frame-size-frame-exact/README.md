# zstd Frame Content-Size Exact Bound: Frame Content-Size Exact Match Verification

**Proved for the AutoPrize model.** The modeled finish check accepts only when the decoded size equals the declared size.

[Original specification](https://autoprize.org/challenges/d2-compress-zstd-frame-size-frame-exact) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4971) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
