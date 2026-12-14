# 147 · Galicza–Pete, Question 8.13(d) - Infinite expected coding volume for perfect matchings on the 3-regular tree

**Status: Proved**

Every automorphism-equivariant finitary factor of iid producing a perfect matching of the 3-regular tree has infinite expected coding volume. In fact, for some constant $c>0$ depending on the coding, the radius satisfies $\Pr(R\ge r)\ge c\,2^{-r}$ for all sufficiently large $r$.

A change to one iid label has positive probability of changing the matching. On a tree, the changed edges then include a path infinite in both directions. Each sufficiently distant sphere must contain a vertex whose coding ball reaches the resampled label.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks concern sphere sizes and alternating paths. The probability argument is in the written proof.
