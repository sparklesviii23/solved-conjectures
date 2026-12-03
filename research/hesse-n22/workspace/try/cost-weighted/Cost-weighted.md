# Cost-weighted pivots and the contact anisotropy bridge

| Valid for all finite-outcome POVMs | Dimension 3 | Dimension 4 |
|---|---:|---:|
| Best pivot with optimized completion, or binary fallback | .59374 | .49470 |
| Same options with weighted polar and the purity tests below | .59374 | .49470 |
| Specifically the exponent-one pivot average, or a binary fallback | .47638 | .41872 |

These are certified floors. None is claimed optimal. Dimension four uses only the new geometry-only .59374 theorem in dimension three. The qutrit pivot bound exceeds the earlier .582609. The ququart bound falls short of .504557, whose earlier recursion used a stronger qutrit input backed by polynomial recovery. The unrestricted targets .67058554076 and .56100228806 have not been surpassed by these mechanisms.

For qutrits with a second tight frame formed by the dominant cost directions there is a stronger bound, **.6348 with arbitrary cost traces**. The bound is **.63** if the second frame operator differs from the identity by at most .001 in operator norm. With equal traces and exact tightness the explicit guarantee is .6354238786…. Its crossover is a strict artifact of the scalar estimates. The last sections give the construction and the equality analysis.

## Setup and implementable choices

Write Q_i=I−P_i, A_i=s_i B_i, tr B_i=1, A_i P_i=0 and Σc_i P_i=I. Put x_ij=tr P_iP_j, a_ij=tr P_i A_j, S=Σc_i s_i and π_i=c_i/d. At visibility v a projective column assigned to j earns (1−v)s_j/d minus its cost on A_j. Existence of a nonnegative basis score for every contact tuple proves unrestricted inclusion. In fact, for any witness take an optimal Helstrom majorant Z of its depolarized labels and subtract those labels from Z to construct the positive costs. Complementarity gives a kernel POVM. The basis score is v times the original support surplus over tr Z. A zero cost permits a constant label. Refine positive effects spectrally and take an extreme solution of Σc_iP_i=I, retaining at most d² rays by linear dependence. Extend labels and coarse-grain afterward. No bound on the original number of outcomes or any phase is needed.

For a pivot plant ψ_i. On its complement run the (d−1)-dimensional simulator at w on a chosen POVM. For the projected input with weights c_j define

    A(i)=Σ c_j a_ij,   T(i)=Σ c_j s_j x_ij,   M(i)=Σ c_j x_ij a_ij,
    D_i=s_i+S−T(i),   C_i=K M(i)+ell[S−T(i)−A(i)],
    ell=(1−w)/(d−1),  K=w+ell.

These are the assigned-trace sum and actual cost. They follow by expanding the depolarization of c_j Q_i P_j Q_i and using A_j ψ_j=0. For other nonnegative weights solving Σ α_ij Q_i P_j Q_i=Q_i, use the same conditional trace and cost definitions with the chosen effects. At fixed trial v maximize (1−v)D_i/d−C_i by a linear program in these weights. Zero projected rays can be deleted. Evaluating vertices suffices, also for the ratio. Choosing the best pivot dominates every pivot mixture because 1−dΣp_i C_i/Σp_i D_i is a D_i-weighted mean of its pivot visibilities. The universal checks use feasible compressed weights, so apply also to the optimized rule. In dimension two the universal coefficient √(2/3) follows by reducing to at most four contact Bloch vectors with zero weighted mean: a pair has dot product ≤−1/3, and its difference axis has projection at least √(2/3) on each intended signed vector.

