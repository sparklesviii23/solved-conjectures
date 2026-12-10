# The Glass-Ceiling Clock

**Proved for the AutoPrize model.** For a delay at most its cap, doubling and clamping cannot decrease the delay or exceed the cap.

[Original challenge](https://autoprize.org/challenges/n2-tcp-ip-tcp-3way-hs-rto-backoff-mono) (AutoPrize: hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
