# Kepler’s Quota Orrery

**Proved for the AutoPrize model.** Starting within quota, an allocation leaves usage between its initial value and the quota inclusive.

[Original specification](https://autoprize.org/challenges/k2-vmm-fs-fs-atomic-rename-quota-conserve) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4478) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: POSIX Atomic rename+fsync Durability: Per-Tenant Storage Block Quota Ceiling](https://autoprize.org/challenges/k2-vmm-fs-fs-atomic-rename-quota-conserve) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
