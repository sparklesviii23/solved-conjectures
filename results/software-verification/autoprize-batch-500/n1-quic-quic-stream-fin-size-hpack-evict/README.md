# QUIC Stream Final Size Invariant: Dynamic Table Eviction Capacity Bound

**Proved for the AutoPrize model.** The three-branch insertion rule returns a size no greater than the capacity, even if the original size was too large.

[Original specification](https://autoprize.org/challenges/n1-quic-quic-stream-fin-size-hpack-evict) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=10223) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. Accepted proof; 3 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
