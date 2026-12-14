# 136 · Asensio–García-Marco–Knauer, Question 1.6 - Graph retracts of zero-divisor graphs of finite nonassociative rings

**Status: Proved**

Every finite simple graph without isolated vertices is a retract of the zero-divisor graph of a finite commutative ring with identity. The multiplication need not be associative.

A random symmetric bilinear map prescribes the required zeros on a coordinate subspace. Outside that subspace, a path count excludes cycles and multiple attachments in the projective graph. A second construction adds an identity. Each new component maps to an edge.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks cover two small rings and the exponents in the counting bounds for selected dimensions. The proof gives existence for all graph orders.
