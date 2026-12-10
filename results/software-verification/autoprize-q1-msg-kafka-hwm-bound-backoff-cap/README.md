# High-Watermark <= Log-End-Offset: Exponential Backoff Ceiling & Monotonicity

**Proved for the AutoPrize model.** Doubling a delay and clamping to the cap is nondecreasing on the interval below the cap.

[Original specification](https://autoprize.org/challenges/q1-msg-kafka-hwm-bound-backoff-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6802) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
