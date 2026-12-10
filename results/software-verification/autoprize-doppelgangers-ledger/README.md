# The Doppelgänger’s Ledger

**Proved for the AutoPrize model.** For a count greater than one, decrement leaves the free flag false and subtracts exactly one. The flag is proved equivalent to having at most one reference before the step.

[Original challenge](https://autoprize.org/challenges/k2-vmm-fs-fs-dir-fsync-cow-refcnt) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
