# W3C Trace -> Proxy -> gRPC -> DB: End-to-End Crash-Consistent Idempotent Retry

**Proved for the AutoPrize model.** Starting with a false applied flag, any positive number of retries increments the natural-number counter exactly once.

[Original specification](https://autoprize.org/challenges/r3-e2e-comp-e2e-trace-prop-full-e2e-idemp-retry) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9896) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
