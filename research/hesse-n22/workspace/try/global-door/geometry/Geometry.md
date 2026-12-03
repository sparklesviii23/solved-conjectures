# Exact projective roof tests in dimensions three and four

## A scalar pencil for qutrits

Fix Hermitian witness scores W_i,W_j,W_k. The labels may coincide. Write A=W_i−W_k, B=W_j−W_k, and order the eigenvalues b₁≥b₂≥b₃ of B. The labeled projective support is exactly

    tr W_k + max_{b₂≤y≤b₁} [ y + inf_{µ≥0} λmax(A−µ adj(yI−B)) ].

To prove this, choose the first column x. The best second column in its orthogonal complement scores λmax(QBQ|_{x⊥}), with Q=I−xx*. That eigenvalue always lies in [b₂,b₁] by interlacing; the smaller eigenvalue of the compression is at most b₂. For b₂<y≤b₁, the upper eigenvalue is at least y iff the compressed determinant is nonpositive. In a basis with first column x, that determinant is the first cofactor of yI−B, hence equals x*adj(yI−B)x. At y=b₂ this quadratic form is always nonpositive and every x is admissible, including at repeated eigenvalues. Maximize x*Ax under this single quadratic inequality on the unit sphere. Relaxing xx* to a density matrix is exact. At an extreme feasible density of rank r≥2 the real supported Hermitian perturbations have dimension r²>2, so a nonzero perturbation preserves both trace and the inequality's value. Its two signs stay positive for small perturbations. The trace-one semidefinite dual is inf over µ≥0 of the displayed eigenvalue. Strong duality holds even when feasible x have no strict inequality, since the dual has a strictly feasible positive multiplier and a sufficiently large scalar upper bound. An infimum can then occur only in a multiplier limit.

For strict upper target c this is equivalent to the following condition:

    For every b₂≤y≤b₁ there exists µ≥0 such that
    (c−tr W_k−y)I−A+µ adj(yI−B) is positive definite.

The matrix is quadratic in y and linear in µ. Each y has a neighborhood on which the same rational multiplier succeeds by strict positivity. Compactness gives a finite cover. Rational interval subdivisions and the three leading principal minors then give finite certificates. For algebraic input and strict c one can isolate entries and endpoints to sufficient precision. For fixed rational µ the minors have degree at most six in y. Bernstein coefficients after sufficient subdivision become strictly positive when the minimum is positive. This proves completeness of the strict certificate format; it gives no favorable worst-case complexity bound. The reduction concerns a fixed witness. A proof that *all* contact tuples pass at the target would still have to control the outer contact variables.

### Replay on Hesse

Run `python3 -IS triple_pencil.py`. With W_i the nine unit Hesse projectors, all ordered projective strategies have score strictly below 517251365543/200000000000, or 2.586256827715. The bound differs from the known exact Hesse score by less than 5×10⁻¹³. It is a test of the reduction; the earlier sharp Hesse result remains stronger.

The checker uses scores doubled so their entries belong to the Eisenstein integers. Distinct rays have the same overlap magnitude. Their cyclic triple product, up to complex conjugation, determines their Gram matrix up to rephasing: gauge two overlaps positive and the third is determined by the product. Equal Gram matrices are related by an isometry of the spans. The checker counts the two triple classes. The 12 dependent triples and all repeated assignments have at most two-dimensional assigned span and therefore score at most two in the original convention. For the independent class b₂=0 and b₁=√3 in the doubled convention. The file hesse_triple.json covers the entire enlarged interval [0,7/4] in 39 cells, one constant rational multiplier per cell, and the checker verifies all Bernstein coefficients by Fraction arithmetic. The numerical proposal script is unnecessary for verification.

## A two-plane formulation for ququarts

For four fixed labels, pair the columns into ij and kl. Choose a rank-two orthogonal projector Q and set T₁=Q, T₂=I−Q, D₁=W_i−W_j, D₂=W_k−W_l. Write

    a_r = 2tr(T_r D_r T_r D_r) − tr(T_r D_r)² ,
    L = 2c − tr(Q(W_i+W_j)+(I−Q)(W_k+W_l)).

Each a_r is the squared eigenvalue spread of the corresponding two-dimensional compression. For fixed Q, maximizing over both orthogonal pairs yields the score c+(√a₁+√a₂−L)/2 by two independent Rayleigh maximizations. The global labeled roof is at most c iff every rank-two Q satisfies

    L ≥ 0,      L²−a₁−a₂ ≥ 0,      (L²−a₁−a₂)²−4a₁a₂ ≥ 0.

