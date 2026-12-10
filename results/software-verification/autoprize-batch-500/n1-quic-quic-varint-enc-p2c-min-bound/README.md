# QUIC RFC 9000 VarInt Minimal Enc: Power-of-Two-Choices Load Selection Optimality

**Proved for the AutoPrize model.** The minimum of two natural loads is one of those loads and is at most both.

[Original specification](https://autoprize.org/challenges/n1-quic-quic-varint-enc-p2c-min-bound) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=10177) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. Accepted proof; 3 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
