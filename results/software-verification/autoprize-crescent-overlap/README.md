# The Crescent Overlap

**Proved for the AutoPrize model.** For quorum counts w and r at most n whose sum exceeds n, the overlap lower bound w+r−n is positive and cannot exceed either count.

[Original specification](https://autoprize.org/challenges/r3-e2e-comp-e2e-acme-ct-ocsp-e2e-quorum-durability) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4513) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: ACME -> CT Quorum -> OCSP Staple: End-to-End Write Quorum + Read Quorum Linearizability](https://autoprize.org/challenges/r3-e2e-comp-e2e-acme-ct-ocsp-e2e-quorum-durability) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
