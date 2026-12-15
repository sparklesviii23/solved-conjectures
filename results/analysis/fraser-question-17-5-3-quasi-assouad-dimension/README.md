# 277 · Jonathan M. Fraser, Question 17.5.3 - Quasi-Assouad dimension can exceed box dimension for self-similar sets

**Status: Disproved**

[Question](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Integer checks](verify.py)

Three contracting similarities in $\mathbb R^3$ give a counterexample. At ratio $1/25$, the upper box dimension is at most $\log 3/\log 25$. The quasi-Assouad dimension is at least $\log 2/\log 5$, which is strictly larger.

Two of the maps rotate about a common fixed point. The third map supplies a point away from the origin. A calculation modulo five distinguishes every word in the two rotations and gives a lower bound on the distance between its images. The same construction allows arbitrarily small upper box dimension.

Run **sh verify.sh** with Python 3 to check the matrix identities, the modular induction step, and all words through length 16. The proof covers all lengths. External review is pending.