The cost-biased distributions here are p_i=c_i s_i^γ/Σc_j s_j^γ. We test γ=1 separately. The best-pivot certificate uses the positive exponent 1/1024; its small size limits the loss of the pair estimate under large ratios. The physical best-pivot rule can simply compare its conditional scores. For the earlier rare label of weight e and trace one, with all other traces e², exponent one gives rare pivot probability 1/[1+(d−e)e]. On that branch the conditional cost is ≤(d−1)e². On every other branch the extra conditional mass assigned to the rare label is at most e, and all other cost is ≤(d−1)e². Thus dΣp_i C_i/Σp_i D_i ≤ d(2d−1)e²(1+de), tending to zero even with the original compressed inputs. This verifies the proposed repair on that example.

## A nonlinear bound under binary failure, proved in the biased measure

All statements about failure may be read with weak inequalities when testing a putative tie. Scale the least trace to one. The greatest-trace pivot with its complement assigned to a least-trace label passes if the trace ratio exceeds R=d/(1−v)−(d−1). Assume the ratio is at most R. Write m=Σc_i² s_i/S. Cauchy applied to Σ(c_i−m/2) gives 2d≤m[n+√(Σs_i Σ1/s_i)], since Σs_i(c_i−m/2)²=m²Σs_i/4. Summing s+R/s≤1+R and using AM–GM gives m≥m₀=4√R/[d(1+√R)²].

Put r_i=d p_i/c_i, L=R^γ, so 1/L≤r_i≤L. Let A,T,M,D denote the expectations of A(i),T(i),M(i),D_i under **these biased pivots**. Then A,T≥S/(dL) by Parseval. Also D≥S exactly: E_p s_i−T equals (1/2d)Σc_i c_j x_ij(r_i−r_j)(s_i−s_j)≥0. Write a=dA/S and m'=dM/S.

Under binary failure, testing one column against all others bounds the maximum and negative minimum eigenvalues of A_j−A_i by [1−(d−1)t]s_j−t s_i and its reverse, t=(1−v)/d. On the two-ray span the spread squared is [(1−x)(a_ij+a_ji)²+x(a_ij−a_ji)²]/(1−x)². Its sum bound is v(s_i+s_j), hence a_ij+a_ji≤v(s_i+s_j)√(1−x). Parallel contacts have both cross costs zero.

Make a probability law on directed pairs with mass p_i c_j a_ij/A. Under it z=E x=m'/a. For g(x)=x/√(1−x), symmetrization bounds A E g(x) by LvS(1−m)/d. This uses r_i a_ij+r_j a_ji≤L(a_ij+a_ji) and the off-diagonal Parseval sum. At any rational h in (0,1) the tangent to g gives

    m' ≤ U L v(1−m₀)+ V a,
    U=2(1−h)^(3/2)/(2−h),   V=h²/(2−h).

The verifier checks the cleared tangent remainder is a square times a positive factor. This step uses the normalization of the cost law as well as its first overlap moment. With K V<ell it follows that

    d E_p C_i /S ≤ K U L v(1−m₀) + ell(d−1/L) + (K V−ell)/L.

At h=.346/.32 the exact upper bound is strictly below 1−v in each dimension in the table. D≥S proves the claim. Only the positive-exponent pivot law is implemented or used in this moment calculation.

Before using n≤d², one has m₀=4d√R/[n(1+√R)²]. With this value the same cost-biased proof gives the following additional guarantees. These counts refer to positive **contact rays** after refinement. A measurement with n higher-rank outcomes need not have only n rays in its optimizing contact tuple.

| Dimension | Maximum number of contact rays and certified visibility |
|---|---|
| 3 | 4 → .6847; 5 → .6500; 6 → .6280; 7 → .6129; 8 → .6020 |
| 4 | 5 → .5899; 6 → .5640; 12 → .5072; 14 → .5000 |

### Exponent one and trace dispersion

There is a separate test retaining the actual size bias. Normalize E_π s=1, put H=Σc_i s_i P_i and let u=E_π(s−1)², z=tr(H−I)²/d. Then 0≤z≤u since u−z=(1/d)Σ_{i<j}c_i c_j x_ij(s_i−s_j)². For p_i=c_i s_i/d, T=1+z, D=d+u−z. The full two-ray spread ellipse above gives, by weighted Cauchy and √(1+y)≤1+y/2,

    A E g(x) ≤ v[1−m₂+(d+1)u/4+3z/4],
    m₂=Σc_i² s_i²/d ≥1/d.

