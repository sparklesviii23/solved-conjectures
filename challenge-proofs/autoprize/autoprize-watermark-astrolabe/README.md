# The Watermark Astrolabe

**Proved for the AutoPrize model.** Given a watermark no greater than the end of the log, its update neither retreats nor passes the end.

[Original specification](https://autoprize.org/challenges/q1-msg-kafka-hwm-bound-hwm-le-leo) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4503) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: High-Watermark <= Log-End-Offset: High-Watermark <= Log-End-Offset Invariant](https://autoprize.org/challenges/q1-msg-kafka-hwm-bound-hwm-le-leo) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
