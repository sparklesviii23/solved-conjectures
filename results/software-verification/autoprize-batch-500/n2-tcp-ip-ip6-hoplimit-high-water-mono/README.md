# IPv6 Hop-Limit Decrement Safety: High-Water Mark Monotonicity

**Proved for the AutoPrize model.** Starting at h and applying max with s1 and then s2 yields a value at least h, s1 and s2.

[Original specification](https://autoprize.org/challenges/n2-tcp-ip-ip6-hoplimit-high-water-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=10281) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. Accepted proof; 3 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
