# eBPF Register umin/umax Tracking: Priority Scheduler Aging Safety (0 < maxPrio)

**Proved for the AutoPrize model.** With positive maximum and initial priority no larger than it, the one-step priority update lies between the initial priority and the maximum.

[Original specification](https://autoprize.org/challenges/n3-wg-ebpf-ebpf-reg-tnum-range-prio-aging-safe) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=10258) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Hard. Accepted proof; 3 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
