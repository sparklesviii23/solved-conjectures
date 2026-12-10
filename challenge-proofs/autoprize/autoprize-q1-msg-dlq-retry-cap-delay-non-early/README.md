# Dead-Letter Queue Max-Retry Routing: Delayed Job Non-Early Execution Gate

**Proved for the AutoPrize model.** The scheduling predicate returns false whenever the current time precedes the due time.

[Original specification](https://autoprize.org/challenges/q1-msg-dlq-retry-cap-delay-non-early) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5046) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
