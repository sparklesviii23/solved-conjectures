# 81 · A vector-valued Poincaré inequality on the symmetric group without a logarithmic loss

**Gordin (2025), Section 4.2.2.1 · Random transpositions and Rademacher type**

[Question](problem.md) · [Written proof](paper.pdf) · [Source file](paper.tex) · [Exact checks](verify.py)

For each Banach space of type $p$ with $1\le p\le2$, the coefficient in front of the sum of transposition differences, taken in the $p$-norm, can be $2\pi T_p(X)n^{-1/p}$. At $p=2$ this gives the requested dimension dependence with one power of the type constant.

The proof represents a uniform permutation by independent Fisher–Yates choices. Changing one choice costs at most two transpositions. Independent left and right translations distribute that cost uniformly.

Run **sh verify.sh** with Python 3 to check the shuffle and the two-step paths through order 6. The proof uses no computed values. External review is pending. No claim of priority is made.
