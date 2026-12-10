# The Twin Chronicle

**Proved for the AutoPrize model.** For every finite Boolean request stream, the two counters increase by the same number of true entries, preserving any initial audit lead.

[Original specification](https://autoprize.org/challenges/r3-e2e-comp-e2e-audit-chain-end-e2e-audit-completeness) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4507) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: AuthZ -> Handler -> Audit Chain: End-to-End Every Mutating Request Audited](https://autoprize.org/challenges/r3-e2e-comp-e2e-audit-chain-end-e2e-audit-completeness) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
