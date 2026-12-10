# At-Least-Once + Dedup = Exactly-Once: Dead-Letter Queue Max-Retry Routing

**Proved for the AutoPrize model.** At any attempt count at least 1024, the maximum-retry routing predicate returns true.

[Original specification](https://autoprize.org/challenges/q1-msg-eos-idemp-dedup-dlq-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5009) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
