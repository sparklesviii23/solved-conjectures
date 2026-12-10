# The Echo That Never Wrote Twice

**Proved for the AutoPrize model.** From an unseen state the first delivery adds one, and a repeat does not add another. More generally, each post-delivery state is fixed by delivery.

[Original specification](https://autoprize.org/challenges/q1-msg-eos-idemp-dedup-eos-dedup) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4499) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: At-Least-Once + Dedup = Exactly-Once: Exactly-Once Delivery Via Idempotent Dedup](https://autoprize.org/challenges/q1-msg-eos-idemp-dedup-eos-dedup) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
