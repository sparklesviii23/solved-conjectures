# Filesystem Per-Tenant Block Quota: Per-Tenant Storage Block Quota Ceiling

**Proved for the AutoPrize model.** Starting within quota, the modeled allocation returns a usage between the original usage and quota, inclusive.

[Original specification](https://autoprize.org/challenges/k2-vmm-fs-fs-quota-blocks-quota-conserve) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4934) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
