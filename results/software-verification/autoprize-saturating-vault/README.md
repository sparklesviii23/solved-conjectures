# The Saturating Vault

**Proved for the AutoPrize model.** The cache count stays at or below 512 under every finite sequence of insertions and removals.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-lsm-memtable-freeze-cache-cap-inv) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4033) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

The cache count stays at or below 512 under every finite sequence of insertions and removals.

[Original challenge title: LSM Immutable MemTable Ordering: Cache Eviction Capacity Invariant](https://autoprize.org/challenges/s2-mvcc-lsm-lsm-memtable-freeze-cache-cap-inv) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
