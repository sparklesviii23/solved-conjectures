# Two certificates for unrestricted qutrit projective simulation

Every finite qutrit POVM is projectively simulable at visibility **0.6707351564**. This improves the supplied 0.67058554076 floor by 0.00014961564. The certificate combines the inherited fixed Gram simulator and its recovery score with rank-dependent binary/projective switch inequalities. It uses a different proof from the dual Gram-matrix files emitted by the v2 SDP.

## Ordered trace and Parseval constraints

Use the prior contact reduction and scale the smallest positive cost trace to one. A zero cost admits a constant-label passing strategy. The surviving contacts can be chosen to have at most nine labels. Pad with zero weights and copies of a smallest-trace cost and kernel ray. Order labels by decreasing trace, choose the highest as pivot h and place a smallest-trace label a last. Write p_j=c_j/3, t=(1-v)/3, R=1/t−2 and K=1−t. Under binary failure, 1≤s_j≤R. Define b_j=Tr(P_j A_a), x_j=Tr(P_h P_j) and g_j=t(R−s_j). Parseval gives

    Σ c_j b_j = 1,      z_j = c_j x_j,     Σ z_j = 1,     z_h = c_h,     0 ≤ z_j ≤ c_j.

The one-column switch proof in Compressed-dual.md gives b_j≤g_j and, for any q>0,

    b_j ≤ (1+q)[g_h − t(s_j−1)] + x_j[(1+1/q)g_h + (1+q)K(s_j−1)].

To see the second inequality, compress the failure of the (h,j,a) label assignment to the complement of the pivot. Evaluating on the projection of the j ray gives
||Q_h ψ_j||²_{A_a} ≤ x_j Tr(P_h A_j) + (1−x_j)[g_h−b_h−t(s_j−1)].
Apply the weighted square inequality to ψ_j=Q_h ψ_j+P_h ψ_j in the A_a seminorm, use Tr(P_h A_j)≤g_h+(1−2t)(s_j−1), and keep b_h≤g_h in the positive term. At j=a we know b_a=0 exactly.

Multiply the first bound by L_j≥0 and the second by e−L_j≥0. Here e>0 is the global multiplier. Use D_j and H_j in place of (1+q_j)(e−L_j) and (1+1/q_j)(e−L_j). The checker requires D_j,H_j≥e−L_j and (D_j−e+L_j)(H_j−e+L_j)≥(e−L_j)². A larger D_j need not be safe on a negative coefficient. For e−L_j>0 choose q_j=D_j/(e−L_j)−1, giving **exactly** the D_j coefficient. The H_j coefficient multiplies the nonnegative x_j g_h and can be increased. For e−L_j=0 and D_j>0 use the limiting inequality obtained by dividing the switch by 1+q and sending q to infinity. It states g_h−t(s_j−1)+K x_j(s_j−1)≥0, which legitimizes the extra D_j term. The pivot uses L_h=e and D_h=H_h=0.

At fixed c and geometry, the resulting score bound summed over j is affine in s. Its left hand side is e. The inherited Gram/recovery lower score is also affine in s,

    G = (w−v+3uv Σ p_j²) Σ p_j s_j + v Σ s_j (A p_j³+B p_j²).

The four rational constants are reconstructed by ranked_gain.py and matched to the archived verifier. If both strategies fail, G≤0 and the summed upper bound minus e is nonnegative. To contradict this it suffices to prove G exceeds that difference on each vertex of the ordered trace simplex. Its vertices have k initial traces R and the rest one, with 0≤k≤8 since the last trace is one. The geometry and weights are kept fixed during this interpolation.

For the final certificate retain the negative term from the compressed switch. Before discarding it, the actual bound is

    b_j ≤ (1+q)[g_h+(K x_j−t)(s_j−1)] + [(2+q+1/q)x_j−(1+q)] b_h.

Write b_h=θ g_h with θ∈[0,1], choosing θ=0 if g_h=0. Hold θ fixed during ordered trace interpolation. The bound is affine separately in θ and in s. At k>0 the high-pivot trace makes g_h=0, so there is only one test per k. At the all-low vertex k=0 check both θ=0 and θ=1. For θ=0 the pivot itself contributes zero, all overlap terms vanish, and each remaining non-minimum label has raw coefficient v(L_j+D_j). For θ=1 the pivot contributes e v c_h, the other raw coefficients are v L_j, and their overlap coefficients are v(D_j+H_j). Omit the minimum label throughout. When H_j is rounded upward its coefficient is nonnegative. For e−L_j=0 the same limiting argument applies to this retained form.

At a vertex the part of the bound involving overlaps has the form Σ z_j d_j. Reserve z_h=c_h exactly. With a chosen cap τ≥0, the remaining mass is bounded by

    Σ z_j d_j ≤ τ + c_h(d_h−τ) + Σ_(j ≠ h) c_j max(0,d_j−τ).

The raw coefficient d_j equals K(R−1)D_j on the k high labels for k>0 and zero on the rest. At k=0 use the two endpoint expressions above. At label a it is always zero. The non-overlap coefficients are −vD_j on high and vL_j on low labels for k>0, again zero at a. These are the one-sided inequalities independently checked for every stored slope. Using a different cap at each vertex is valid since only the original affine function is interpolated.

## Certified scalar minimization

For a given k let z be the total probability on the high group, and let p and r be the corresponding high and low group means. The interval is max(0,1−(9−k)/3)≤z≤min(1,k/3). Write s̄=1+(R−1)z. At a group mean m the cubic Taylor remainder is exactly (p_j+2m)(p_j−m)². Thus at fixed group sum the inherited cubic and quadratic scores pay at least

    v [s_group (B+2Am)+3u s̄] Σ_group (p_j−m)²

