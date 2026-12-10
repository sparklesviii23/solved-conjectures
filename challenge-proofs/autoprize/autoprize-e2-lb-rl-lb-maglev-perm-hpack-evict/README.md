# Maglev Lookup Table Coverage: Dynamic Table Eviction Capacity Bound

**Proved for the AutoPrize model.** The three-way insertion rule (clear, append, or replace with the entry) never returns a size greater than the supplied capacity.

[Original specification](https://autoprize.org/challenges/e2-lb-rl-lb-maglev-perm-hpack-evict) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4992) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
