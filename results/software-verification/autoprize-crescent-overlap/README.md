# The Crescent Overlap

**Proved for the AutoPrize model.** For quorum counts w and r at most n whose sum exceeds n, the overlap lower bound w+r−n is positive and cannot exceed either count.

[Original challenge](https://autoprize.org/challenges/r3-e2e-comp-e2e-acme-ct-ocsp-e2e-quorum-durability) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
