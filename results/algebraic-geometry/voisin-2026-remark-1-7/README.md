# 253 · Voisin, Remark 1.7 - Vanishing powers of divisor classes on very general abelian varieties

**Status: Proved**

Let $A$ be a very general complex abelian variety of dimension $g\ge 2k$. If $c_1(L)^k$ vanishes in the rational Chow ring, the line bundle $L$ is torsion.

The proof follows Voisin’s method for squares. A lemma on quadratic maps gives a unique representative of the infinitesimal invariant with rank less than $k$. The full differential has the same rank. Monodromy in the symplectic frame bundle excludes a positive rank in this range of dimensions.

The statement concerns rational equivalence. Vanishing of the topological Chern class alone would allow every line bundle in the connected Picard variety.

- [Question and reference](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Linear algebra examples](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3. The examples test the quadratic map lemma over the field of three elements, including cases that fail its hypothesis. The geometric proof is separate. This written proof has not received independent review.
