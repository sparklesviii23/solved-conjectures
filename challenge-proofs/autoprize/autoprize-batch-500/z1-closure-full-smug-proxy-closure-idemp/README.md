# HTTP/1.1 -> Proxy -> HTTP/2 Framing: End-to-End Multi-Retry Exactly-Once Closure

**Proved for the AutoPrize model.** From a false done flag and write count w, any positive number of model retries leaves the count at w+1.

[Original specification](https://autoprize.org/challenges/z1-closure-full-smug-proxy-closure-idemp) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8234) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
