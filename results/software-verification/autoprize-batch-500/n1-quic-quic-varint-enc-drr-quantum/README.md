# QUIC RFC 9000 VarInt Minimal Enc: Deficit Round-Robin Quantum Fairness Bound

**Proved for the AutoPrize model.** The next deficit never exceeds the old deficit plus the fixed service quantum 64.

[Original specification](https://autoprize.org/challenges/n1-quic-quic-varint-enc-drr-quantum) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=10275) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. Accepted proof; 3 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
