# 146 · Kirk-Karakaya, Chapter 6 - Spectral extrema of multiple quantum backflow operators

**Status: Proved**

For every finite list of at least two disjoint time intervals with strictly increasing endpoints, both ends of the spectrum are eigenvalues. The upper endpoint is positive. The lower endpoint is less than $-1$.

The proof bounds the essential spectrum by $[-1,0]$. A density argument gives negative directions of arbitrary finite dimension for the flux on a bounded interval or a bounded gap. In particular there are infinitely many discrete eigenvalues on each outer side for multiple intervals.

- [Question, sign convention and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Rational trial-state bounds](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks concern one two-interval example and a rescaled state. The proof uses no numerical spectral approximation.
