# AMQP/NATS Prefetch Credit Conservation: Exactly-Once Delivery Via Idempotent Dedup

**Proved for the AutoPrize model.** Starting unmarked with counter n, the counter is n+1 after both the first and the second delivery.

[Original specification](https://autoprize.org/challenges/q1-msg-mq-credit-flow-eos-dedup) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9015) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Very Hard. First accepted solve; 10 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
