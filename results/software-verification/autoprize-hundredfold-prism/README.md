# The Hundredfold Prism

**Proved for the AutoPrize model.** The two modeled canary traffic weights sum to 100 for any requested weight, even one above 100.

[Original challenge](https://autoprize.org/challenges/o2-ha-fail-canary-weight-sum-canary-sum-100) (AutoPrize: hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
