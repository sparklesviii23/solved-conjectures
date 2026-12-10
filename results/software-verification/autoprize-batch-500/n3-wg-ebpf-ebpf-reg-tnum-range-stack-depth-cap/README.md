# eBPF Register umin/umax Tracking: Verifier Stack / Call-Frame Depth Bound

**Proved for the AutoPrize model.** For natural sizes, successful allocation returns at least the initial count and no more than 4096.

[Original specification](https://autoprize.org/challenges/n3-wg-ebpf-ebpf-reg-tnum-range-stack-depth-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=10448) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. Accepted proof; 3 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
