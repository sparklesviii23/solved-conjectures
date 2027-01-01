# 599 · OEIS A333159 - Self-dual Levi graphs with 22 vertices of each color

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Counter](count.cpp) · [Cycle sums](classes.txt) · [Table](table.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

Take simple bipartite incidence graphs with 22 points and 22 blocks, each of degree 11. Isomorphisms preserve the two colors. Count the classes admitting an automorphism that exchanges the colors.

    108480598785194695727206101993720820957

## Prior data

The self-dual incidence table A333159 ends at row 20. The central sequence A333165 reaches index 10. Only invariance of the equivalence class under transposition is required.

[Andrew Howroyd, A333159](https://oeis.org/A333159) · [Archived definition](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A333/A333159.seq) · [Central values, A333165](https://oeis.org/A333165) · [Earlier terms](previous.txt)

## Enumeration

Average the number of fixed binary incidence matrices under the action of transpose followed by a pair of permutations. A change of column coordinates reduces the two permutations to their product. The cycle factors then give a single sum over the 1,002 partitions of 22.

## Exactness and verification

Run [bash verify.sh](verify.sh) with Python 3.10 or later and Elan, a C++17 compiler and GMP with its C++ interface. The environment variable `GMP_PREFIX` can specify the installation prefix. A second calculation follows the individual cell orbits and multiplies their factors for every cycle type through order four and every type with at most two cycles. All eleven earlier central values are reproduced.

The [Lean proof](Proof.lean) verifies the total permutation mass and the orbit count from the 22 grouped fixed-point sums. The article gives the combinatorial proof. The enumeration is checked by execution.
