# 600 · OEIS A333166 - Symmetric balanced sign matrices of order 22

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Counter](count.cpp) · [Cycle sums](classes.txt) · [Table](table.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

Count symmetric 22 × 22 matrices of signs with every row sum zero, up to simultaneous permutation of rows and columns. Diagonal positions are included.

    108494491698771750330064183946238365124

## Prior data

The table A333161 reaches row 20 and A333166 gives the central values through index 10. The equivalence relation here uses one common permutation. Independent point and block permutations define a different problem.

[Andrew Howroyd, A333166](https://oeis.org/A333166) · [Archived definition](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A333/A333166.seq) · [Full table, A333161](https://oeis.org/A333161) · [Earlier terms](previous.txt)

## Enumeration

Replace each positive entry by one and each negative entry by zero. The result is a symmetric binary matrix with row sums 11. Burnside’s lemma reduces the enumeration to 1,002 cycle types. An ordinary edge contributes to two degrees and a diagonal entry contributes to one.

## Exactness and verification

Run [bash verify.sh](verify.sh) with Python 3.10 or later and Elan, a C++17 compiler and GMP with its C++ interface. The environment variable `GMP_PREFIX` can specify the installation prefix. A second calculation follows the individual cell orbits and multiplies their factors for every cycle type through order four and every type with at most two cycles. All eleven earlier central values are reproduced.

The [Lean proof](Proof.lean) verifies the total permutation mass and the orbit count from the 22 grouped fixed-point sums. The article gives the combinatorial proof. The enumeration is checked by execution.
