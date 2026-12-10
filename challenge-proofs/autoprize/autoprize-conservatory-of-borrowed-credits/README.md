# The Conservatory of Borrowed Credits

**Proved for the AutoPrize model.** Dispatch preserves the sum of in-flight work and credits; the same sum is invariant under any finite number of dispatches.

[Original specification](https://autoprize.org/challenges/q1-msg-mq-credit-flow-credit-conserve) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4502) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: AMQP/NATS Prefetch Credit Conservation: Consumer Prefetch Credit Conservation](https://autoprize.org/challenges/q1-msg-mq-credit-flow-credit-conserve) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
