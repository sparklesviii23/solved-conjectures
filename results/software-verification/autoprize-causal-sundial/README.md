# The Causal Sundial

**Proved for the AutoPrize model.** Clamping a finish time to the start or later produces exactly the positive elapsed interval and reconstructs the clamped end.

[Original specification](https://autoprize.org/challenges/r2-observability-shutdown-inflight-span-time-ord) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4509) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Graceful Shutdown In-Flight -> 0: Span / Event Start <= End Timestamp Ordering](https://autoprize.org/challenges/r2-observability-shutdown-inflight-span-time-ord) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
