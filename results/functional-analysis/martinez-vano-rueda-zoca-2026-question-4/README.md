# 97 · Martínez Vañó–Rueda Zoca, Question 4 - Isometric ideals and the completed injective tensor product

[Question](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Exact checks](verify.py)

The answer is negative for real Banach spaces. A Hilbert hyperplane is an isometric ideal in a separable infinite-dimensional Hilbert space. After taking the completed injective tensor product with the space of convergent sequences, a four-dimensional subspace prevents the required isometry.

The proof uses continuous functions on a convergent sequence and its limit. At each isolated point, the isometry would have to produce a unit vector perpendicular to a prescribed basis vector. Continuity would force the limit to be both a unit vector and zero.

The question requires an exact isometry. The example does not address the weaker requirement of an approximate isometry.

Run **sh verify.sh** with Python 3 to check the rational peak functions on a finite sample. External review is pending.