above the equalized score. For an affine cost with slopes ℓ_j on c_j, completing the square pays for all deviations from the group-mean slope at a loss bounded by 9 Σ(ℓ_j−mean ℓ)² divided by four times this quadratic coefficient. On each interval use its smallest possible group mean and trace average in the denominator. The equalized score less the affine cost is a cubic, so its four exact rational Bernstein controls bound it throughout the interval. All 65 leaves have positive net margin. Neither the convex optimization used to propose parameters nor its feasibility tolerance enters this proof.

Run the archive from an empty directory to check both the inherited simulator positivity proof and the new ordered certificate:

    python3 -IS "/absolute/path/to/verify_recovery_v2.pyz"

## An explicit three-label polynomial polar test

Let T=[ψ_i,ψ_j,ψ_k], G=T* T and L=T T*. Draw an unordered triple with probability c_i c_j c_k det G, or equivalently draw three labels independently from p and reweight the resulting ordered law by (9/2)det G. Choose the unitary polar on each nonsingular triple. With H=√G and X=adj H, its determinant-weighted cost at the first slot is exactly (X T* A_i T X)_11. On a singular triple T X=0. This is a cubic expression in lifted entries X and T* A_i T, with the polynomial identities H²=G and X=adj H. It eliminates an inverse singularity. In particular, a finite polynomial cannot globally majorize x^(−1/2) on (0,3].

A polynomial bound is also available without introducing X. Take p(λ)=2.595681−2.434773λ+0.756177λ², Y=p(L)T, and D=det G. The scalar polynomial is positive on the whole spectrum. In the common singular basis (1−f)²≤(1−f²)² for f=√λ p(λ)≥0. Consequently the squared norm of the error of the first column is at most pr=[(I−Gp(G)²)²]_11. The cost of the polar column is at most (51/50)pu+51s_i pr, where pu=Tr(A_i p(L)P_i p(L)). This inequality is valid for any contacting A_i≥0. The conditional selected label has probability proportional to c_i, so the total budget at mean s=1 is 1−v.

In fact pu is exactly cubic in elementary trace coordinates with at most three distinct labels. Put x=Tr(P_i P_j), y=Tr(P_i P_k), z=Tr(P_j P_k), r=Re Tr(P_i P_j P_k), J=Tr(A_i P_j), K'=Tr(A_i P_k), Z=Re Tr(P_j A_i P_k). With α=p₁+2p₂ and β=p₂, set

    e = Z − [J(1−y)+K'(1−x)+s_i(z−2r−1+x+y)]/2.
    pu = J(α²x+β²zy+2αβr) + K'(α²y+β²zx+2αβr)
         + 2(α²−β²z)e + 2[αβ(x+y)+2β²r]Z.

For the derivation write a=⟨j|i⟩, b=⟨k|i⟩, u=⟨j|k⟩ and κ=⟨j|A_i|k⟩. Modulo the kernel ray i the approximate column is (αa+βub)ψ_j+(αb+β conjugate(u)a)ψ_k. In the cross term Re[conjugate(a)bκ]=e. For the last cross monomial use conjugate(u)² conjugate(b)a=2r conjugate(u)−z conjugate(a)b. To evaluate e compress the j and k projectors to the two-dimensional complement of i. Their compressed traces are 1−x and 1−y, and the trace of their product is z−2r+xy. The two-dimensional identity 2 Re Tr(ABC)=Tr(A)Tr(BC)+Tr(B)Tr(AC)+Tr(C)Tr(AB)−Tr(A)Tr(B)Tr(C) then gives the displayed e.

For a low-degree majorant of pr divide 1−λp(λ)² by λ³−3λ²+9λ/4−3/8. The quotient has magnitude below 14 and the remainder below 1/100000 on [0,3], checked with rational coefficients. The actual characteristic polynomial substitutes 3−x−y−z for 9/4 and D for 3/8, with D=1−x−y−z+2r. Cayley–Hamilton and (a+b+c)²≤3(a²+b²+c²) give

    pr ≤ 3/10¹⁰ + 588 [9(x+y+z−3/4)²+(D−3/8)²].

Thus (51/50)pu + 51s_i [3/10¹⁰ + 588 {9(x+y+z−3/4)²+(D−3/8)²}] is a degree-three scalar polynomial in these coordinates **under the volume-weighted law**. Passing to the independent-label law adds the determinant factor. Counting scalar degree this way differs from counting the length of matrix words after expansion. The optional exact-polar-traces stage also eliminates the determinant-weighted approximate cost and residual by exact identities in the independent-label coordinates.

On the Hesse frame the unconditional K_i in the request is c_i times the conditional error operator. The conditional operator is scalar on the two-dimensional complement. Indeed diagonal multiplication of the zero coordinate by ω preserves the fiducial ray and permutes the frame; the qutrit Fourier unitary also preserves the fiducial and mixes the two distinct complement eigenspaces of the diagonal unitary. The covariant error commutes with both, forcing scalarity there. The independent Hesse triples have e₂(G)=9/4 and det G=3/8. The equal diagonals of I,G,G² imply equal diagonals of √G. With a=Tr √G the squared fidelity on each column is a²/9. The elementary symmetric identities give a³−6a−8√(3/8)=0. Therefore t=a²/6−1/2 is the unique root above 1/2 of 72t³−36t²−18t+1. The conditional leakage eigenvalue equals (1−t)/3. This proof is independent of the anisotropy of the contacting costs. The rational polynomial envelope gives the slightly larger scalar 72024302115636401330421837/1024000000000000000000000000, which is still strictly below 1/12. Both the exact selected polar and its polynomial bound exclude mixed Hesse at 0.75.
