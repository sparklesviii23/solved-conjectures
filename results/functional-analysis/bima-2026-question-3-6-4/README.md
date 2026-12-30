# 157 · Bíma, Question 3.6.4 - Intersections of closed spans in Lipschitz free p-spaces

**Status: Proved**

In a complete pointed metric space, the intersection of the ambient closed spans of closed sets is the closed span of their intersection. The result holds for every $0<p<1$ and includes families that are not nested.

The proof approximates a vector by successive scalar cutoffs. The supports at each step have finite covers with radii tending to zero. Completeness gives a compact set of possible limits. A quotient estimate then removes the part outside the common closed set.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh** to check the scalar inequalities used for the quotient estimate on finite metrics. The argument for infinite intersections is in the proof.
