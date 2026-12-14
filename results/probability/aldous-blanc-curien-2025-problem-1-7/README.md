# 150 · Aldous–Blanc–Curien, Problem 1.7 - Distance distributions of two independent samples in a measured metric space

**Status: Proved**

Every probability density on the nonnegative real line with zero in its support is feasible. A single complete separable metric space with a fixed probability measure suffices. The construction also permits singular laws that give positive mass to every interval $(0,r)$ with $r>0$.

The proof reserves part of the law for distances within small spaces. Each space also carries a real function that changes by at most the distance between its arguments. The value of this function gives the distance to every earlier space. The mass calculation recovers the prescribed law exactly.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite example](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh** to check the triangle inequalities and the distance law in a finite example. The proof treats infinitely many scales.
