# 101 · Améndola et al., Problem 5.6 - Equivalence of simple graphical continuous Lyapunov models with cycles

**Status: Solved**

[Problem](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Exact examples](verify.py)

Two graphs give the same model precisely when they have the same skeleton and pass a finite polynomial test. The test uses only the labeled graphs. It works for directed cycles and every fixed positive diagonal noise matrix.

For $n$ vertices, let $N=n(n+1)/2$. The recurrence checks homogeneous terms through degree $N(N-1)+1$. A nonzero coefficient certifies different models. An alternative randomized test has polynomial bit complexity and one-sided error. The paper does not give a deterministic polynomial-time bound.

Run **sh verify.sh** with Python 3 to check examples with exact rational arithmetic. The comparisons in the script use specified substitutions. The proof explains how to check the full polynomial identities. External review is pending.
