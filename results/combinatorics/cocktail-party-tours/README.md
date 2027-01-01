# 603 · OEIS A297383 - Euler tours of the cocktail party graph on 14 vertices

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Counter](tours.cpp) · [Table](table.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The graph is the complete graph on 14 labelled vertices with one fixed perfect matching removed. An Euler tour uses each edge exactly once. Cyclic shifts and reversal are identified. The number of tours is

    33713775414669118108173802845884179808256000000000000000

## Prior data

The A297383 table reaches six pairs. Günter Rote’s A350028 counts both directions and reaches 13 vertices. For 14 vertices its value is twice the count below.

[Eric W. Weisstein, A297383](https://oeis.org/A297383) · [Archived definition](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A297/A297383.seq) · [Directed count, A350028](https://oeis.org/A350028) · [Earlier terms](previous.txt)

## Enumeration

The outdegree of each vertex must be six. For each orientation, a last-exit tree toward the starting vertex determines the last outgoing edges. The remaining choices are local orderings. A weighted Laplacian determinant sums these tree counts, and a seventh-root filter selects the balanced orientations. The sum over all roots preserves the symmetry of the missing pairs.

## Exactness and verification

Run [bash verify.sh](verify.sh) with Python 3.10 or later and Elan and a C++17 compiler. Two disjoint lists of four primes give the same integer. The verifier checks primality, orders of roots, orbit masses, the reconstruction bound and all five preceding values.

The [Lean proof](Proof.lean) verifies uniqueness of the bounded tree sum under each of two residue lists and the conversion to tours. The article gives the combinatorial proof. The enumeration is checked by execution.
