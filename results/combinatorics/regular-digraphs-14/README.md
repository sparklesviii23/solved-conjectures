# 598 · OEIS A350910 - Regular digraphs on fourteen vertices

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Counter](count.cpp) · [Cycle sums](classes.txt) · [Table](table.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

Count unlabelled loopless directed graphs with no repeated arcs. Opposite arcs may occur together. Each indegree and each outdegree is $k$. Complementation of off-diagonal entries gives $T(n,k)=T(n,n-1-k)$.

| Degree | Order 12 | Order 13 | Order 14 |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 1 |
| 1 | 21 | 24 | 34 |
| 2 | 5719769 | 71971687 | 977829889 |
| 3 | 720814138673 | 87579097910309 | 12341893648175607 |
| 4 | 1349509467853512 | 1289784706508375397 | 1528438574386082061979 |
| 5 | 53738305582215968 | 351310739178973600267 | 3012536530733378566197632 |
| 6 | — | 2223729110144143460665 | 125371223754145534012114692 |

## Prior data

A350910 gives complete rows through 10. The row sums in A350911 reach 11. Individual degree columns in A219889 to A219893 include some later cells. Those entries serve as controls. The dash denotes the reflected half of row 12.

[Andrew Howroyd, A350910](https://oeis.org/A350910) · [Archived definition](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A350/A350910.seq) · [Row sums, A350911](https://oeis.org/A350911) · [Earlier terms](previous.txt)

## Enumeration

Burnside’s lemma reduces the enumeration to cycle types of a single vertex permutation. The row transfer records the residual indegree in each column cycle and whether its paired row cycle has been processed. The paired rectangle has one fewer available orbit because loops are excluded.

## Exactness and verification

Run [bash verify.sh](verify.sh) with Python 3.10 or later and Elan, a C++17 compiler and GMP with its C++ interface. The environment variable `GMP_PREFIX` can specify the installation prefix. The checker verifies the first ten rows, earlier row sums and the published degree columns through the orders used. It also multiplies the actual cell-orbit factors for small orders and types with at most two cycles.

The [Lean proof](Proof.lean) verifies the permutation mass, the seven quotients at order 14 and the row total after complementation. The article gives the combinatorial proof. The enumeration is checked by execution.
