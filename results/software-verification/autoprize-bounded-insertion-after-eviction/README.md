# Bounded insertion after eviction

**Proved for the AutoPrize model.** The modeled insertion returns a size no greater than its configured maximum.

[Original specification](https://autoprize.org/challenges/e2-lb-rl-lb-hrw-rendezvous-hpack-evict) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3740) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Unfold insertion and check the capacity and eviction branches.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
