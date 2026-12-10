# The Residue Carousel

**Proved for the AutoPrize model.** For a positive number of consumers, the owner given by the partition number modulo that count is strictly below the count.

[Original specification](https://autoprize.org/challenges/q1-msg-kafka-cg-disjoint-cg-disjoint) · [Accepted proof](https://autoprize.org/api/impossible/proof?id=4498) · [Lean source](Solution.lean) · [Verification record](verification.txt)

## Argument

[Original challenge title: Consumer Group Partition Disjointness: Consumer Group Partition Ownership Disjointness](https://autoprize.org/challenges/q1-msg-kafka-cg-disjoint-cg-disjoint) (AutoPrize: very hard). This result concerns the standalone model, not verification of deployed software.

## Replay

From this directory, run `bash ../verify-autoprize.sh .` with Lean 4.36.0, Python 3, and curl. The script downloads the original AutoPrize specification and checks its SHA-256 before compiling. The solution was developed with AI assistance and submitted as `sparklesviii23`.
