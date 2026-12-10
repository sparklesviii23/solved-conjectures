# The Echo That Writes Once

**Proved for the AutoPrize model.** Starting unfinished with w writes, any positive number of modelled retries leaves exactly w+1 writes.

[Original challenge](https://autoprize.org/challenges/z1-closure-full-ha-drain-closure-idemp) (AutoPrize: hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
