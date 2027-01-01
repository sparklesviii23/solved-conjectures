# 596 · OEIS A352175 - Cubic Feynman graphs with two external legs

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Counter](count.cpp) · [Cycle sums](classes.txt) · [Table](table.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The number of multigraphs on 42 unlabelled cubic vertices and two distinct labelled vertices of degree one is

    1979214790015767772029249

## Prior data

[De Mello Koch and Ramgoolam, Appendix D, D.8](https://arxiv.org/pdf/1110.4858#page=65) give the permutation formulation and earlier values.

A352175 supplies orders zero through 20. The external vertices are fixed separately. The related A361447 uses unordered external legs and requires connectivity.

[R. J. Mathar, A352175](https://oeis.org/A352175) · [Archived definition](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A352/A352175.seq) · [Unordered legs, A361447](https://oeis.org/A361447) · [Earlier terms](previous.txt)

## Enumeration

A permutation of the 42 internal vertices gives two additional fixed cycles for the external vertices. The internal degrees are three and the two external degrees are one. Multiplying the edge-orbit factors counts each fixed multigraph once. Burnside’s lemma then removes the internal labels.

The [independent pairing calculation](pairing.py) gives each internal vertex a set of slots. It counts perfect matchings of the slots and the fixed external ends modulo both vertex and slot permutations. It reproduces every value in the table.

## Exactness and verification

Run [bash verify.sh](verify.sh) with Python 3.10 or later and Elan, a C++17 compiler and GMP with its C++ interface. The environment variable `GMP_PREFIX` can specify the installation prefix. All 21 preceding terms agree. A second calculation multiplies factors for actual edge orbits through four internal vertices and for every permutation type with at most two internal cycles.

The [Lean proof](Proof.lean) verifies the permutation mass and the quotient by 42 factorial from the 42 grouped fixed-point sums. The article gives the combinatorial proof. The enumeration is checked by execution.
