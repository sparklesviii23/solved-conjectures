# 140 · Elliott–Evetts–Levine, Question 8.1 - Intermediate automorphic growth of the first Grigorchuk group

**Status: Proved**

In the first Grigorchuk group, the number of automorphism orbits meeting a word ball grows faster than every polynomial and slower than every exponential with base greater than one.

The upper bound follows from a weighted length estimate. For the lower bound, a support argument shows that abstract automorphisms preserve the rooted tree structure. Independent choices in the two subtrees then give a recurrence for distinct orbit representatives.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. It checks the group identities on finite levels, the weights and the first counts. The proof treats every automorphism of the infinite group.
