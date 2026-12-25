# Filtrability of torsion-free sheaves

**Pomirleanu Vlad-Andrei**

Bucharest report 432 · 25 December 2026 · Proposed proof

**Abstract.** A torsion-free sheaf may fail to be a vector bundle along a singular set. Passing to its reflexive hull makes a filtration available. Intersecting each stage with the original sheaf brings the filtration back while preserving the required ranks.

## Question and argument

**Goal.** Both classes in [Question 47.116](https://arxiv.org/abs/2208.07188), non-diagonal Hopf manifolds and compact LCK manifolds with potential of complex dimension at least three. Definition 27.48 requires a finite coherent filtration with successive quotients of generic rank at most one.

**Proof using the cited preprint.** [Ornea–Verbitsky, Theorem 1.8 and Corollary 11.30](https://arxiv.org/abs/2606.06072) give such a filtration for reflexive sheaves on a cone quotient of dimension at least three. The dimension hypothesis permits the Hopf embedding theorem for LCK manifolds with potential (book Theorem 13.21, also discussed in §1.1 of the preprint). Smooth submanifolds are normal and are cone quotients as in the preprint's §5. A Hopf manifold is itself in this class. Pulling a reflexive sheaf to the open cone preserves reflexivity since the covering is locally biholomorphic, and equivariant filtrations descend.

Let $F$ now be an arbitrary torsion-free coherent sheaf. It injects into the reflexive hull $G=F^{**}$ on the smooth manifold. Given $0=G_0\subset\cdots\subset G_r=G$, put $F_i=\ker(F\to G/G_i)$. These are coherent, $F_0=0,F_r=F$, and $F_i/F_{i-1}\hookrightarrow G_i/G_{i-1}$, so have rank at most one. This closes the torsion-free gap in the previous record without any extension theorem for the original sheaf. One may saturate the filtration in $F$ and discard repetitions if torsion-free rank-one factors are desired.

**Dependency.** This is a deduction from the stated reflexive theorem of the June 2026 preprint, whose full proof is not independently checked here.

## Sources and evidence

[Original question](https://arxiv.org/abs/2208.07188) · [Problem statement](../problem.md) · [Earlier material](../README.md)
