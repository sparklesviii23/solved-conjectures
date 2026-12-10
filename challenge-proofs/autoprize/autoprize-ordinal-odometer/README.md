# The Ordinal Odometer

**Proved for the AutoPrize model.** Publishing k times from offset s yields exactly s+k.

[Original specification](https://autoprize.org/challenges/q1-msg-kafka-offset-mono-offset-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4504) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Partition Offset Strict Monotonicity: Partition Offset Strict Monotonicity](https://autoprize.org/challenges/q1-msg-kafka-offset-mono-offset-mono) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
