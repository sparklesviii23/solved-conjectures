# 208 · Duffus’s question, Farley Section 1 - A finite poset is determined by its endomorphism poset

**Status: Proved**

Let $P$ and $Q$ be finite nonempty partially ordered sets. If their order-preserving self-maps form isomorphic posets under pointwise comparison, then $P$ and $Q$ are isomorphic. The statement includes disconnected posets and isolated points.

The proof records each connected component as a product of its direct factors. The components of maximum height in the endomorphism poset give a polynomial with two factors. The height of the canonical exponent is strictly smaller than the height of the corresponding irreducible poset. This inequality permits recovery of both polynomial factors.

- [Question, definitions and sources](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Finite tests](verify.py) and [output](verification.txt)

Run `sh verify.sh` here. The tests check the component description on 50 small orders and the invariant on 35,959 multisets from a family of factors. The proof uses the structure results cited in Section 1.
