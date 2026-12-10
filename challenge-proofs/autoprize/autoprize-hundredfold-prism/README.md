# The Hundredfold Prism

**Proved for the AutoPrize model.** The two modeled canary traffic weights sum to 100 for any requested weight, even one above 100.

[Original specification](https://autoprize.org/challenges/o2-ha-fail-canary-weight-sum-canary-sum-100) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4475) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Blue/Green Canary Weight Conservation: Blue/Green Canary Traffic Weight Conservation](https://autoprize.org/challenges/o2-ha-fail-canary-weight-sum-canary-sum-100) (AutoPrize: hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
