# Flow credit balance

**Proved for the AutoPrize model.** The sum of sent and remaining credit is conserved by a modeled send.

[Original specification](https://autoprize.org/challenges/e2-lb-rl-lb-hrw-rendezvous-credit-conserve) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3741) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

The same bounded amount is added to one field and subtracted from the other.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
