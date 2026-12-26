# Every regular holomorphic line foliation has a compact leaf

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-ov47-130-ornea-2024/report) · Proposed proof

## Abstract

The compact-leaf problem for nonsingular holomorphic line foliations is treated in the three geometric classes specified by Ornea and Verbitsky. In higher dimension the cone description gives an invariant tangency locus over a projective orbifold. A fixed point produces a compact leaf. The surface argument is separate. This reduction permits projective orbifold bases beyond weighted projective spaces.

## Introduction

### The problem

A holomorphic line foliation decomposes a manifold into complex curves. A tangency condition singles out an invariant set where a fixed-point argument can be applied. This produces a compact leaf for the regular foliations considered here.

### Method

A tangency condition singles out a locus preserved by the induced action. A fixed point on the base constrains the corresponding orbit on the cone. The quotient of that orbit is the candidate compact curve.

## Statement of the problem

 No examples in any of the three classes of [Question 47.130](https://arxiv.org/abs/2208.07188). Here smooth means nonsingular holomorphic, and compact leaves have complex dimension one. The earlier OV47-124 argument handles Hopf manifolds by a tangency calculation on a weighted projective space. The replacement below works on arbitrary projective orbifold bases.

## Dimension at least three

Use the embedding and cone theorems (book Theorem 13.21, [Ornea–Verbitsky, Sections 5–7, Theorem 10.34, Corollary 11.5](https://arxiv.org/abs/2606.06072)). A compact LCK manifold with potential has a presentation $M=X^\circ/\langle A\rangle$ by a punctured affine cone. One can choose a potential of rank one. Normalize the cone at its vertex $o$ if necessary, which leaves the smooth $X^\circ$ unchanged. The algebraic closure $G$ of the cyclic deck group contains a grading subgroup $P\simeq\mathbb C^*$ with positive weights. Indeed in a finite-dimensional contracting linear realization, the vector of minus log-moduli satisfies all integral character relations for the torus of the semisimple part. Approximate within this rational subspace by a positive rational vector and clear denominators. The quotient $Z=[X^\circ/P]$ is a compact smooth projective orbifold, of dimension $d=\dim M-1$. The associated line bundle $L$ (or its dual) is ample. Equivalently a suitable power descends to an ample bundle on the coarse Proj.

**Invariance.** Lift the line subbundle to $F\subset TX^\circ$. It is $A$-invariant. For $j:X^\circ\hookrightarrow X$, $j_*F\subset j_*TX^\circ$ are coherent by the cited extension theorem, using dimension at least three. The latter is the tangent sheaf of $X$ by normality, since derivations extend by Hartogs. Its finite jets at $o$ are algebraic $G$-modules: take the natural linearization of the algebraic tangent sheaf and analytify at the fixed point. Each image of $j_*F$ in these jets is $A$-invariant and thus $G$-invariant, since preserving a linear subspace is Zariski closed. By Krull intersection applied to the quotient of stalks, $G$ preserves the subsheaf at the vertex. For each fixed $g$ equality near the vertex propagates to all of $X^\circ$ by contraction and $gA=Ag$.

**Tangency.** Suppose $F$ is never vertical for $X^\circ\to Z$. Its projection descends to a holomorphic line subbundle $D\subset TZ$. The $P$-invariant lift of $D$ gives a holomorphic partial connection on $L$ along $D$ (locally this is horizontal lift in the punctured line bundle). Consequently the Atiyah class in $H^1(Z,\Omega^1_Z)$ maps to zero in $H^1(Z,D^*)$. Explicitly, in local frames the logarithmic derivatives of the transition functions restricted to $D$ are differences of the local connection forms. By the exact sequence of the annihilator $D^\perp\subset\Omega^1_Z$, $c_1(L)$ therefore lifts to $H^1(Z,D^\perp)$ up to a nonzero constant. Its $d$th cup-wedge power vanishes since $\bigwedge^d D^\perp=0$. This computation holds in orbifold charts equivariantly, or by the smooth orbifold Dolbeault resolution. It contradicts the nonzero top intersection of an ample line bundle on a compact projective orbifold. Thus the tangency set is nonempty.

**Compact leaf.** The tangency set descends to a closed analytic subset of the coarse projective base, hence is algebraic by Chow. It is $G$-stable since $G$ is commutative. The action downstairs is algebraic, induced from the graded coordinate ring. The connected solvable group $G^0$ fixes a point there by Borel's fixed point theorem. Some positive power $A^k$ belongs to $G^0$, hence preserves the corresponding vertical orbit $O\simeq\mathbb C^*/\mu_r$. This entire orbit is tangent to $F$ by $P$-invariance. On it $A^k$ acts by multiplication of modulus different from one by contraction. Thus $O/\langle A^k\rangle$ is elliptic and maps onto a compact leaf in $M$.

## Surfaces

There is no rational curve, since its parametrization would lift to a Kähler cover with strictly plurisubharmonic potential. The surface is minimal and non-Kähler. In class VII, write $N=TM/F$. The Bott partial connection on $N$ in the leaf direction is $s\mapsto [v,\tilde s]\bmod F$ for $v\in F$. The preceding cup-wedge argument gives $c_1(N)^2=0$. The negative definite real intersection form then gives $c_1(N)=0$ in real cohomology. Thus $c_2(M)=c_1(F)c_1(N)=0$ and $b_2=0$. By the classification this is Hopf or Inoue. Inoue is excluded by the potential hypothesis (book §39.2). The Hopf case follows from Mall as in the previous note, passing to a primary cover when needed.

The remaining minimal non-Kähler cases are elliptic, principal in orbifold charts with fibers homologous to zero over the reals (book Chapters 24–25, especially Theorem 25.27). On each smooth fiber in such a chart, $F$ has degree zero, also after the finite local covering, and its map to the pullback of the base tangent line is either identically zero or everywhere nonzero there. In the first case that fiber gives a compact leaf. Otherwise $F$ is everywhere horizontal. It is automatically invariant under the elliptic translations: on a product chart its graph is a holomorphic function with values in the one-dimensional vertical Lie algebra, constant on compact fibers. Thus it gives a holomorphic connection, flat since the base has dimension one. This is impossible: in flat local trivializations the translation-invariant area form of the elliptic fiber glues to a closed form integrating positively on the real-nullhomologous general fiber. This handles the surface case without assuming the global spherical shell conjecture.

Compact Vaisman manifolds are included among manifolds admitting LCK with potential. The argument does not concern higher-rank foliations.

## References and supporting material

Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188).

[Problem statement](../problem.md) · [Earlier material](../README.md)
