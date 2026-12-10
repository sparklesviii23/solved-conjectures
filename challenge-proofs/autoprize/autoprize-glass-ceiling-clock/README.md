# The Glass-Ceiling Clock

**Proved for the AutoPrize model.** For a delay at most its cap, doubling and clamping cannot decrease the delay or exceed the cap.

[Original specification](https://autoprize.org/challenges/n2-tcp-ip-tcp-3way-hs-rto-backoff-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4464) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: TCP RFC 9293 3-Way Handshake FSM: Exponential Backoff Monotonicity & Ceiling](https://autoprize.org/challenges/n2-tcp-ip-tcp-3way-hs-rto-backoff-mono) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
