# The Obsidian Tally

**Proved for the AutoPrize model.** After any finite list of Boolean requests, an initial lower bound of audits on mutations is preserved; in fact, both counters increase by precisely the number of true requests.

[Original specification](https://autoprize.org/challenges/z1-closure-full-cache-lsm-closure-audit) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4459) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Singleflight -> S3FIFO -> Bloom -> LSM: End-to-End Complete Auditability Over Request Streams](https://autoprize.org/challenges/z1-closure-full-cache-lsm-closure-audit) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
