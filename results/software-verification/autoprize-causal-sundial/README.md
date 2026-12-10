# The Causal Sundial

**Proved for the AutoPrize model.** Clamping a finish time to the start or later produces exactly the positive elapsed interval and reconstructs the clamped end.

[Original challenge](https://autoprize.org/challenges/r2-observability-shutdown-inflight-span-time-ord) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