Indeed the unordered-pair numerator after multiplication by g is bounded by v[x(s_i+s_j)²/2+(1−x)(s_i−s_j)²/4]. Sum with c_i c_j/d and remove the diagonal. The normalization Σc_i s_i=d proves the bound on m₂. This test is often strongest for small trace dispersion even when individual traces are outliers.

Use the same tangent with h chosen just below the root K h²/(2−h)=ell, so its coefficient of A in the cost bound is nonpositive. Binary failure implies u≤(R−1)²/(4R), by the scalar inequality (s−min s)(max s−s)≥0 and maximizing the relative variance over the mean. Substitute into K U v[1−1/d+(d+1)u/4+3z/4]+ell(d−1−z)−(1−v)[1+(u−z)/d]. The coefficient of z and the resulting coefficient of u after taking z=u are nonnegative at the two stated trials. The checker proves the resulting expression is negative. This is a lower certificate for the exponent-one average itself with binary fallback. The best-pivot bounds are stronger.

## Trace-weighted polar and variable-purity binary tests

Let Lbar=Σc_j s_j λ_max(B_j)/S. The inherited weighted-polar proof is labelwise: its expected leakage outside P_j is at most c_j(d−1)(1−u_iso)/d. Thus the visibility is at least 1−(d−1)(1−u_iso)Lbar, with u_iso=.757/.723. This weighted-mean lemma already appears in Dual-weighted-polar.md. The verifier reruns only its scalar weight certificate. For unrestricted n, the separation reduction suffices; when the original weights themselves matter, mix their extreme Parseval decompositions. In dimension three Lbar=(1+alpha_bar)/2 with alpha_bar weighted by c_j s_j. At alpha_j=0 only the coefficient is unique; any complementary eigenray gives the same cost.

For **any** probability vector η on the labels let B=Ση_j B_j, H=(Ση_j s_j)(Ση_j/s_j), p_s=Ση_j s_j tr(B_j²)/Ση_j s_j and b₂=Ση_j². A direct heterogeneous-trace binary bound is

    V_bin² ≥ [H(p_s−1/d)−||B−I/d||_F²] /
             [(1−1/d)H+1/d−b₂].

Use η with at least two positive entries. For its proof, center X_j=B_j−I/d. Every Ky Fan sum of the centered s_j X_j−s_i X_i is bounded by the optimal binary visibility times the corresponding sum of the centered vector (s_j,0,…,0,−s_i), from the exact score of assigning k columns to i. Majorization and squaring bound the squared norm by V_bin²[2s_i s_j+(1−1/d)(s_i−s_j)²]. Divide by 2s_i s_j, sum over i≠j with η_iη_j and expand. This retains the unequal-trace variance term, including its sign. At η=π one has b₂≤1/d, so the displayed quotient is nondecreasing in H. Setting H=1 in this lower bound is valid even when the actual traces differ.

In particular Σπ_j B_j≤(d−1)I/d and has unit trace. Its squared norm is ≤[(d−1)²+1]/d² by eigenvalue majorization, sharp for this barycenter (coordinate kernels, B₁=P₂ and all other B_j=P₁). Also p_s≥Lbar²+(1−Lbar)²/(d−2) by Cauchy on the other d−2 complementary eigenvalues and Jensen. Hence a bound depending on the **same** trace-weighted scalar as the polar test is

    V_bin ≥ sqrt( [Lbar²+(1−Lbar)²/(d−2)−((d−1)²+1)/d²]_+ / (1−1/d²) ).

This estimate covers varying anisotropies and arbitrary traces. Sharpness of this scalar binary function remains open. At fixed data the exact pair eigenvalues and the η-dependent inequality can be considerably stronger.

