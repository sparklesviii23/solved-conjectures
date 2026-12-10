# Vesper at the Flushwater Gate

**Proved for the AutoPrize model.** In the stop model readiness becomes false, in-flight work becomes zero, and the flushed position is at least the committed position. Applying stop again changes no field.

[Original specification](https://autoprize.org/challenges/z1-closure-full-ha-drain-closure-drain) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4460) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: PDB -> Readiness -> GOAWAY -> Fsync: Zero-Loss Graceful Shutdown Closure](https://autoprize.org/challenges/z1-closure-full-ha-drain-closure-drain) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
