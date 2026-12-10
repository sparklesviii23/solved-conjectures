# PDB -> Readiness -> GOAWAY -> Fsync: End-to-End Bounded Memory Across All Pipeline Buffers

**Proved for the AutoPrize model.** If four natural-valued counters are each at most cap, their sum is at most 4 × cap.

[Original specification](https://autoprize.org/challenges/z1-closure-full-ha-drain-closure-mem) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6624) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