For example one may also take η attaining the minimum hull purity. To recall its bound, test the traceless normalized displacement from I/d to the nearest hull point. The largest compression eigenvalue for at least one contact is ≤the largest critical root of the characteristic polynomial of that displacement: the c-weighted sum of compression characteristic polynomials is its derivative, and interlacing fixes the sign above the second eigenvalue. The sum of squares of the d−1 critical roots is (d−2)/d for unit Frobenius displacement; their sum is zero. Consequently min tr(B²)≤1/d+(d−2)²/[d(d−1)]. At a pure pole p_s=1 for any traces. The stronger centered case uses d² labels; off center the exposed supporting hyperplane uses ≤d²−1. For general η where b₂>1/d, the fractional expression as H varies is bounded below by its endpoint minimum (H=1 and infinity). This recovers √(4/7) and 5/√56 for all-rank-one costs. For variable purities the p_s in this test must be computed with this same η. Substituting the polar-weighted purity is unjustified.

## A complementary measurement that avoids dominant cost directions

In a qutrit write B_j=λ_j R_j+(1−λ_j)J_j, with the weak and strong eigenrays J_j,R_j orthogonal to P_j. Fix pivot i and define on its plane

    Y_ij=adj(Q_i R_j Q_i)=(1−y_ij)Q_i−Q_i R_j Q_i,    y_ij=tr(P_i R_j).

This positive effect kills the compressed strong ray. Its trace is 1−y_ij. The weak ray pays exactly tr(J_j Y_ij)=x_ij, since the Gram determinant of the two projected rays equals |det(ψ_i,r_j,j_weak)|². Hence tr(A_j Y_ij)=s_j(1−λ_j)x_ij. This complementary input can be used when the simulator optimizes over arbitrary compressed POVMs. On its own it is a different feasible input from reweighting the original projected rays.

Put δ=||Σc_j R_j−I||_op. When δ=0, the effects c_jY_ij sum to Q_i by linearity of the two-dimensional adjugate. In general divide them by 1+δ and give the positive remainder to a least-trace label. Its trace is at most 4δ/(1+δ), by the eigenvalue bounds on the compression of Σc_j R_j. For a biased pivot law with L=R^γ, each of x_ij, y_ij and tr(P_i B_j) has expectation between 1/(3L) and L/3 for fixed j. Furthermore

    (1−y_ij)(1−tr P_i B_j) ≤ 1−tr P_i B_j−(1−λ_j)y_ij .

The assigned-trace sum before adding the remainder is at least S(4−L)/[3(1+δ)], since E_p s_i≥S/3. The remainder costs at most its trace times the minimum s_j, also after depolarization. With α=2Lbar−1 and L<4 this proves the achievable visibility

    1 − 3/(4−L) [ w L(1−α)/2 + (1−w)/2 (3−(3−α)/(2L)) + 4δ ].

Use the polar bound on the lower-α part and the displayed bound above its crossing. Binary failure limits R as before. The exact checks give .6348 at δ=0 and .63 for δ≤.001 with arbitrary traces. No restriction on n is needed for the anti-ray branch; the labelwise polar estimate can be averaged over extreme decompositions of the original frame weights. If a label is isotropic, one can choose its dominant ray to reduce δ.

More generally any auxiliary full POVM X_j gives a feasible compressed input [tr(Q_i X_j)Q_i−Q_i X_j Q_i]/(d−2), in dimensions d=3,4. Its raw cost times d−2 on label j expands to s_j tr X_j−tr(A_j X_j)−a_ij tr X_j−s_j tr(P_i X_j)+2 Re tr(P_i A_j X_j). In particular the raw cost depends on the pivot distribution only through its first matrix moment. This formula permits optimization with a single full-dimensional Helstrom problem for fixed pivot law and visibility, since the white term and assigned-trace term are linear in X as well. The proof above chooses an explicit feasible auxiliary measurement or repairs it on the complement; it gives no uniform small bound on δ for arbitrary cost tuples.

