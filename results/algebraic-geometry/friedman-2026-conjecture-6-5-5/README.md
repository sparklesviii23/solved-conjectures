# 122 · Friedman, Conjecture 6.5.5 - Euclidean distance degree of Schubert varieties of lines

**Status: Proved**

Let $m=n-j+1$ and $k=j-i\ge 2$. For the projection-matrix model of the Schubert variety $S_{ij}$ in $\mathrm{Gr}(2,n)$, the Euclidean distance degree is

$$2m^2k-m(m+k-1).$$

This counts complex critical points for a generic symmetric matrix. The proof records a line in the intersection of each plane with a fixed subspace. This gives a smooth space on which the count reduces to Euler characteristics of families of quadrics. The calculation includes the singular fibers at the eigenvalues of the data matrix.

- [Conjecture and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Coefficient checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks evaluate the Chern class calculation with integer arithmetic. The geometric argument is in the paper.
