# 125 · De Lazzari–Motwani–Seynnaeve, Conjecture 3.8 - Dimension of the linear span of uniform matrix product states

**Status: Proved**

For two generic $2\times2$ matrices, the dimension of the space of length-$d$ word traces has the proposed formula for every $d\ge1$. The proof also gives the dimension in each weight.

An adjacent exchange in a word changes its trace by a multiple of the square of the commutator. Conversely, every multiple of the correct degree in the five scalar invariants occurs in the trace span. Counting monomials gives the result.

- [Conjecture and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Rank checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks use exact ranks modulo a prime on matrix evaluations and separate integer counts of the scalar monomials.
