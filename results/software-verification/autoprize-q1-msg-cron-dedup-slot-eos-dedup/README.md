# Scheduled Job Idempotent Slot Lock: Exactly-Once Delivery Via Idempotent Dedup

**Proved for the AutoPrize model.** Starting with an unseen item and applied count n, the first delivery increments to n+1 and a second delivery leaves the count at n+1.

[Original specification](https://autoprize.org/challenges/q1-msg-cron-dedup-slot-eos-dedup) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=5043) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge very hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
