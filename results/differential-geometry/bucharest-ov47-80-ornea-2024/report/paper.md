# Transverse curvature, the primary Hopf condition and the converse

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-ov47-80-ornea-2024/report) · Proposed counterexample

## Abstract

A finite free quotient of a scalar Hopf surface has positive horizontal curvature and fundamental group $\mathbb Z\oplus\mathbb Z/2$. This group excludes a presentation by a single contraction. The example disproves the proposed primary Hopf conclusion. The converse depends on whether the curvature tensor is evaluated on two complex lines or on a single line. Both conventions are treated explicitly.

## Introduction

### The problem

Positive curvature across the canonical foliation does not force a Hopf manifold to be primary. A finite quotient preserves the relevant curvature but changes the fundamental group. This paper distinguishes curvature measured on one complex line from curvature measured on a pair of lines.

### Method

Positive transverse curvature is preserved by a finite group of isometries acting freely. The fundamental group can nevertheless acquire torsion. This provides a direct test of the proposed conclusion about the deck group.

## Statement of the problem

[Ornea–Verbitsky, Question 47.80, pp. 692–693](https://arxiv.org/pdf/2208.07188v6) has two different conventions in play. The chapter explicitly chooses the Riemann tensor $R\in\mathrm{Sym}^2\Lambda^2$, yet its opening line calls the diagonal expression $R(X,JX,X,JX)$ bisectional. This paper gives both the ordinary two-line Riemannian bisectional answer and the diagonal one. Use signs in which a unit sphere has sectional curvature $+1$. The source defines a Hopf manifold by **one** contraction (Exercise 7.6, Remark 17.5), and distinguishes finite quotients in Question 47.81.

## First direction

**No** under either Riemannian transverse interpretation. In dimension two take the quotient of $\mathbb C^2\setminus0$ by $z\mapsto z/2$ and $z\mapsto-z$ together. They act freely as a group, properly and cocompactly. The metric $|z|^{-2}g_{\rm Euc}$ is $dt^2+g_{S^3}$ with $t=\log|z|$. Its Lee form $-2dt$ is parallel and the metric descends. The horizontal complex dimension is one. Every pair of nonzero horizontal complex directions defines the same real oriented plane, of sectional curvature 1. Thus the horizontal bisectional curvature is positive. All real sectional curvatures are nonnegative. But the fundamental group is $\mathbb Z\oplus\mathbb Z/2$ since the cover is simply connected. A quotient by a single contraction has group $\mathbb Z$. The example is also Chern bisectionally nonnegative and horizontally positive, by differentiating the scalar conformal factor, giving curvature $\partial\bar\partial\log |z|^2$ times the Hermitian metric.

If “transverse” means the transverse Kähler curvature itself, this example also has positive transverse bisectional curvature, with base $\mathbb P^1$. If a **global** nonnegativity hypothesis on two-line Riemannian bisectional curvature is additionally inserted into the first implication, that hypothesis is impossible as follows.

## Converse for genuine two-line Riemannian bisectional curvature

**No**, already on any primary scalar Hopf manifold of complex dimension at least two. In fact no strict Vaisman metric in these dimensions has globally nonnegative two-line Riemannian bisectional curvature. Normalize its local product $\mathbb R\times S$ with $S$ Sasakian, let $T$ be the parallel unit vector, $\xi=JT$ the unit Reeb field, and $U$ a horizontal unit vector. Use the curvature bilinear form $\mathcal R$ on real bivectors, $\mathcal R(U\wedge\xi,U\wedge\xi)=1$ by the Sasaki identity. For $X=T+tU$, $Y=T-tU$ discard all terms containing $T$ in the curvature. Symmetry gives exactly
\[
 \mathcal R(X\wedge JX,Y\wedge JY)
 =-t^2+t^4\mathcal R(U\wedge JU,U\wedge JU).
\]
This is negative for small nonzero $t$. If global bisectional nonnegativity is intended only on orthogonal **complex lines**, the displayed mixed pair is outside that weakened requirement. The stated nonnegativity on all pairs includes it. A primary Hopf manifold has odd $b_1$, so it has no globally conformally Kähler alternative.

## Converse for the printed diagonal expression, and the Chern interpretation

Both of these have answer **yes**. A Vaisman primary Hopf manifold is diagonal by [the book, Theorem 16.3 and Corollary 17.12](https://arxiv.org/pdf/2208.07188v6). Write the multipliers as $\exp(-a_j+i b_j)$, $a_j>0$. Use the weighted Sasaki sphere on the usual complex cone $\mathbb C^n\setminus0$ with Reeb weights proportional to $a_j$. [He–Sun, Theorem 1.2 and its proof, pp. 3, 23](https://arxiv.org/pdf/1202.2589) give a toric transverse Kähler deformation with positive transverse bisectional curvature in this Reeb ray. The construction preserves the complex cone and coordinate rotations. A transverse potential changes the level hypersurface by a radial graph. Thus the prescribed diagonal deck element remains the product of a radial homothety and an isometry. A further Sasaki $D$-homothety of factor $c>0$ preserves this property, changing the parametrization of the radial flow and multiplying normalized transverse curvature by $1/c$.

For a real unit horizontal $U$, O'Neill's formula gives $K_S(U,JU)=H^T(U)-3$ in unit Reeb normalization. Taking $c$ small makes this positive, uniformly by compactness. For any vector $X=aT+b\xi+U$ with $U$ horizontal, the product formula and the Sasaki identity $\mathcal R(\xi\wedge W,A\wedge B)=0$ for horizontal $W,A,B$ give
\[
 \mathcal R(X\wedge JX,X\wedge JX)
 =\mathcal R(U\wedge JU,U\wedge JU)+(a^2+b^2)|U|^2.
\]
Thus the printed diagonal expression is nonnegative globally and strictly positive transversally. The Chern version follows from [Li, Lemma 3.2 and Corollary 3.3](https://arxiv.org/abs/2609.25880), checked against the [archived text](https://arxiv.org/pdf/2609.25880). For horizontal complex vectors the Chern bisectional expression is the transverse one minus $2|\langle U,V\rangle|^2$ in his normalization. His mixed components give global nonnegativity exactly when this horizontal difference is nonnegative. Again take $c$ small.

**Checks and scope.** The finite quotient cannot be discarded in the first assertion. In the converse, a transverse rescaling cannot repair the negative $-t^2$ term. Replaying the bivector expansion distinguishes the two conventions without relying on polarization, which would require Kähler curvature symmetries. The natural further classification up to finite covers is a different question.

## References and supporting material

Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188).

[Problem statement](../problem.md) · [Earlier material](../README.md)
