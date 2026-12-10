# AMQP/NATS Prefetch Credit Conservation: Exponential Backoff Ceiling & Monotonicity

**Proved for the AutoPrize model.** If the initial delay is at most 256, its doubled, capped value is between the old delay and 256.

[Original specification](https://autoprize.org/challenges/q1-msg-mq-credit-flow-backoff-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8947) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