### Exact scalar crossovers and their limitations

For equal traces and δ=0 the biased prescription necessarily gives p_i=c_i/d, since all size biases coincide; no uniform-pivot assumption on unequal traces is made. The anti-ray lower bound simplifies to (1+w)/4+(3w−1)α/4. The decreasing polar guarantee u−(1−u)α crosses it at

    α*=[u−(1+w)/4]/[1−u+(3w−1)/4]=0.5003132566…,
    v*=u−(1−u)α*=0.6354238786…,   u=.757,   w=√(2/3).

No real tuple in this class has union visibility equal to that crossover. Equality of the white-cost estimate requires y_ij(λ_j−tr P_i B_j)=0 for every pair of positive weights. At the crossover some j has α_j>0, so R_j is its unique top eigenray. Every frame ray that overlaps R_j must then coincide with it. Completeness forces the contacts to split into that sharp direction (possibly duplicated) and a Parseval frame in the remaining plane. Plant the sharp direction at zero cost. On the plane the remaining normalized costs restrict to scalar multiples, at most one, of their qubit kernel complements. Extreme reduction and the qubit binary difference-axis argument give a pair with total cost ≤1−w. The full three-column visibility is thus at least w, strictly above the crossover. Otherwise the white-cost estimate is already strict. This argument also allows different α_j.

