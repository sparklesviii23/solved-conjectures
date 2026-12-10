# LSM Highest-SeqNo Lookup Wins: LSM Highest-SeqNo Version Dominance

**Proved for the AutoPrize model.** Selecting the pair with the larger sequence number returns the maximum of the two input sequence numbers.

[Original specification](https://autoprize.org/challenges/s2-mvcc-lsm-lsm-seqno-newest-lsm-newest-wins) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4920) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

AutoPrize rates this challenge hard. The proof concerns the exact standalone Lean model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
