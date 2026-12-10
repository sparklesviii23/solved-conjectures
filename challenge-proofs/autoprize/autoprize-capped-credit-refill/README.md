# Capped credit refill

**Proved for the AutoPrize model.** Refill never reduces credit below its initial value when that value is at most 4096, and never exceeds 4096.

[Original specification](https://autoprize.org/challenges/e2-lb-rl-rl-drr-deficit-bucket-refill-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3738) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

Both inputs to the minimum are at least the initial credit; one is 4096.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