For **unrestricted** data the three scalar guarantees (the first table's pivot floor V, the mean polar bound and the displayed scalar binary function) have a *flat minimum*. The minimizers in Lbar form the exact interval

    [(1−V)/((d−1)(1−u_iso)),
     1/(d−1)+sqrt((d−2)/(d−1) [ ((d−1)²+1)/d² +(1−1/d²)V²−1/(d−1) ])].

It is [.8359259…,.9294840…] for qutrits, or α_bar in [.6718518…,.8589680…]; in dimension four it is [.6080626…,.9227394…]. Every value of Lbar in its admissible range can be realized by coordinate contacts with identical chosen complementary spectra, so this minimization over the scalar has no missing trace-feasibility condition. The example has a zero-cost coordinate basis. The inequalities for the biased pivot at the stated rational V also have strict slack even under weak binary failure, which excludes an actual union optimum equal to that rational floor. The exact minimum of the **actual** union over unrestricted data, and the best lower bound obtainable using all the frame-dependent tests simultaneously, have not been located.

## A middle band reaching the isotropic pole

Suppose all contact rays are real in one orthonormal coordinate system, up to their individual phases. Every selected weighted polar basis is then real up to column phases. Its cost sees only the real symmetric part of each A_j. Consequently the **same trace-weighted polar theorem** holds with λ_max(Re B_j) in place of λ_max(B_j). In particular if Re B_j=Q_j/(d−1) for each j, it reaches .757/.723 for arbitrary traces even in the presence of unequal, nonzero imaginary skew parts. This conclusion is exact for this class in the sense of a guaranteed score; the thresholds can be higher. It does not require a new per-label norm interpolation or a restriction on the number of real contact rays.

For an explicit qutrit comparison use real tetrahedral unit directions n_i with pair dot product −1/3 and costs B_i=(I−n_i n_iᵀ+iα[n_i]_×)/2, with [n]_× the real cross-product matrix. Any α in [0,1] gives the required eigenvalues. The dominant eigenrays form a second tight frame since Σn_i=0 and Σn_i n_iᵀ=4I/3. At equal unit traces the exact binary visibility is sqrt(2/9+2α²/3). Indeed in the orthogonal axes proportional to n_i+n_j, n_i−n_j and their cross product, the pair difference couples only the first axis to each of the other two. Its eigenvalues are zero and an opposite pair whose squared magnitude is (1−(n_i·n_j)²)/4+α²(1−n_i·n_j)/2. At the certified paired-frame crossing the exact binary score is below the scalar crossing value. A polar of any three of these rays gives visibility **8/9** on its intended labels at every α: the Gram is (4I−J)/3, its square-root diagonal is 5/(3√3), and the imaginary cost has zero expectation. This example pinpoints a second loss in the scalar bridge: the top cost eigenvalue can grow while the error of every real polar column is fixed.

## Exact planted-plus-binary benchmark in dimension four

On two orthogonal qubit tetrahedra (weights 1/2) put w=√(2/3), r=√(8/9) and h=4/3−w. The exact worst-case best-pivot visibility on this frame, allowing all projective completions and all binary bases, is

    a=1/[2(h+r−1/2)],  b=(1−a)/2,
    V=1−ah=0.730714834763… .

It is also the exact fixed-input threshold for this family of strategies. At a fixed trial score, twirl a putative separating contact tuple over the independent tetrahedral symmetries, relative phases and block exchange, permuting outcome labels with their rays. It suffices to test trace-one costs a(I_own−P_j)+b I_other, 0≤a≤1. Plant a contact, label its in-plane perpendicular with a different same-plane label (cost a/3), and discriminate two tetrahedral rays on the other plane (cost a(1−w)). Alternatively plant the same contact and give all three complementary columns to the opposite plane. Their compressions realize the trine POVM normal to the face of three tetrahedral Bloch points, by unitary completion. The remaining same-plane line costs b and the total opposite-plane cost is a(1−r). The latter is also a lower bound for any such triple, since for Bloch face center c the matrix a[(1−r)I−c·σ]/2 minorizes all three costs. The two strategy costs cross at the stated a, with opposite slopes.

At this a, a/3<b and b exceeds a(1−w+1/√3)/2. For two complementary columns labeled in the opposite plane, use its binary Helstrom minorant for the two costs. Its trace is a(1−w) and its top eigenvalue is a(1−w+1/√3)/2. It also minorizes the remaining column's bI on that plane. For repeated labels allow a second distinct label as a relaxation. The remaining same-plane line costs at least a/3, even for tilted columns. For at most one opposite label the opposite plane costs at least b, since the projected mass of that column is at most one. The all-opposite case was covered by the face minorant. Same-plane binary visibility is aw; opposite-plane binary visibility is b+|a−b|=a; both are smaller than V. The first column always has nonnegative cost even if reassigned. This exhausts the upper certificate.

For fixed-input attainment twirl the two attaining projective strategies. The coefficients of each effect on its own-plane perpendicular and opposite-plane identity are respectively (h/8,0) and ((1−r)/8,1/16), by summing errors and opposite-plane traces. Use planted-trine weight 2ah. Both resulting coefficients equal (1−V)/8; trace 1/2 fixes the signal coefficient. The exposing cost of the target at visibility v is 1−v, so any higher visibility is excluded. This resolves the prior pure numerical bracket [.730713,.730716]. The result concerns fully optimized complementary projective bases; the original prescribed depolarized compressed input need not generate each such basis.

A second comparison holds at a'=1/(3−4w+2r) and b'=(1−a')/2. With this spectrum the free polar-plus-planted-plus-binary union on the two tetrahedra has visibility 1−2a'(1−w)=.773401061073… . The block polar costs 2a'(1−w), tying the planted trine. Block-preserving and binary costs are at least this value. For a planted completion with two opposite labels the cost is at least 2b'+a'(1−w)−a'(1−w+1/√3)/2 by paying the binary minorant's excess on the single other column; with at most one opposite label it is at least 2b'. Both exceed the tied cost. These comparisons are replayed. The coordinate frame with the **same** trace and spectrum at each label (duplicate each coordinate to obtain eight labels of weight 1/2) admits cost zero. This isolates information about the frame which no mean-anisotropy statistic contains.

## Verification

Run `python3 -IS /absolute/path/to/verify_cost_weighted.pyz` in an empty directory. The archive contains the rational trial data, interval and rational checks, and only the prior labelwise polar module. The previous polynomial simulator and its coefficients are absent. The proofs use no numerical solver statuses.
