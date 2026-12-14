# 142 · Mazowiecki–Puch–Smertnig, Conjecture 33 - A pumping criterion for polynomially ambiguous weighted automata

**Status: Proved**

Let a weighted automaton over a field $K$ recognize $f$. Suppose the characteristic roots of all sequences $f(uw^nv)$ belong to one finitely generated multiplicative semigroup in an algebraic closure. Suppose also that one positive power sends every element of this semigroup into $K$. Then an equivalent polynomially ambiguous weighted automaton exists over $K$.

The proof also gives the matrix form in Conjecture 34. It uses the known invertible case. A finite partition by the number of nonzero eigenvalues permits compression of singular products. Only a bounded number of strict index changes need separate choices in each triangular product.

- [Conjectures and source](problem.md)
- [Written proof and references](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks test the compression formulas on singular matrices. They do not certify the existence theorem or give an efficient construction.
