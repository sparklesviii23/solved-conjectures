# The Saturating Vault

**Proved for the AutoPrize model.** The cache count stays at or below 512 under every finite sequence of insertions and removals.

[Original challenge](https://autoprize.org/challenges/s2-mvcc-lsm-lsm-memtable-freeze-cache-cap-inv) (AutoPrize: hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
