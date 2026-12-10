# HTTP/1.1 -> Proxy -> HTTP/2 Framing: Zero-Loss Graceful Shutdown Closure

**Proved for the AutoPrize model.** The specified stop operation sets ready to false and inflight to zero, and leaves committed no greater than flushed.

[Original specification](https://autoprize.org/challenges/z1-closure-full-smug-proxy-closure-drain) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8486) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Very Hard. First accepted solve; 10 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
