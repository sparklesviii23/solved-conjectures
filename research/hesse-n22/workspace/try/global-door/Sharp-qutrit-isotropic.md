# The sharp qutrit theorem for equal-trace isotropic contact costs

For any finite qutrit Parseval frame Σ_i c_i P_i=I of rank-one complex projectors, there are three labels and an orthonormal basis such that

    Σ_r tr(P_(i_r) U_r) ≥ L = 1+2t₃,        t₃=(1+4cos(π/9))/6.

Here U_r is the projector on column r. This is exactly the sought visibility t₃ for costs A_i=(I−P_i)/2, up to a common positive scaling. The exact Hesse example attains equality. On a linearly independent support the only equality configuration is Hesse up to unitary and relabeling. The c_i can be unequal, the rays need not be covariant, and the basis is optimized after selecting its three labels. The theorem concerns this full witness class. Proving projective simulability for a general POVM still requires anisotropic and unequal-trace costs.

## Choosing the triple

Reduce the tight weights to a vertex on the given rays, retaining at most nine positive labels. A winning strategy on the retained rays is available on the original list. Draw three independent labels with probabilities c_i/3. Write x,y,z for the three squared pair overlaps and b=tr(P_iP_jP_k). For their ordinary (unit-column) Gram G put

    D=det G=1−x−y−z+2 Re b,        e=e₂(G)=3−x−y−z.

Let m=E[x²], δ=m−1/6. Define T=E[P⊗P] on the six-dimensional symmetric square, and K=E[|P)(P|] on the nine-dimensional Hilbert space of matrices with Hilbert–Schmidt inner product. Both are positive of trace one and purity m. In particular δ≥0. The identity direction is a K-eigenvector with eigenvalue 1/3, since E[P]=I/3. The two cubic traces are E[b²] (real after averaging) and E[xyz], respectively.

The exact moment contractions are

    E D = 2/9,
    E[D e] = 1/3 + m,
    E[D²] = 1/9 − m + 2 tr(T³) + 2 tr(K³).

For example E[D | i,j]=(1−x)/3 by projecting the third ray onto the perpendicular line. Expanding D² uses E[xy]=1/9, E[b]=1/9 and E[xb]=m/3 by independent sampling and tightness. Cauchy–Schwarz gives tr(T³)≥m²; on the complement of the identity direction it gives tr(K³)≥1/27+(3/2)(m−1/9)². Therefore

    E[D²] ≥ 1/12 + 5δ².

In particular some triple has determinant at least 3/8, sharp for Hesse. The overlap information below is what upgrades determinant selection to the sharp basis score.

By the scalar three-term square bound and the conditional mean determinant,

    E[D(e−9/4)²] ≤ 3 E[(1−x)(x−1/4)²] ≤ 3δ.

Indeed the diagonal pairs i=j contribute zero to the middle expression. Dropping 1−x off the diagonal gives E[(x−1/4)²]−(9/16)Σ_i(c_i/3)² ≤ δ, since the diagonal probability is at least 1/9. This is where reducing to nine labels before sampling matters.

## Passing the score test

Let S=√(3L) and C=(S²−3)²/4. The three singular values of the ray matrix give the identity

    (s²−3)²/4 = e + 2s√D,         s=tr√G.

For D>0, if s<S then 4S²D<(C−e)². In fact the left minus right of the singular-value identity, viewed as a function of s, is increasing above its physical root: its derivative is s(s²−3)−2√D>0 there by the positive singular values. The polar basis has overlap score at least s²/3 by Cauchy–Schwarz on the three diagonal entries of √G.

Hesse's algebraic constant has 4S²/12=(2/9)(C−9/4)² and 2(C−9/4)>6. Thus the above moments give

    E[D(4S²D−(C−e)²)] ≥ [2(C−9/4)−3]δ + 20S²δ² ≥ 0.

If every positive-determinant triple had s<S, the expectation would be strictly negative, since E D>0. This proves the theorem; if δ>0 some triple passes strictly.

## Equality

