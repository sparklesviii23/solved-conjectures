# DTLS 1.3 Exponential RTO Backoff: Exponential Backoff Monotonicity & Ceiling

**Proved for the AutoPrize model.** If cur ≤ cap, doubling cur and taking the minimum with cap gives a value between cur and cap inclusive.

[Original specification](https://autoprize.org/challenges/t3-dtls13-dtls13-rto-backoff-rto-backoff-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=10154) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
