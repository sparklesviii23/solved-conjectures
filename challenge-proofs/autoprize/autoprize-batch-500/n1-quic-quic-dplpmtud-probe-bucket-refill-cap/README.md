# QUIC DPLPMTUD Probe Size Clamping: Token Bucket Refill Burst Ceiling

**Proved for the AutoPrize model.** Starting with a count at most 1500, adding a natural amount and clipping at that ceiling neither reduces the count nor exceeds the ceiling.

[Original specification](https://autoprize.org/challenges/n1-quic-quic-dplpmtud-probe-bucket-refill-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=10194) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. Accepted proof; 3 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
