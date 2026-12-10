# The Kilocell Glasshouse

**Proved for the AutoPrize model.** Every finite sequence of saturated insertions and truncated removals preserves the bound of 1024 on the cache count.

[Original challenge](https://autoprize.org/challenges/s2-mvcc-lsm-bloom-no-false-neg-cache-cap-inv) (AutoPrize: hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
