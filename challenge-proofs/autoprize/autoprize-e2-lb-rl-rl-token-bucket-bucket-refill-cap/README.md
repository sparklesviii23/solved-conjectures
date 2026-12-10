# Token Bucket Burst & Refill Cap: Token Bucket Refill Burst Ceiling

**Proved for the AutoPrize model.** For a refill capped at 1000, starting with no more than 1000 tokens, the new token count lies between the old count and 1000.

[Original specification](https://autoprize.org/challenges/e2-lb-rl-rl-token-bucket-bucket-refill-cap) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4975) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
