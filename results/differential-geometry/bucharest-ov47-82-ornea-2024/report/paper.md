# A quasi-regular Vaisman deformation with rationally connected base

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-ov47-82-ornea-2024/report) · Proposed proof

## Abstract

Let $M$ be a compact Vaisman manifold with nonzero Lee direction and nonnegative Riemannian holomorphic sectional curvature. A deformation to a quasi-regular structure gives an elliptic fibration over a projective orbifold. The proposed argument establishes rational connectedness of every resolution of the coarse base. It separates the assertion on the underlying projective variety from stronger conditions on the orbifold.

## Introduction

### The problem

Under the stated curvature condition, a compact Vaisman manifold can be deformed into a family of elliptic curves over a projective base. General points of the base can be joined by rational curves. The argument also covers smooth resolutions of the base and specifies how the orbifold structure enters.

### Method

The deformation supplies a projective coarse space on which rational curves can be studied. The proof must also account for the divisors where the orbifold multiplicity changes. Resolving the base separates these two issues.

## Statement of the problem

[Question 47.82, p. 693 and the preface on p. 671](https://arxiv.org/pdf/2208.07188v6) concerns a compact Vaisman manifold with nonnegative Riemannian holomorphic sectional curvature. The book assumes a nonzero Lee direction. Such a manifold is a deformation of an orbifold elliptic fibration whose projective coarse base is rationally connected. In fact **every resolution of that base is rationally connected**, and a smooth model with the divisorial orbifold multiplicities is slope-rationally connected in Campana's sense. The hypothesis on truly flat directions is unnecessary. The ordinary rational curves in the book's formulation are distinguished here from the stronger demand for connecting curves satisfying specified ramification inequalities.

## Deformation with curvature control

Normalize the universal cover as $\mathbb R\times S$, with unit parallel vector $T$, Sasaki link $S$ and Reeb vector $\xi=JT$. The link is complete. For unit horizontal $U$, O'Neill's sectional formula on a transverse chart gives
\[
 H^T(U)=K_S(U,JU)+3\ge 3 .
\]
Indeed the Reeb component of the bracket of horizontal lifts is of length 2. Thus $S$ is compact by [Li, Corollary A.4](https://arxiv.org/abs/2609.25880), see the [archived PDF](https://arxiv.org/pdf/2609.25880). Alternatively, rescale by a transverse $D$-homothety to $H^T\ge5$. Completeness is preserved by uniform equivalence. Along a unit geodesic $v$ the constant $a=\langle v,\xi\rangle$ has $b=\sqrt{1-a^2}$. For $b>0$, set $U=(v-a\xi)/b$ and $W=JU$ using the contact complex structure on the horizontal distribution. The Sasaki identities give $|\nabla_v W|=1$ and $K(v,W)=a^2+b^2 K(U,JU)\ge1+b^2$. The index form for $\sin(\pi t/L) W$ on a length-$L$ minimizing segment implies $L\le\pi/b$. For $b$ near zero all sectional curvatures of planes containing $v$ are uniformly $\ge1/2$ by $K(\xi,\cdot)=1$ and compactness of the original quotient, since the rescaled tensors are deck invariant. A parallel normal variation then gives $L\le \pi\sqrt2$. Together these give bounded diameter, hence compactness by Hopf–Rinow.

Deck maps preserve $T$ and are translations times Sasaki isometries. Compactness of $S$ and proper discontinuity give finitely many maps with translation in each bounded interval. Thus the translation subgroup is a nonzero lattice, and its finite kernel acts freely on $S$. Divide the link by this kernel and call the resulting compact link $S_0$. The manifold is a cyclic suspension of $S_0$ with one generator a real translation of length $a_0>0$ followed by a Sasaki automorphism $\phi$.

The closure of $\phi$ and the Reeb flow in the compact isometry group of $S_0$ is abelian and preserves the Sasaki tensors. Approximate $\phi$ by torsion elements in its component and $\xi$ by periodic Lie algebra elements $\xi'$ of the identity torus. For $\xi'$ close enough the new contact form $\eta'=\eta/\eta(\xi')$ is positive on $\xi'$ with the same CR distribution, and $i_{\xi'}d\eta'=0$ by invariance. The type-I Sasaki deformation gives smooth convergence of the tensors and hence preserves strict transverse holomorphic sectional positivity. Each approximating torsion element is still an automorphism. The new suspension has compact canonical leaves, since a power of its generator acts by pure translation and the Reeb orbits are closed.

