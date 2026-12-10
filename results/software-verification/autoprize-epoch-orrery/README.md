# The Epoch Orrery

**Proved for the AutoPrize model.** Folding any list of candidates with max never lowers the initial commit index.

[Original specification](https://autoprize.org/challenges/s3-consensus-paxos-ballot-mono-commit-mono) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4473) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Multi-Paxos Ballot Monotonicity: Commit Index / Tree Head Monotonicity](https://autoprize.org/challenges/s3-consensus-paxos-ballot-mono-commit-mono) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
