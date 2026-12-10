# eBPF Register umin/umax Tracking: Ring Buffer Consumer Non-Underflow

**Proved for the AutoPrize model.** For ordered head/tail counters, advancing head only while strictly below tail leaves head monotone and no larger than tail.

[Original specification](https://autoprize.org/challenges/n3-wg-ebpf-ebpf-reg-tnum-range-ring-pop-safe) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=10282) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. Accepted proof; 3 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
