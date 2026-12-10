# The Labyrinth Budget

**Proved for the AutoPrize model.** An arbitrary stream of proposed traversal costs respects the budget.

[Original specification](https://autoprize.org/challenges/d1-codec-cbor-indef-close-cost-budget) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4031) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

An arbitrary stream of proposed traversal costs respects the budget. Accepted costs add to the state; rejected costs leave it unchanged.

[Original challenge title: CBOR Indefinite-Length Break Match: Query / Traversal Cost Budget Cap](https://autoprize.org/challenges/d1-codec-cbor-indef-close-cost-budget) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
