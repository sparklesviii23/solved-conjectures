# The One-Write Paradox

**Proved for the AutoPrize model.** The first retry records one write; any number of further retries leaves the result unchanged.

[Original specification](https://autoprize.org/challenges/z1-closure-full-raft-fence-closure-idemp) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4027) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

The first retry records one write; any number of further retries leaves the result unchanged.

[Original challenge title: Fencing -> Raft -> WAL -> FS Closure: End-to-End Multi-Retry Exactly-Once Closure](https://autoprize.org/challenges/z1-closure-full-raft-fence-closure-idemp) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
