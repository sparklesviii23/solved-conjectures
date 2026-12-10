# Clock merge

**Proved for the AutoPrize model.** The physical component of the modeled receive timestamp is at least both inputs, and its logical component is strictly above both input counters.

[Original specification](https://autoprize.org/challenges/s3-consensus-crdt-gcounter-join-hlc-causal) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=3560) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

The physical component takes the maximum. The logical component takes the successor of the maximum. This is not a proof about a full clock or distributed protocol.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
