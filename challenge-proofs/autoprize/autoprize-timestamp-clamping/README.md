# Timestamp clamping

**Proved for the AutoPrize model.** The clamped finish is at least the start; adding the resulting duration to the start recovers the clamped finish.

[Original specification](https://autoprize.org/challenges/r2-observability-health-ready-latch-span-time-ord) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3736) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Use the lower bound for a maximum and cancel natural subtraction.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
