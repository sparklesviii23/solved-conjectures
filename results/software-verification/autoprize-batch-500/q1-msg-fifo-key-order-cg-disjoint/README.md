# Per-Key Partition FIFO Order Guarantee: Consumer Group Partition Ownership Disjointness

**Proved for the AutoPrize model.** For positive n, the numerical owner part modulo n is strictly below n.

[Original specification](https://autoprize.org/challenges/q1-msg-fifo-key-order-cg-disjoint) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9010) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Very Hard. First accepted solve; 10 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
