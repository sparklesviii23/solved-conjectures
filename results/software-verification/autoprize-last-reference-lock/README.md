# The Last-Reference Lock

**Proved for the AutoPrize model.** Decrementing a reference counter larger than one never sets the free flag and subtracts exactly one.

[Original challenge](https://autoprize.org/challenges/k2-vmm-fs-fs-atomic-rename-cow-refcnt) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