For a strict roof all three inequalities are strict and conversely. There are only six chart types: for any spanning four-by-two matrix choose a largest absolute two-row determinant. Make those two rows the identity by right multiplication. The four remaining complex entries of Z then have modulus at most one by the ratio-of-minors formula. For the resulting four-by-two matrix T, Q=T(T*T)⁻¹T* and the denominator det(T*T) is at least one. One may check the entire cube of real and imaginary parts [-1,1]⁸ in every chart; extra points still generate actual planes. Clearing denominators gives polynomial-only signs on compact cubes and thus finite Bernstein covers whenever the roof is strictly below c. The qutrit pencil has a smaller search dimension. A ququart fixed-witness certificate at the conjectured visibility has yet to be obtained by this method.

### A strict gap in the four-label rank relaxation

For qubit tetrahedral rays ψ_i take W_i=|ψ_i><ψ_i|⊗I₂ in dimension four. The rank-(1,1,1,1) relaxation achieves four with X_i=W_i/2, since their traces are one, they sum to I₄ and each is supported on its designated witness's top eigenspace. A labeled orthonormal basis, even allowing repeats, scores at most 3+2√2/3. Here is a proof valid for arbitrary phases. Set e_r=1−<u_r|W_{i_r}|u_r>. If some e_r=1 the claim follows. Otherwise normalize each projected column to v_r=ψ_{i_r}⊗ξ_r. Four unit rays ξ_r in dimension two have some squared overlap at least 1/3 because tr(Σ ξ_rξ_r*)²≥8. Each squared overlap of the ψ labels is at least 1/3, including repeats, so |<v_r,v_s>|≥1/3 for some pair. For those two unit vectors the largest squared-overlap sum for orthogonal columns is at most 1+sqrt(1−|<v_r,v_s>|²). Indeed, for fixed first column x the other score is ≤1−|<x,v_s>|², and the largest eigenvalue of v_r v_r*−v_s v_s* is sqrt(1−|<v_r,v_s>|²). The remaining columns score at most one each. This short estimate establishes a positive gap over the relaxation. The companion [spectral sparsification proof](../descent/Spectral-sparsification.md) determines the sharper exact roof 2+√3 for this example.

## Closing the exact equality by three scalar cells

The second executable, `python3 -IS sharp_pencil.py`, recovers the exact upper **and** lower Hesse projective support independently of the polar optimum. Let x denote the root between 5.172513655429 and 5.172513655430 of

    9x³−72x²+144x−64 = 0.

The polynomial is increasing on this isolating interval. Work with doubled scores. For the independent triple put M=(x−2−y)I−A+µ adj(yI−B) and p=det M. Its discriminant in µ for this algebraic x is exactly

    27 y² (y²−3)² (y−(x−2)/2)² q(y),

where q is the quartic in the verifier. All its Bernstein coefficients on [0,7/4] are strictly positive. The verifier proves the discriminant identity in the cubic number field by 19 exact evaluations of polynomials of degree at most 18. The leading coefficient of p in µ is y²(y²−3)² and p(y,0)=(x−2−y)((x−2−y)²−3). Thus over 0<y<√3 the only exceptional levels are x−2−√3 and y*=(x−2)/2. On each intervening open interval the ordered simple real roots of p vary continuously, with fixed count and no crossing of zero. Existence of a positive definite M for some nonnegative µ is constant there: each root-free µ band has fixed inertia by continuity, and open bands can be followed continuously between any two interior y values. The three rational samples (y,µ)=(1,0),(3/2,1/5),(17/10,9/10) all give positive definite matrices.

This controls the non-strict roof even on the isolated levels. If a feasible state had value strictly above x at some y>0, the same state would remain feasible at y' just below y by the interlacing formulation and its score would still be above x. At y=0 the unconstrained score is at most 2+√3<x. Consequently the full doubled roof is at most x.

At y* the verifier exhibits a repeated determinant root µ*=−9(x²−6x+4)/8. It is exactly double, and a nonzero 2×2 minor gives kernel dimension one. At this root the inertia of the two adjacent nonsingular matrices agrees: the eigenvalue through zero is isolated from the other two, and the determinant does not change sign. The only other real determinant root is simple. The leading matrix adj(y*I−B) has one positive and two negative eigenvalues. Thus for µ approaching minus infinity M has one negative eigenvalue, and towards plus infinity it has two. With only one possible inertia-changing simple root, M cannot be positive definite anywhere. By the strict dual equivalence the doubled support is at least x. Returning to the ordinary Hesse score gives x/2, and its contact visibility is (x−2)/4. The argument establishes the fixed Hesse witness roof. A universal assertion still requires the outer witness/contact quantifier.
