# Dead-Letter Queue Max-Retry Routing: Consumer Prefetch Credit Conservation

**Proved for the AutoPrize model.** Dispatching one available credit, or leaving a zero-credit state unchanged, preserves the sum of in-flight work and credits.

[Original specification](https://autoprize.org/challenges/q1-msg-dlq-retry-cap-credit-conserve) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5000) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
