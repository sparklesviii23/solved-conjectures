# HTTP/1.1 -> Proxy -> HTTP/2 Framing: End-to-End Complete Auditability Over Request Streams

**Proved for the AutoPrize model.** The fold over a list of Boolean requests preserves mutations ≤ audits by incrementing both together or neither.

[Original specification](https://autoprize.org/challenges/z1-closure-full-smug-proxy-closure-audit) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8489) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Very Hard. First accepted solve; 10 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
