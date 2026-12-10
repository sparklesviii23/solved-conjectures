# Vesper at the Flushwater Gate

**Proved for the AutoPrize model.** In the stop model readiness becomes false, in-flight work becomes zero, and the flushed position is at least the committed position. Applying stop again changes no field.

[Original challenge](https://autoprize.org/challenges/z1-closure-full-ha-drain-closure-drain) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
