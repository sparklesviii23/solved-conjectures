# The Threefold Hourglass

**Proved for the AutoPrize model.** Three consecutive natural-number deadline deductions cannot exceed the starting budget in what remains; their net effect is one deduction of the sum.

[Original specification](https://autoprize.org/challenges/r3-e2e-comp-e2e-audit-chain-end-e2e-deadline-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4511) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: AuthZ -> Handler -> Audit Chain: End-to-End Compositional Deadline Conservation](https://autoprize.org/challenges/r3-e2e-comp-e2e-audit-chain-end-e2e-deadline-mono) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
