# 252 · Charpentier and Maronikolakis, Conjecture 4 - No common frequently universal Taylor series on a fixed annulus

**Status: Proved**

For every $1\le r<R<\infty$, the intersection of $FU(\mathbb D,K)$ over all compact sets in the annulus with connected complement is empty.

A countable family of test sets suffices. Each set contains the point $r$ and an arc on the circle of radius $R$. As the gap in the arc decreases, a partial sum close to zero on the set forces a longer fraction of the preceding sums to be small at $r$. The indices of visits near one at $r$ must then have lower density zero.

The proof also covers $r=1$. The argument uses no boundary values of the holomorphic function.

- [Question and reference](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Examples](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3. The script checks the numerical inequalities and index counts in twelve rational examples. The proof uses the Poisson kernel and Cauchy’s estimate.
