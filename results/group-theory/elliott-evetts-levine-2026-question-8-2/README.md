# 141 · Elliott–Evetts–Levine, Question 8.2 - Automorphic growth of the integral Heisenberg group times an infinite cyclic group

**Status: Proved**

For $G=H_3(\mathbb Z)\times\mathbb Z$, the number of automorphism orbits meeting a ball of radius $n$ has order $n^2\log n$. This function has a polynomial upper bound. It is not equivalent to a nonzero polynomial under growth comparison.

For a noncentral element, reduce its image modulo the center to a multiple $d$ of one basis vector. The extra cyclic coordinate gives a residue $s$ modulo $d$. The commutator coordinate then gives a residue modulo $\gcd(d,s)$. Summing these counts produces the logarithmic factor.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Integer checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. It checks the divisor sum and counts the residual sign orbits for selected radii.
