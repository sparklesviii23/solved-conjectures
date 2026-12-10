# Durability acknowledgment gate

**Proved for the AutoPrize model.** If the modeled Boolean acknowledgment gate accepts, the log position is marked flushed and the acknowledgment count meets the supplied quorum threshold.

[Original specification](https://autoprize.org/challenges/z1-closure-full-msg-eos-closure-durability) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3644) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Unpack the Boolean decision. No crash behavior, filesystem or actual quorum is modeled.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
