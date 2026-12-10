# Upgrade gate bounds

**Proved for the AutoPrize model.** The modeled upgrade check can succeed only if generation does not decrease and the required minimum is met.

[Original specification](https://autoprize.org/challenges/z1-closure-full-msg-eos-closure-upgrade) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3742) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Unpack its Boolean decision into the pair of inequalities.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
