# Webhook Exponential Backoff Ceiling: Producer Batch Byte-Size Ceiling

**Proved for the AutoPrize model.** If the current size is at most 3600, the conditional addition keeps the size at most 3600.

[Original specification](https://autoprize.org/challenges/q1-msg-wh-backoff-cap-batch-byte-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8806) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Very Hard. First accepted solve; 10 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
