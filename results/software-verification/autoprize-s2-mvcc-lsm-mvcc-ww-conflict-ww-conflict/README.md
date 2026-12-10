# MVCC First-Committer-Wins Guard: First-Committer-Wins Write-Write Exclusion

**Proved for the AutoPrize model.** The commit predicate returns false if the latest commit is strictly later than the snapshot.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-mvcc-ww-conflict-ww-conflict) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4921) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
