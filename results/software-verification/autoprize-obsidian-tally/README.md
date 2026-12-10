# The Obsidian Tally

**Proved for the AutoPrize model.** After any finite list of Boolean requests, an initial lower bound of audits on mutations is preserved; in fact, both counters increase by precisely the number of true requests.

[Original challenge](https://autoprize.org/challenges/z1-closure-full-cache-lsm-closure-audit) (AutoPrize: very hard) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Replay

Run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original statement, checks its SHA-256, and compiles the solution. This is a proof of the standalone challenge model, not verification of deployed software. Developed with AI assistance.
