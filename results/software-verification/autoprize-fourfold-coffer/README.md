# The Fourfold Coffer

**Proved for the AutoPrize model.** The total of four natural-number buffer sizes each bounded by cap is at most four times cap; all four at cap attain this bound.

[Original specification](https://autoprize.org/challenges/z1-closure-full-raft-fence-closure-mem) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4457) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Fencing -> Raft -> WAL -> FS Closure: End-to-End Bounded Memory Across All Pipeline Buffers](https://autoprize.org/challenges/z1-closure-full-raft-fence-closure-mem) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
