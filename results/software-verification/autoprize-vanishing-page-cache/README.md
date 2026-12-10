# The Vanishing Page Cache

**Proved for the AutoPrize model.** The flush counter after k steps is exactly the initial dirty count minus k, truncated at zero.

[Original challenge](https://autoprize.org/challenges/k2-vmm-fs-fs-atomic-rename-dirty-wb-zero) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
