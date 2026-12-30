# 269 · Meng, Conjecture 4 - Projective cube-free sets above the proposed density bound in cyclic groups

**Status: Disproved**

In the cyclic group of order 80, exclude all residues that reduce to 0, 4 or 12 modulo 16.
The remaining 65 elements contain no projective 5-cube.
The proposed upper bound is 64.

The proof shows that every list of five residues modulo 16 has a nonempty subsum in one of the three excluded classes.
Disjoint groups of indices extend the construction to every positive multiple of five and every dimension at least 65.
The same examples disprove Meng’s diagonal Conjecture 10.

- [Statements and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exhaustive check](verify.py) and [record](verification.txt)

Run `sh verify.sh` here.
The check covers all 15,504 five-entry multisets modulo 16 and all 80 choices for the diagonal test modulo 80.
The general argument uses partial sums and does not depend on the program.
