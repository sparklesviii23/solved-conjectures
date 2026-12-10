# HTTP/1.1 -> Proxy -> HTTP/2 Framing: Zero-Downtime Rolling Upgrade Monotonicity

**Proved for the AutoPrize model.** A true Boolean upgrade check implies that the generation does not decrease and availability meets the specified minimum.

[Original specification](https://autoprize.org/challenges/z1-closure-full-smug-proxy-closure-upgrade) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8488) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Very Hard. First accepted solve; 10 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
