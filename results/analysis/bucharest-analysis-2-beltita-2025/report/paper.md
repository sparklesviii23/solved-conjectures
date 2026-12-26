# Homeomorphic nilpotent duals with non-Morita-equivalent group algebras

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/analysis/bucharest-analysis-2-beltita-2025/report) · Proposed proof

## Abstract

Two connected simply connected two-step nilpotent Lie groups of dimension ten have homeomorphic unitary duals and full group $C^*$-algebras that fail to be strongly Morita equivalent. The proposed examples have matching topological strata. Boundary maps for the extensions along the singular axes distinguish their stable operator algebras. The obstruction also rules out an isomorphism of the full group algebras.

## Introduction

### The problem

Two ten-dimensional nilpotent Lie groups have spaces of irreducible representations with the same topology. Their operator algebras still differ in how the pieces fit together at the characters. An invariant of this attachment distinguishes the algebras even up to strong Morita equivalence.

### Method

Homeomorphism of the duals identifies the topology of the strata. A stable equivalence of the algebras would also have to intertwine the boundary maps of their extensions. The signs along the different rays impose incompatible requirements.

## Answer and construction

[Beltiţă and Beltiţă, Problem 7.1, p. 26](https://arxiv.org/pdf/2508.08904) asks whether such a pair exists. The following proposed example answers both versions affirmatively. The two Lie groups are connected, simply connected, two-step nilpotent, and of dimension ten. Their unitary duals are homeomorphic, while their full group \(C^*\)-algebras are not strongly Morita equivalent and therefore cannot be \(*\)-isomorphic.

Write \(X=Y=\mathbb R^4,\ Z=\mathbb R^2\), with fixed ordered coordinates. Let \(J_d\) denote the \(d\)-by-\(d\) matrix with ones immediately above the diagonal and zeros elsewhere, including \(J_1=0\). For \(a+b=4\), \(a,b\ge1\), define
\[
 A_{a,b}(p,q)=(pI_a+qJ_a)\oplus(qI_b+pJ_b),
 \qquad
 \langle(p,q),B_{a,b}(x,y)\rangle=x^T A_{a,b}(p,q)y .
\]
This defines a bilinear map \(B_{a,b}:X\times Y\to Z\). Use the group law
\[
 (x,y,z)(x',y',z')=(x+x',\,y+y',\,z+z'+B_{a,b}(x,y')).
\]
It is the semidirect product with normal abelian subgroup \(Y\oplus Z\) and acting group \(X\). The commutator is given by the alternating part of the bilinear term, has range spanning \(Z\), and the center is exactly \(Z\) since \(A_{a,b}(1,1)\) is invertible. The underlying manifold is Euclidean. Take
\[
                         G_1=G_{2,2},\qquad G_2=G_{1,3}.
\]

## 1. The dual topology

Write \(V=X\oplus Y\). By the Kirillov homeomorphism for connected simply connected nilpotent Lie groups, also used in [§5 of the source](https://arxiv.org/pdf/2508.08904), the dual has the quotient topology on \(V^*\times Z^*\) by coadjoint orbits. Over \(\lambda=(p,q)\in Z^*\) these are translates in \(V^*\) by the annihilator of
\[
     R_\lambda=\ker A_{a,b}(\lambda)^T\oplus\ker A_{a,b}(\lambda).
\]
Indeed the coadjoint translations are the range of the alternating bracket form at \(\lambda\), since higher commutators vanish. The fiber is \(R_\lambda^*\). In its subspace topology this identification is a homeomorphism. The orbit quotient map is open, being the quotient by a group action, so its restriction to a saturated fiber is open onto that fiber.

For \(pq\ne0\) the radical vanishes. At the origin it is all of \(V\). On \(p=0,\ q\ne0\) the radical is spanned by the last \(X\)-coordinate and the first \(Y\)-coordinate of the first block. On \(q=0,\ p\ne0\) the same description uses the second block. These are disjoint coordinate two-planes in both examples. A fixed linear isomorphism of \(V\) matching the two pairs of planes, dualized in the appropriate direction, matches the orbit partitions over the identity of \(Z^*\). It therefore induces a homeomorphism of the two duals.

The central parameter space and its strata are intrinsic to this topology. Two points of the dual have no disjoint neighborhoods exactly when they lie over the same \(\lambda\). Different parameters are separated by the continuous central projection. For equal parameters take representatives in the vector space, lift the two neighborhoods, and perturb just \(\lambda\) to a common nearby point with \(pq\ne0\). The perturbed representatives lie in one orbit meeting both neighborhoods. The central projection is open by the quotient description, so the quotient by this inseparability relation is precisely the usual plane. The inseparability classes are singletons off the axes, copies of \(\mathbb R^2\) on their punctured union, and a single copy of \(\mathbb R^8\) at zero, topologically distinct by invariance of dimension. Consequently **every** homeomorphism of the duals induces a plane homeomorphism fixing zero and permuting the four open quadrants. It carries the character fiber at zero to the character fiber.

## 2. A boundary map on every regular ray

The argument keeps track of the signs in a family of subquotients. Use the same coordinates on \(X^*,Y^*\) in both groups. Fourier transformation in \(Y\oplus Z\) gives the full crossed product
\[
        C^*(G_{a,b})\simeq C_0(Y^*\times Z^*)\rtimes X
\]
with action on points by translation in \(\eta\in Y^*\) by \(A_{a,b}(\lambda)^T x\), up to a common reversal of \(x\) fixed by Fourier convention. Fix the plus convention. This follows by the universal property for covariant representations of the semidirect product. The \(Z^*\)-coordinate is fixed. The ideal and quotient for an open and its complementary closed subset of \(Z^*\) are obtained by restricting this crossed product, by exactness of the full crossed product. Indeed a representation killing the open invariant ideal factors through a covariant representation of the quotient. The corresponding subsets of the primitive spectrum are the inverse images under the central projection, by central characters. The groups are liminary by nilpotent representation theory, so the primitive spectra identify with the unitary duals.

Let \(\gamma:[0,\infty)\to Z^*\) be a proper embedding, \(\gamma(0)=0\), with \(\gamma(t)\) in a fixed open quadrant for \(t>0\). In particular \(\gamma\) could be a ray transformed by an arbitrary plane homeomorphism as above. Its image is closed. Restrict to that image and use \(t\) as coordinate. The resulting quotient has the extension
\[
 0\longrightarrow C_0((0,\infty),\mathcal K)
   \longrightarrow E_\gamma
   \longrightarrow C_0(Y^*\times X^*)\longrightarrow0,                 \tag{1}
\]
where
\[
 E_\gamma=C_0(Y^*\times[0,\infty))\rtimes X,\qquad
               x:\eta\longmapsto\eta+L(t)x,\quad
               L(t)=A_{a,b}(\gamma(t))^T .
\]
At zero the action is trivial, giving the displayed character quotient. At positive \(t\), the coordinate \(L(t)^{-1}\eta\) makes the action ordinary translation on \(\mathbb R^4\). It is a homeomorphism on the entire punctured product, regardless of its behavior at zero. The translation crossed product is \(\mathcal K=\mathcal K(L^2(\mathbb R^4))\), by the standard translation representation (equivalently Stone–von Neumann). On compactly supported kernels the identification is the integral-kernel change of variables from translation to the pair groupoid. Thus (1) is a globally trivial ideal on the open ray.

Identify \(K_0(C_0(Y^*\times X^*))=\mathbb Z\) by a fixed Bott generator and \(K_1(C_0((0,\infty),\mathcal K))=\mathbb Z\) by the positive winding in the indicated parameter \(t\). Let \(\partial_\gamma\) be the connecting homomorphism in these coordinates. It is an isomorphism. Indeed the [Connes–Thom theorem](https://www.sciencedirect.com/science/article/pii/0001870881900566) applies four times, since the four commuting translation flows are strongly continuous on \(C_0\) and each extends to the crossed product by the preceding ones. Both K-groups of the coefficient algebra \(C_0(Y^*\times[0,\infty))\) vanish by contraction to infinity in the second coordinate. Hence both K-groups of \(E_\gamma\) vanish. The six-term exact sequence gives the assertion.

## 3. Dependence on the sign of the determinant

There is one universal \(\varepsilon\in\{1,-1\}\) depending only on the chosen Bott and winding conventions such that
\[
              \partial_\gamma(1)
                  =\varepsilon\,\operatorname{sgn}\det L(1).         \tag{2}
\]
Here are details to rule out orientation choices that could depend on the ray.

First take \(L(t)=tL_0\) with \(L_0\) invertible. The fixed change of variables \(\eta\mapsto L_0^{-1}\eta\) identifies the extension with the reference one \(L(t)=tI\). It leaves \(X\) unchanged. On the quotient this transformation acts on the Bott generator by \(\operatorname{sgn}\det L_0\). Indeed any positive-determinant linear map is homotopic through invertibles to the identity and a negative one to a single reflection. A reflection negates a suspension generator, hence negates the exterior product defining the Bott generator. On the open ideal the trivializing coordinate becomes \(t^{-1}L_0^{-1}\eta\) in both descriptions, so the induced map has sign \(+1\). Naturality proves (2) with the reference extension's nonzero sign \(\varepsilon\).

For an arbitrary curve in a quadrant, put
\[
              \gamma_s(t)=(1-s)\gamma(t)+s\,t\gamma(1),
                                \qquad 0\le s\le1.
\]
For \(t>0\) this stays in that quadrant by convexity. A crossed product over \([0,1]\times[0,\infty)\) with translation matrices \(A_{a,b}(\gamma_s(t))^T\) defines an extension whose evaluations at the endpoints are (1) for the curve and the straight ray. There is no need for intermediate curves to be embeddings. On the quotient the extension has the extra compact \([0,1]\) factor with trivial action. On the open ideal the same joint invertible change of coordinates gives \(C([0,1])\otimes C_0((0,\infty),\mathcal K)\). The endpoint evaluations on both outside terms induce the same K-theory identifications by homotopy. Naturality of the boundary map proves (2) also for the original curve.

## 4. Why these signs obstruct Morita equivalence

Suppose the group algebras were strongly Morita equivalent. They are separable, so by the [Brown–Green–Rieffel stable isomorphism theorem](https://www.uni-math.gwdg.de/rameyer/website/Cstar-algebras/Hilbert_modules.pdf) there is a \(*\)-isomorphism after tensoring both with the compact operators. Stabilization preserves the primitive spectra and the K-theory exact sequences. Orient the induced homeomorphism from the first spectrum to the second, taking the inverse if necessary to match the algebra map, and denote its induced central homeomorphism by \(h\).

For each straight regular ray \(\gamma(t)=t\lambda\) of the first plane, the isomorphism passes to the two restricted stabilized extensions for \(\gamma\) and \(h\circ\gamma\). This follows because the ideals are specified by their open primitive subsets, and the closed ray subsets correspond. On the character quotient the induced \(K_0\)-map has a **single** sign \(\tau=\pm1\), independent of the ray. In each case it is the quotient of the same stabilized isomorphism by the ideal for the complement of the character fiber.

On the ideal of each paired ray the induced \(K_1\)-map has sign \(+1\). With the specified two parametrizations it covers the identity on \(t\in(0,\infty)\). To check the sign concretely, a generating unitary in the unitization is
\[
          1+\left(e^{2\pi i t/(1+t)}-1\right)P
\]
with \(P\) a fixed rank-one projection. A spectrum-preserving isomorphism of the trivial compact-operator fields takes this to the same loop with a norm-continuous rank-one projection \(P(t)\), since each fiber map preserves rank and local continuity follows using compactly supported scalar cutoffs. The projection can be replaced by \(P((1-s)t+s)\), \(0\le s\le1\), in the loop, giving a norm-continuous homotopy to a constant projection. Continuity at both ends is uniform because the scalar coefficient tends to zero there. This is the same generator. The argument includes the extra stabilization.

Naturality of (1) now forces the two sign functions to agree up to the single sign \(\tau\) after transporting quadrants by \(h\). But
\[
         \det A_{2,2}(p,q)=p^2q^2,\qquad
         \det A_{1,3}(p,q)=pq^3 .
\]
The first sign is positive in all four quadrants, while the second has two positive and two negative quadrants. No permutation and global sign reconcile them. This is the contradiction.

## Verification and scope of the argument

For direct replay take the four rays through \((1,1),(1,-1),(-1,1),(-1,-1)\). Formula (2), after removing the common \(\varepsilon\), gives respectively \((+,+,+,+)\) and \((+,-,-,+)\). At either punctured axis each singular block has rank one less than its size, even for the block of size one. This checks that the dual argument did not distinguish the groups by fiber dimensions. The obstruction uses the relative boundary maps of several quotients sharing the same character fiber. The K-groups of the two entire algebras alone agree, as in the previous analysis, and trivializing the punctured ideal alone would overlook the sign at its attachment. This proof does not classify the earlier nonsingular-pencil examples or require such a classification.

## References and supporting material

Ingrid Beltiţă, Daniel Beltiţă, *Strong C*-rigidity of the Heisenberg groups* (2025), [arXiv:2508.08904](https://arxiv.org/abs/2508.08904).

[Problem statement](../problem.md) · [Earlier material](../answer.md)
