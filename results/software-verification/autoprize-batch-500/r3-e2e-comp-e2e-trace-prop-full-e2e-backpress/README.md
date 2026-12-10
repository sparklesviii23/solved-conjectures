# W3C Trace -> Proxy -> gRPC -> DB: End-to-End Backpressure Memory Ceiling

**Proved for the AutoPrize model.** The sum of three natural-number queue sizes, each no larger than cap, is no larger than 3 × cap.

[Original specification](https://autoprize.org/challenges/r3-e2e-comp-e2e-trace-prop-full-e2e-backpress) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9884) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
