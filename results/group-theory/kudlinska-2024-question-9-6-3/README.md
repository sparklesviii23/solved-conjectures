# 257 · Kudlinska, Question 9.6.3 - Finite orbits of free kernels in free-by-cyclic groups

**Status: Proved**

For a fixed kernel rank, finiteness of the orbit set is equivalent to a uniform bound on first homology in finite covers. The proof also gives one free-by-cyclic group with infinitely many inequivalent epimorphisms and free kernels of rank three.

## Criterion

For each epimorphism, choose a free basis of its kernel $K$. Intersect the subgroups of $K$ of index at most $j$ to obtain $K_j$. Use the cycle metric from the covering graph in this basis. Conjugation by a lift of 1 induces a map on the first real homology of $K_j$.

Add the squares of the singular values of this map and divide by the index of $K_j$ in $K$. There are finitely many orbits exactly when one common bound works for every epimorphism and every $j$. Each epimorphism can use its own basis. The basis must stay fixed along the tower.

This criterion does not give a finite decision procedure from a presentation. Formula (2) in the proof computes the limiting value for one basis by a finite sum.

## Example

With $t_i=b^{-i}tb^i$, use the group

$$G=\langle t,b,c\mid [t,t_1]=1,\ c^{-1}tc=t^2t_4^{-1}\rangle.$$

The maps with values $1,k,0$ on $t,b,c$ give distinct orbits for all integers $k$. Their ordinary first-homology matrices agree in the displayed kernel bases. The argument uses centralizers to prove that no automorphism changes one of these maps to another.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Exact arithmetic checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3. The tests check the limiting formula on sample actions, changes of lift, and cyclic lengths. The printed decimal values are for specific bases. They do not minimize over bases.
