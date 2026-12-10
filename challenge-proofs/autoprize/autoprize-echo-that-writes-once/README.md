# The Echo That Writes Once

**Proved for the AutoPrize model.** Starting unfinished with w writes, any positive number of modelled retries leaves exactly w+1 writes.

[Original specification](https://autoprize.org/challenges/z1-closure-full-ha-drain-closure-idemp) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4461) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: PDB -> Readiness -> GOAWAY -> Fsync: End-to-End Multi-Retry Exactly-Once Closure](https://autoprize.org/challenges/z1-closure-full-ha-drain-closure-idemp) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
