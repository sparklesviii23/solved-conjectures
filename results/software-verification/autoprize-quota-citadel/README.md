# The Quota Citadel

**Proved for the AutoPrize model.** Every finite sequence of charges and releases respects the initial upper bound of 100,000.

[Original specification](https://autoprize.org/challenges/k1-syscall-cgroup-cpu-quota-multi-charge) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4028) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Every finite sequence of charges and releases respects the initial upper bound of 100,000.

[Original challenge title: cgroup v2 cpu.max Bandwidth Cap: Multi-Step Cgroup Quota Invariant](https://autoprize.org/challenges/k1-syscall-cgroup-cpu-quota-multi-charge) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
