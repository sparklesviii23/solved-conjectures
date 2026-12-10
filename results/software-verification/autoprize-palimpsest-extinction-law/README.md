# The Palimpsest Extinction Law

**Proved for the AutoPrize model.** Flushing n dirty pages for n steps leaves zero. In fact k flush steps leave the starting count minus k, truncated at zero.

[Original challenge](https://autoprize.org/challenges/k2-vmm-fs-fs-dir-fsync-dirty-wb-zero) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
