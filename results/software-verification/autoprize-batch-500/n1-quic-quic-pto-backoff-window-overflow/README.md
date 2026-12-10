# QUIC PTO Exponential Backoff: Window Update Upper-Bound Overflow Guard

**Proved for the AutoPrize model.** A successful update strictly increases the natural count and stays below or equal to 60000.

[Original specification](https://autoprize.org/challenges/n1-quic-quic-pto-backoff-window-overflow) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=10455) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. Accepted proof; 3 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
