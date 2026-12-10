# Cuckoo Filter Kickout Bound: First-Committer-Wins Write-Write Exclusion

**Proved for the AutoPrize model.** A strictly later latest commit makes the given commit predicate false.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-cuckoo-evict-bound-ww-conflict) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6815) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
