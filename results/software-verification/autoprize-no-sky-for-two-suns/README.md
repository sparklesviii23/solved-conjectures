# No Sky for Two Suns

**Proved for the AutoPrize model.** Two disjoint counts totaling at most n cannot each be greater than half of n.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-split-brain-quor-split-brain-quor) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4471) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Multi-Region Quorum Split-Brain Guard: Multi-Region Strict-Majority Split-Brain Guard](https://autoprize.org/challenges/o2-ha-fail-split-brain-quor-split-brain-quor) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
