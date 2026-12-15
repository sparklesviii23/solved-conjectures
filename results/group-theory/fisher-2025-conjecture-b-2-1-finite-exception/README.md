# 258 · Fisher, Conjecture B.2.1 - Finite exception when the quotient must be infinite cyclic

**Status: Disproved**

This status applies only to the formulation that includes finite groups and requires a quotient onto $\mathbb Z$. The converse for infinite groups remains open in this note.

The group $\langle x\mid x^2\rangle$ has order two. Its trivial subgroup has finite index and is the fundamental group of a point. Every subgroup is finite, so no subgroup maps onto $\mathbb Z$.

In the direction from virtual specialness to a free kernel with infinite cyclic quotient, the finite cyclic groups are exactly the exceptions. The argument for infinite groups uses existing theorems.

- [Question and conventions](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3 to check the cyclic examples through order 64.
