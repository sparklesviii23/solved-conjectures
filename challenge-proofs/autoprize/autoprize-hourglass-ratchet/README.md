# The Hourglass Ratchet

**Proved for the AutoPrize model.** A delay at most 3,600 does not decrease when doubled and capped at 3,600, and cannot pass that ceiling.

[Original specification](https://autoprize.org/challenges/q1-msg-wh-backoff-cap-backoff-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4501) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Webhook Exponential Backoff Ceiling: Exponential Backoff Ceiling & Monotonicity](https://autoprize.org/challenges/q1-msg-wh-backoff-cap-backoff-cap) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
