# TCP RFC 7323 Window Scale <= 14: Window Shift Distance Non-Negative & Exact

**Proved for the AutoPrize model.** If s exceeds h then adding the positive shift s − h to h gives exactly s.

[Original specification](https://autoprize.org/challenges/n2-tcp-ip-tcp-wscale-shift-shift-bound) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=10219) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. Accepted proof; 3 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
