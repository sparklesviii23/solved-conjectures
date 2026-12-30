# 260 · Georgakopoulos, Problem 1.15 - A Cayley graph with no asymptotic spanning tree

**Status: Proved**

The answer is no. In the standard Cayley graph of $\mathbb Z^2 * \mathbb Z$, every connected subtree of finite covering radius contains all vertices. No such tree can satisfy the diameter condition even for $d=1$.

Two paths in the grid go around a large square on opposite sides. A bounded diameter for tree paths between neighbors would force one tree path to stay close to both detours. The projection to the grid rules this out.

The proof also gives a criterion for Cayley graphs with a finite vertex cut that leaves two infinite components. The one-ended case is separate.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3 to check the free product normal forms in a finite ball and the grid obstruction for $1\le D\le64$.
