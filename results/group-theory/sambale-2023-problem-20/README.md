# 143 · Sambale, Problem 20 - Failure of the Gaschütz complement property for SmallGroup(144,187)

**Status: Disproved**

Let $N=(\mathbb F_3^2\rtimes Q_8)\times C_2$ with the natural quaternion action. There are finite groups $N\trianglelefteq G$ and $N\le H\le G$ such that $[G:H]=5$ and $N$ has a complement in $H$ but none in $G$.

A projection to one of five quaternion coordinates gives the local complement. A rotation in the full group forces the images of all five coordinates to agree and commute. The lifts of two commuting quotient elements then fail to commute.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks use matrices over the field of three elements, the five coordinate maps and the possible commuting generator images. The proof excludes every global section.