If even the best basis does no better, then δ=0. Hence T is the scalar 1/6 on the symmetric square. Equality of diagonal mass and the overlap-variance calculation force nine distinct equally weighted projectors with pair overlaps 1/4. One can also see this directly: the off-diagonal sum of (x−1/4)² is δ+1/16−(9/16)Σ(c_i/3)²≤0. For distinct labels e=9/4. The determinant of every triple is at most 3/8 under the assumed score ceiling by the singular-value identity. Since E[D²]≥(3/8)E[D], each positive determinant must be 3/8. Conditional averaging over the third label implies exactly six such third labels per pair, leaving precisely one dependent distinct third label.

Take one dependent triple. Its nonzero Gram eigenvalues are 3/2,3/2 by trace and purity. In its plane it is a qubit trine, representable by (1,ω^j,0)/√2. Each remaining ray has projection norm squared 1/2 in that plane and equal overlaps with the three trine vectors. Its first or second coordinate must therefore vanish. It has the form (1,0,z)/√2 or (0,1,z)/√2 with |z|=1. Tightness gives three of each type and the pair overlaps force the phases within each type to differ by cube roots of unity. A dependent triple through a pair from different coordinate planes must use the third plane as well. Its two-term determinant fixes the cyclic phase, leaving only the freedom of a diagonal unitary and cyclic permutations within the three trines. Equivalently choose phases so representatives from the three groups are proportional to (1,−1,0), (0,1,−1), (−1,0,1); the remaining representatives then follow by the cube-root shifts. This is the Hesse configuration. For a longer label list this argument classifies its reduced extremal supports.

## Quantitative extension toward general costs

The same proof gives overlap score at least L+δ/12. For score variable l between L and L+δ/12≤3, consider the last expectation with S²=3l and C=9(l−1)²/4. Its derivative is at least −36, since D≥0, e≥0, C≤9, C'≤9 and E D=2/9. The strict coefficient 2(C−9/4)−3>3 pays for the change δ/12. Thus the selected triple has tr√G≥√(3(L+δ/12)).

Suppose now 2A_i≤(1+η)s_i(I−P_i), with s_i=tr A_i>0 and largest-to-smallest trace ratio R. On the polar basis ∑|⟨u_i,ψ_i⟩|=tr√G. Weighted Cauchy–Schwarz and the scalar Kantorovich inequality ((Σs_i)(Σ1/s_i)/9≤K_R=(R+1)²/(4R)) give trace-weighted mean squared overlap at least (L+δ/12)/(3K_R). The resulting actual contact visibility is at least

    1 − (1+η) [3 − (L+δ/12)/K_R]/2.

This certifies the exact target whenever the displayed expression is at least t₃. It leaves both general trace ratios and general directions of cost on the complementary planes open. The moments and scalar constants are independently reproducible in verify_qutrit_moments.py.

For a longer equality list, pick the Hesse vertex found above. If another distinct ray R were present, write R=Σ a_i P_i on this Hermitian basis. Move along the Parseval segment giving R weight ε and each original line weight 1/3−ε a_i. Its far endpoint drops at least one original label. It is independent, since R has a nonzero coefficient at each dropped label. It would have to be another nine-ray SIC to attain equality. In that case eight original rays remain, and R overlaps each by 1/4. Tightness of the original SIC forces overlap one with the ninth line, a contradiction. Hence equality in the full finite list allows only duplicates of Hesse, with merged coefficients 1/3.

There is also a uniform, positive neighborhood of the equal-trace isotropic **cost class** that passes at t₃ over all qutrit frames. To prove existence, suppose otherwise, reduce each failing tuple to at most nine labels, and take a convergent subsequence with costs tending to the isotropic ones after common scaling. The limiting positive-weight support must attain equality by continuity, hence needs nine distinct Hesse lines. All available slots are occupied. The input frames therefore enter the previously certified nine-outcome Hesse POVM neighborhood, which passes for arbitrary costs. This contradiction is qualitative; the uniform cost radius is not quantified here. The proof for arbitrary isotropic traces on individual SICs and the details of the compactness argument are in [Rigidity.md](sic/Rigidity.md).
