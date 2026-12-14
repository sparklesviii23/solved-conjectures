# 131 · Bamberg–Klawuhn, Section 6 - Nontrivial 3-designs of perfect matchings

**Status: Proved**

For every sufficiently large $n$, there is a nonempty proper subset of the perfect matchings of $K_{2n}$ that covers each triple of disjoint edges equally often. The same conclusion holds for any fixed number of prescribed disjoint edges.

The proof applies the existence theorem of Kuperberg, Lovett and Peled. Two integer polynomials in the sum of transpositions supply the divisibility and boundedness estimates. The resulting designs have polynomial size for each fixed strength.

This existence argument does not give the smallest possible $n$ or a list of the matchings.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite checks](verify.py) and [recorded output](verification.txt)

Run **sh verify.sh**. The checks cover the spectral separation and a small example of the integer averaging calculation.
