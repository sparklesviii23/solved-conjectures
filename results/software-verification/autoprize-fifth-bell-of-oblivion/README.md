# The Fifth Bell of Oblivion

**Proved for the AutoPrize model.** At or after five attempts, the modeled dead-letter routing flag is true.

[Original specification](https://autoprize.org/challenges/q1-msg-dlq-retry-cap-dlq-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4505) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Dead-Letter Queue Max-Retry Routing: Dead-Letter Queue Max-Retry Routing](https://autoprize.org/challenges/q1-msg-dlq-retry-cap-dlq-cap) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
