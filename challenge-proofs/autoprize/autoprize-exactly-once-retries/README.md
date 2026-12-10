# Exactly-once retries

**Proved for the AutoPrize model.** A positive number of calls from the initial not-done state increments the modeled write counter exactly once.

[Original specification](https://autoprize.org/challenges/z1-closure-full-msg-eos-closure-idemp) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3305) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

The first call sets the done flag and increments the counter. The done state is a fixed point for every subsequent call.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. This establishes only the theorem in that specification, not a property of a production implementation. The solution was developed with AI assistance and submitted as `sparklesviii23`.
