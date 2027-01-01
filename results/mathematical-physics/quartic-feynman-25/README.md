# 595 · OEIS A352174 - Quartic Feynman graphs with two external legs

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Counter](count.cpp) · [Cycle sums](classes.txt) · [Table](table.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The number of connected graphs with 25 unlabelled vertices of degree four and two separately labelled vertices of degree one, allowing loops and parallel edges, is

    17691050893685216982327

## Prior data

[De Mello Koch and Ramgoolam, Appendix D, D.3 and D.4](https://arxiv.org/pdf/1110.4858#page=64) give the permutation formulation and earlier values.

The tables A352173 and A352174 both reach order 24. A129429 counts vacuum graphs without the two external legs. Its order-25 entry is used as a control.

[R. J. Mathar, A352174](https://oeis.org/A352174) · [Archived definition](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A352/A352174.seq) · [Total diagrams, A352173](https://oeis.org/A352173) · [Earlier terms](previous.txt)

## Enumeration

The all-diagram count is 19203828210828730796075. The two legs must lie in the same component by parity. Removing the components with neither leg gives the connected coefficient by ordinary power-series division. The vacuum terms are calculated afresh and agree with [A129429](https://oeis.org/A129429).

The [independent pairing calculation](pairing.py) gives each internal vertex a set of slots. It counts perfect matchings of the slots and the fixed external ends modulo both vertex and slot permutations. It reproduces every value in the table.

## Exactness and verification

Run [bash verify.sh](verify.sh) with Python 3.10 or later and Elan, a C++17 compiler and GMP with its C++ interface. The environment variable `GMP_PREFIX` can specify the installation prefix. The two-point totals and connected counts agree with the 25 earlier terms in each sequence. The vacuum counts agree through order 25. Direct edge-orbit multiplication checks the small cases and every type with at most two internal cycles.

The [Lean proof](Proof.lean) verifies the class mass and the total from grouped fixed counts, followed by subtraction of the 25 detached contributions. The article gives the combinatorial proof. The enumeration is checked by execution.
