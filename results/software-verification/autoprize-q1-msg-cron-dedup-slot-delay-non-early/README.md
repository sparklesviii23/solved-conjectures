# Scheduled Job Idempotent Slot Lock: Delayed Job Non-Early Execution Gate

**Proved for the AutoPrize model.** The Boolean due predicate is false strictly before the due time.

[Original specification](https://autoprize.org/challenges/q1-msg-cron-dedup-slot-delay-non-early) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=6648) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
