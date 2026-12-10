# Canonical Realpath Prefix Containment: Per-Tenant Storage Block Quota Ceiling

**Proved for the AutoPrize model.** Given usage not exceeding the quota, a conditional block allocation returns usage between the original usage and quota, inclusive.

[Original specification](https://autoprize.org/challenges/k2-vmm-fs-fs-path-norm-abs-quota-conserve) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=9472) · [Lean source](Solution.lean) · [Verification record](source.json)

AutoPrize ratings: Very Hard. Accepted proof; 5 points. This verifies the standalone Lean statement, not deployed software.

To replay from this directory, run `bash ../../verify-autoprize.sh .` with Lean 4.36.0, Python 3 and curl. The script retrieves the original specification and verifies its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`. See the [MIT license](../../LICENSE).
