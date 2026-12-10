# eBPF -> QUIC -> HTTP/3 -> MVCC Closure: End-to-End Bounded Memory Across All Pipeline Buffers

**Proved for the AutoPrize model.** If each of four natural-number queue counts is at most cap, their sum is at most four times cap.

[Original specification](https://autoprize.org/challenges/z1-closure-full-quic-h3-db-closure-mem) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=8526) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. First accepted solve; 6 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
