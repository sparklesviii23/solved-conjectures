# Chronos at the Turnstile

**Proved for the AutoPrize model.** Before a job’s due time, its Boolean due gate is false.

[Original specification](https://autoprize.org/challenges/q1-msg-delay-queue-due-delay-non-early) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4500) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Delayed Job Non-Early Execution Gate: Delayed Job Non-Early Execution Gate](https://autoprize.org/challenges/q1-msg-delay-queue-due-delay-non-early) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