These are complex deformations as in [the book, Theorem 11.17 and its proof](https://arxiv.org/pdf/2208.07188v6). More explicitly on the fixed complex cone over $S_0$ the commuting infinitesimal torus actions have complete holomorphic complexifications: their fields and $J$ multiples commute with the real translation, and are bounded in the product metric. The new radial field is $-J\xi'$ and is transverse to $S_0$, with real translation component $\eta(\xi')>0$. Flowing it identifies the cone with the product for the new Sasaki structure, since the CR structure on $S_0$ is unchanged. The new deck element is the time-$a_0$ map of this radial field times the chosen torsion element. Varying the deck element in a small complex neighborhood within the complexified torus coset gives a holomorphic quotient family. The translation displacement is bounded above and bounded away from zero uniformly there, by compactness of $S_0$ and commutation with translations. Hence the action is properly discontinuous with compact quotient over compact parameter sets. The nearby quasi-regular fibers have the desired orbifold elliptic fibration by Theorem 11.9, with compact projective Kähler orbifold base $B$.

## Rational connectedness, including the divisorial orbifold data

Here is a tensor argument that also applies to a singular coarse space $Y$ of a compact projective Kähler orbifold $B$ with positive holomorphic sectional curvature. Remove any ineffective stabilizer. Fix any orbifold line bundle $L$ with smooth metric. For $m$ sufficiently large,
\[
 H^0(B,(\Omega^1_B)^{\otimes m}\otimes L)=0.
\]
At a point choose a unit vector $u$ minimizing the holomorphic sectional curvature $H$. Kähler curvature polarization gives $R(u,\bar u,v,\bar v)\ge H(u)|v|^2/2$. For a unit $v\perp u$ expand $H((u+t e^{i\theta}v)/\sqrt{1+t^2})$ and average in $\theta$. The quadratic coefficient is $4R(u,\bar u,v,\bar v)-2H(u)\ge0$. The linear variation before averaging forces the mixed terms with $u$ to vanish, proving the general inequality. Thus curvature in direction $u$ on the displayed tensor bundle is bounded above by $C_L-m\min H/2$. At a positive maximum of a holomorphic section's squared norm, take a smooth uniformizing chart and this minimizing $u$. For large $m$ the Chern norm formula gives strictly positive complex Hessian along $u$, a contradiction.

Take a projective log resolution $\pi:X\to Y$ of the coarse base and its branch divisor, an isomorphism outside codimension at least two on $Y$. Put $\Delta=\sum(1-1/r_j)D_j$ on the strict transforms of the branch divisors with generic orders $r_j$. Any normal-crossing exceptional boundary with allowed orbifold coefficients can be added. For every ample line bundle $A$ on $X$ one has
\[
 H^0(X,[\otimes^m]\Omega^1(X,\Delta)\otimes A)=0
 \quad(m\gg_A 1),
\]
where the brackets denote integral orbifold tensors as in [Campana, §2.7](https://arxiv.org/pdf/1607.07829). Indeed fix an ample bundle $H_Y$ on $Y$. For some $k$ there is an injection $A\to\pi^*H_Y^k$ by global generation of the nonzero coherent sheaf $\pi_*A^{-1}\otimes H_Y^k$. Use it to change the twist. Away from a codimension-two set, the resulting tensor lifts holomorphically to the orbifold charts. At a generic branch divisor $x=z^r$ a component with $l$ factors $dx$ has pole order at most $\lfloor l(1-1/r)\rfloor$, cancelled by the $l$ Jacobian factors. The tensor extends across the remaining codimension-two sets on smooth charts by Hartogs and is invariant by uniqueness. It would contradict the preceding vanishing for the fixed pullback $L$ of $H_Y^k$ to $B$.

By [Campana, Theorem 1.1, condition 3 and Definition 1.2, pp. 3–4](https://arxiv.org/pdf/1607.07829) this proves slope-rational connectedness. The same vanishing holds for $\Delta=0$, since ordinary tensors have no poles. It follows that $X$ is rationally connected. Equivalently a positive-dimensional maximal rationally connected quotient would have non-uniruled smooth projective base by Graber–Harris–Starr, hence pseudoeffective canonical class by BDPP. Adding its effective orbifold boundary preserves pseudoeffectivity, contradicting condition 1 of the same theorem. This property is birationally invariant for smooth projective varieties. Rational curves through general pairs on $X$ descend to $Y$ and the usual compactification by stable rational curves gives connected rational chains for every pair.

**Scope of the conclusion.** Taking a nearby quasi-regular structure without controlling curvature would leave a gap. Strict transverse positivity supplies the needed openness. Ordinary rational connectedness here is on the coarse base and even on a resolution, as in the projective definition preceding the question. Slope-rational connectedness accounts for branch information but a general equivalence with connecting families of Campana curves is not used or claimed. Proving the latter under this curvature hypothesis is a separate test.

## References and supporting material

Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188).

[Problem statement](../problem.md) · [Earlier material](../README.md)
