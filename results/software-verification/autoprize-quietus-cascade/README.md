# The Quietus Cascade

**Proved for the AutoPrize model.** After k drain steps from n active requests, exactly n minus k remain, truncated at zero.

[Original specification](https://autoprize.org/challenges/r2-observability-feature-flag-buck-drain-to-zero) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4512) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Feature Flag Rollout Monotonicity: Graceful Shutdown In-Flight Request Drain](https://autoprize.org/challenges/r2-observability-feature-flag-buck-drain-to-zero) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
