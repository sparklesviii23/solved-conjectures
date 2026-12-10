# Graceful shutdown

**Proved for the AutoPrize model.** Completing n modeled requests starting with n active reduces the count to zero.

[Original specification](https://autoprize.org/challenges/r2-observability-shutdown-inflight-drain-to-zero) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3304) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Generalize to an arbitrary initial count: after n steps the result is truncated subtraction of n from that count.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. This establishes only the theorem in that specification, not a property of a production implementation. The solution was developed with AI assistance and submitted as `sparklesviii23`.
