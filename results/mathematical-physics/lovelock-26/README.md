# 597 · OEIS A006372 - Lovelock contraction graphs on 26 vertices

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Counter](count.cpp) · [Cycle sums](classes.txt) · [Table](table.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

The Lovelock contraction count uses directed multigraphs with two incoming and two outgoing arcs at each of 26 unlabelled vertices. A loop uses one incoming and one outgoing incidence. Disconnected graphs are included. The four conventions give the following counts.

| Loops | Parallel arcs | Classes |
|---|---|---:|
| No | No | 3472710027192976696870571 |
| Yes | No | 26748438594266800826870496 |
| No | Yes | 10035988692534434773940524 |
| Yes | Yes | 74275036194670052548343553 |

## Prior data

The Lovelock sequence A006372 and the loopless tables A219889 and A307180 reach 25 vertices. A005641 gives the binary case with loops through 18. The general coefficient formula for the unrestricted case is due to Vladeta Jovovic.

[C. C. Briggs, A006372](https://oeis.org/A006372) · [Archived definition](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A006/A006372.seq) · [Simple digraphs, A219889](https://oeis.org/A219889) · [Earlier terms](previous.txt)

## Enumeration

Use the directed-graph interpretation of [Mathar, p. 11](https://arxiv.org/pdf/1903.12477#page=11). Simultaneous permutations act on both indices of the adjacency matrix. Forbidding loops removes the diagonal orbit of each cycle. Forbidding parallel arcs replaces an arbitrary multiplicity on each orbit by a binary choice. The statement concerns the graph count in A006372.

## Exactness and verification

Run [bash verify.sh](verify.sh) with Python 3.10 or later and Elan, a C++17 compiler and GMP with its C++ interface. The environment variable `GMP_PREFIX` can specify the installation prefix. The four calculations reproduce 92 earlier values. A second calculation forms actual orbits of ordered pairs for small orders and every permutation with at most two cycles.

The [Lean proof](Proof.lean) verifies the total permutation mass and all four quotients from the grouped fixed-point sums. The article gives the combinatorial proof. The enumeration is checked by execution.
