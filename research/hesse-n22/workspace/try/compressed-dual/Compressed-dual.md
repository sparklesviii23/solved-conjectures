# Contact costs for recursive planting and one-column switches

| Dimension | Unrestricted projective visibility | Exact gain over the supplied baseline | Planted contact test with all binary projectors |
|---|---:|---:|---:|
| 3 | 0.67058554076 | 0.00008794076 | 0.582609 |
| 4 | 0.56100228806 | 0.00002864806 | 0.504557 |

The unrestricted column uses the earlier, fixed Gram simulator as a fallback. The third column uses a lower-dimensional simulator, planting and binary bases alone. A contact test may choose an optimizing frame for each separating witness. Proving simulation by bases planted on the rays of a **specified input** requires a different quantifier. The unrestricted thresholds of Hesse and flagged Hesse remain open.

## Contact formulation and compressed intercept

Write D_v(X)=vX+(1-v)tr(X)I/d. Given a separating witness W, take an optimal Hermitian Helstrom majorant Z for D_v(W), put A_j=Z-D_v(W_j), and refine an optimizing POVM into rays c_j P_j in the kernels of these costs. The score of any labeled basis is the sum of t s_j minus its costs on the assigned columns, where s_j=tr A_j and t=(1-v)/d. This score equals v times its W-score surplus above tr Z. A zero trace permits a constant-label strategy. With positive traces, a nonnegative score for every such contact implies unrestricted inclusion by separation. Extremizing the positive weights for a fixed set of kernel rays leaves at most d² positive weights by linear dependence, and c_j≤1. Unused labels can be discarded and refined labels can be merged. This reduction concerns existence of a passing strategy. Raw overlap averages on a supplied frame use its actual weights.

Set Q_i=I-P_i, x_ij=tr(P_i P_j), a_ij=tr(P_i A_j), S=Σc_j s_j. For B_j=Q_i A_j Q_i and any **Hermitian** common minorant Y on Q_i, Parseval and A_j ψ_j=0 give

    tr Y = Σ c_j ⟨Q_i ψ_j,Y Q_i ψ_j⟩ ≤ Σ c_j x_ij a_ij = M_i.

The optimum m(B)=max tr Y is bounded the same way. For compression use a nonnegative solution α_j to Σα_j Q_i P_j Q_i=Q_i, discarding zero projected rays. The original c is one solution. Plant i and feed this compressed POVM to a (d−1)-dimensional simulator at w. Put

    C_i = w Σα_j x_ij a_ij + (1-w)/(d-1) Σα_j(1-x_ij)(s_j-a_ij),
    D_i = s_i + Σα_j(1-x_ij)s_j.

Here C_i is the cost and D_i the sum of the assigned traces in expectation. For pivot probabilities p the dual visibility is 1−d Σp_i C_i / Σp_i D_i. The best choice is a single maximizing pivot. At a fixed pivot the maximum over α is also attained at a vertex, since D_i>0 and the ratio on a segment is a denominator-weighted average. One can instead optimize all compressed input POVMs: the score is t s_i−m(D_w(B_j−t s_j Q_i)), by SDP duality on the complement. The identity input provides a lower bound on this score. For p_i=c_i/d and α=c, the summed terms give exactly

    v_rule = K_d(1−ρ),    K_d=[1+(d−2)w]/(d−1),    ρ=Σ c_i c_j x_ij a_ij / S.

Indeed Σ_i c_i x_ij=1, Σ_i c_i a_ij=s_j, and Σ_i c_i(1−x_ij)(s_j−a_ij)=(d−2)s_j+Σ_i c_i x_ij a_ij. These equalities compare a **score** with zero. They do not assert equality of the simulated tuple with D_v of the contact POVM.

Reoptimization can help strictly. In a qutrit take pivot e₀ and the three other tetrahedral rays −e₀/3+(2√2/3)h_j, with weights 3/4 throughout. In its real orthogonal plane take trine directions at angles 0, 120, 240 degrees from e₁. Put b₁=b₃=e₁, b₂=(e₁+e₂)/√2, u_j=b_j+2√2⟨h_j,b_j⟩e₀, A_j=u_j u_j*, A₀=Q₀. Compression gives b_j b_j*. M₀=(7−√3)/6 whereas m(B)=1−1/√2 by binary discrimination. Moreover s₁=9 and s₃=3 although B₁=B₃. Feeding the third compressed effect to label 1 increases the score by 6t times its trace, at every trial v<1. The example establishes strict pointwise improvement. A larger worst-case gain from optimizing the compressed SDP has not been certified.

## Sharp unconditional overlap bound and failure inequalities

For a spectral unit vector e of A_j on ψ_j-perp put x=x_ij and y=|⟨e,ψ_i⟩|². Then x+y≤1. Excluding i=j gives Σc_i x=1−c_j, Σc_i y=1. The function xy/(x+y), set to zero at the origin, is concave and homogeneous. Its tangent inequality follows from (xY−yX)²≥0. Thus Σc_i xy≤Σc_i xy/(x+y)≤(1−c_j)/(2−c_j). Taking the spectral and trace-weighted averages gives ρ<1/2. The supremum equals **1/2** for every d≥2. Put mass e on the first coordinate ray, mass (2−e)/2 on each of the two unit rays √p e₁ ± √(1−p)e₂, p=(1−e)/(2−e), and unit mass on each remaining coordinate ray. Give the rare label cost P₂ (the coordinate projector) and every other label cost e² Q_j/(d−1). These are Parseval contacts. The rare cost's conditional moment is (1−e)/(2−e), and its fraction of S tends to one as e decreases to zero.

Consequently the exact infimum of the prescribed averaged score rule is K_d/2. With w₂=√(2/3) and the new certified w₃, this gives 0.4541241452… and 0.3901951802… respectively. The sharpness refers to this choice of w and this rule. The previous all-input pure constructions gave 0.47595917 and 0.43830692, while the finite pure minima were about 0.681186 and 0.730713. The rare-cost example admits an easy binary rescue. At a weighted 2-design Σ c_i x_ij P_i=(I+P_j)/(d+1), giving ρ=1/(d+1).

Suppose all planted all-j complements fail. Then a_ij < [1−(d−1)t]s_j−t s_i for distinct i,j. In particular max s/min s<R=1/t−(d−1). Multiplication by c_i c_j x_ij and symmetrization give ρ≤v(1−m₁), where m₁=Σs_j c_j²/S. If every binary eigenbasis fails as well, let a=a_ij,b=a_ji,x=x_ij,k=[1−(d−1)t]s_j−t s_i. Assigning one arbitrary column to i and the rest to j gives λ_max(A_j−A_i)<k. On the two-ray span the difference has trace (a−b)/(1−x) and determinant −ab/(1−x), by kernel contact. Thus (k+b)a≤k[(1−x)k+b]. Applying the opposite assignment bounds the spectral spread by v(s_i+s_j). Its squared numerator over (1−x)² is (1−x)(a+b)²+x(a−b)², so a+b≤v(s_i+s_j)√(1−x). Parallel rays have a=b=0.

Write f(c)=(1−c)√((d−1)/(d−c)). Cauchy with weights c_i x_ij off the diagonal gives Σc_i x_ij√(1−x_ij)≤f(c_j), since Σ_{i≠j} c_i x_ij²≥(1−c_j)²/(d−c_j). Symmetrizing gives ρ≤v f(m₁) by concavity. Both f and r(c)=(1−c)/(2−c) are decreasing and concave on [0,1]. For N≤d² labels, Cauchy gives 2d≤m₁[N+√(Σs_j Σ1/s_j)] by applying it to Σ(c_j−m₁/2); the squared weighted norm is m₁² Σs_j/4. The trace range gives (Σs)(Σ1/s)≤N²(R+1)²/(4R), by summing s+R/s≤1+R after rescaling, and AM–GM. Hence

    m₁≥m₀=4√R/[d(1+√R)²],
    ρ≤min(r(m₀),v f(m₀))  under binary failure.

For arbitrary n one can always use the actual m₁. In addition the dimension-3 and dimension-4 bound ρ≤1/2−1/(20R) under complement failure is independent of n. To see this, (x+y)/4−xy ≥ x(x−1/2)² by checking the endpoints 0 and 1−x in y. Average over costs, use s_j/S≥1/(dR), and define F_l=Σ c_i c_j x_ij^l /d. It suffices to lower-bound F₃−F₂+1/4. For M_l=Σc_i P_i^⊗l on Sym^l, let D_l=M_l−d I_sym/dim(Sym^l). Then F_l=d/dim(Sym^l)+||D_l||²/d. Partial trace T maps D₃ to D₂ and D₂ to zero since the frame is tight. The Hilbert–Schmidt adjoint J extends by I and projects to symmetric tensors. On degree two, 9TJ(X)=(d+4)X+Σ_i a_i†(Σ_j a_j X a_j†)a_i, from [a_j,a_i†]=δ_ij in the symmetric tensor representation. In particular ||J(D₂)||²=(d+4)||D₂||²/9. Cauchy applied to ⟨D₃,J(D₂)⟩ gives ||D₃||²≥9||D₂||²/(d+4). The constant part of F₃−F₂+1/4 is 1/20 in both dimensions and 9/(d+4)>1. The verifier checks the contraction identity on every degree-two matrix unit. Sharpness under binary failure remains open.

At the contact test it suffices to use an extreme subframe. Inserting these inequalities into K_d(1−ρ) proves 0.551606 / 0.484065 with planting and all-j complements, and 0.582609 / 0.504557 with all binary projectors. These guarantees use unrestricted complements in one lower dimension.

## Coupling to weighted polar bases

Let β=max_j [(d−1)||A_j||/s_j−1]. Compare with isotropic costs s_j Q_j/(d−1). A basis passing the earlier isotropic weighted-polar and binary theorem at u incurs at most (1+β) times its isotropic cost with identical assigned traces. Thus the combined contact rule reaches at least max(K_d(1−ρ),1−(1+β)(1−u)), with u=.757/.723 respectively. The planted and Helstrom switches are additional options. At .75 in dimension three either ρ≤1−.75/K₃≈.1742346142 or β≤7/243 suffices. In dimension four at .65 the corresponding conditions are ρ≤1−.65/K₄≈.1670835099 or β≤73/277. At ρ=.175, planting in dimension three yields .7493… . These sufficient regimes leave intermediate anisotropies uncovered.

## Unrestricted gain from a high-trace pivot

Scale the minimum trace to s_a=1. If the largest trace s_h≥R, the (h,a) complement already passes. Otherwise set b_j=a_ja, g_j=t(R−s_j), L₀=1−(d−1)t and K=1−(d−2)t in this section. Under failure b_j≤g_j, including j=a. The (h,j) complement gives a_hj≤g_h+L₀(s_j−1). Starting from the (h,a) complement, switching one arbitrary unit column in Q_h to j gives the operator inequality

    Q_h(A_a−A_j)Q_h ≤ [g_h−b_h−t(s_j−1)]Q_h.

Evaluate on Q_h ψ_j. Its A_j cost is exactly x_hj a_hj. Split ψ_j=Q_h ψ_j+P_h ψ_j in the A_a seminorm and apply the weighted square inequality with multipliers 1+q and 1+1/q. Use b_h≤g_h in the positive term and discard the negative term −(1+q)(1−x_hj)b_h. This gives

    b_j ≤ (1+q)g_h + (1+1/q)x_hj g_h + (1+q)(K x_hj−t)(s_j−1).

Sort by descending trace. Pad with zero weights and unit traces to N=d². Mix the all-j bound with the last bound using a fraction λ_j for the all-j bound, decreasing with rank. Sum against c_j. Since Σc_j b_j=Σc_j x_hj=1, failure implies 1≤B(s), where

    B(s) = t Σ c_j λ_j(R−s_j)
         + g_h [(1+q)Σ c_j(1−λ_j)+1+1/q]
         − (1+q)t Σ c_j(1−λ_j)(s_j−1)
         + (1+q)K max_j (1−λ_j)(s_j−1).

For fixed weights and order B is convex in the traces. The inherited score lower bound is affine in these traces:

    G(s) = (w−v+3uv Σπ_i²) Σπ_i s_i + v Σs_i(Aπ_i³+B₀π_i²),  π_i=c_i/d.

The fixed positive constants u,A,B₀ and visibility w are the prior Gram/recovery certificate's constants, reproduced in switch.py. It suffices to prove G(s)>ε[B(s)−1] at sorted vertices with k high traces R and the rest 1, because each ordered trace tuple is a convex combination of these vertices. At k>0 the maximum in B is (R−1)(1−λ_k). At k=0, g_h=v. For z=Σ_high π_i, equalize the two groups to p=z/k, r=(1−z)/(N−k), omitting empty groups. The old cubic terms are convex in each group's masses at fixed z. The quadratic part alone pays at least v B₀ Σs_i(π_i−mean_i)². At the vertex write ε(B−1)=bias+Σ c_i l_i. Completing the square pays for the residual linear variation at a cost of at most

    d²/(4v B₀) Σ (l_i−group_mean(l)_i)²/s_i.

The remaining scalar surplus is a cubic on [max(0,1−(N−k)/d),min(1,k/d)]. ranked.py checks every k and every z by exact Bernstein subdivision, using rational ε, q and ελ_j in ranked_constants.json. In total it accepts 51 leaves for d=3 and 88 for d=4. Under failure of the switches this proves G>0. The directions and weights of the frame were arbitrary. Only the multipliers of the new switch inequalities were optimized.

## Exact union optimum on the frame of two orthogonal tetrahedra

Take four qubit tetrahedral rays in each of two orthogonal planes, all c_i=1/2. The minimum over **all contacting costs on this frame** of the best planted, freely weighted polar or binary visibility is

    w=√(2/3),  r=√(8/9),  a=1/(3−4w+2r),  b=(1−a)/2,
    V=1−2a(1−w)=0.773401061073013… .

An exposing tuple has A_j=a(I_own−P_j)+b I_other and ρ=a/3. For the lower bound, at a fixed trial visibility average any separating costs over independent tetrahedral rotations, relative block phases and block exchange, permuting the labels together with the frame. The family of strategies is invariant and each infeasibility constraint is linear at fixed visibility. Trace normalization is common after averaging. The stabilizer of a tetrahedral ray kills its in-plane off-diagonal entries. Therefore it suffices to cover the symmetric costs with trace one, a in [0,1] and b=(1−a)/2.

A two-label polar on each plane costs 2a(1−w) in total. Alternatively plant a contact in one plane and assign all three residual columns to the other plane. The first plane contributes b on its remaining line. Projecting the three complementary basis columns onto the other plane can realize any rank-one qubit POVM with three labels by extending its Parseval matrix to a 3×3 unitary. For three tetrahedral Bloch points, the center of their face is their mean and their circumradius is r. The centered unit directions form a trine. Their projectors with weights 2/3 realize cost a(1−r). The matching Hermitian minorant for the three costs a(I−P_j) is a[(1−r)I−centre·σ]/2. Subsets using fewer distinct labels obey the same lower bound by completing to a triple. Thus this planted strategy costs b+a(1−r). Its visibility increases with a, whereas the polar visibility decreases. They cross at the stated value of a.

For the matching upper bound work at that exact intersection. Every weighted polar preserves the planes. In each plane two own labels cost at least a(1−w) by qubit discrimination, and using an opposite label costs at least b>a(1−w). A binary optimum always has a block-preserving realization by diagonalizing its block-diagonal witness difference.

Every planted basis has zero or greater cost on its first column. On its remaining same-plane line, every own label costs at least a/3>b, and each opposite label costs b. On the opposite plane every own label costs bI. If at most one complementary column is assigned to an opposite label, its projected mass is at most one, leaving total cost at least 2b. If all three use opposite labels, the trine lower bound applies. For exactly two opposite labels, take their qubit Helstrom minorant Y=(B₁+B₂−|B₁−B₂|)/2 for B_j=a(I−P_j) on their plane. For distinct labels it has trace a(1−w) and top eigenvalue y₊=a(1−w+1/√3)/2. A repeated label can be relaxed by allowing either of two distinct labels for those columns. On the third projected column the loss from using bI instead of Y is at most y₊−b, since its trace is at most one. Including the remaining same-plane line, total cost is at least 2b+a(1−w)−y₊. Both this quantity and 2b exceed 2a(1−w) by rigorous interval comparison. These cases exhaust label assignments, including arbitrary reassignment of the planted column. This proves the equality for this frame. The earlier finite bracket was [0.773375,0.773402].

The same V is the exact **fixed-input simulation threshold for this union** on the eight-outcome POVM. Twirl each of the two attaining strategies, transporting labels. Each twirled effect has coefficients α,β,γ on P_j, its own-plane perpendicular and the opposite-plane identity, with α+β+2γ=1/2. For the block polar, β=(1−w)/4 and γ=0. For the planted trine, the total own-perpendicular cost with unit coefficient is 1−r, so β=(1−r)/8; the total opposite-plane trace is one, so γ=1/16. Mix with planted probability p=4a(1−w)=2(1−V). The resulting β=γ=(1−V)/8 and α=V/2+(1−V)/8, exactly D_V(P_j/2). For any higher visibility the total exposing cost of the target is 1−v, strictly below the minimum 1−V of all allowed bases. This also proves fixed-input optimality without a contact-reduction assumption.

## Adversarial overlap optimization

The fixed-frame numerical SDP uses independent PSD cost matrices on each ray complement, trace normalization Σc_j s_j=1, binary support epigraphs and separated polar response cuts. It maximizes ρ after finding strict failure. The auxiliary frame walk moved complex Parseval frames at each outcome count from d+1 through d², using a finite PSD-generator LP, exact-form binary best responses evaluated numerically, and optimized labeling of the ordinary volume-polar draw. The latter is a necessary subset of the full collection of failure tests. Across 30 qutrit and 60 ququart proposals this found no strictly failing point at .75/.65. Fixed-frame full PSD searches on earlier adversarial and symmetric fixtures also returned no feasible proposal there. Solver failures and positive sampled scores give no infeasibility certificate.

Two stress trials **above** the requested visibilities admit exact conditional suprema for failure of all binary and all freely weighted polar bases.

* On a qubit tetrahedron plus a qutrit flag, at v=.77 the supremum of ρ is **127/450**. Twirl as above; normalize the own perpendicular cost to 1, with useful-label flag cost b and flag-label plane cost z. The omitted zero-perpendicular case has ρ=0. Then ρ=1/[3(1+b+z)]. Write t=(1−v)/3. A binary assignment putting the useful label on its own ray and on the flag gives score 2t−(1−2t)(b+z). Failure requires b+z≥2t/(1−2t). Set b=1/16 and z=2t/(1−2t)−b. On the plane the best score is bounded by the largest of 2t(1+b)−(1−w), t(1+b)+(2t−1)z, and 2(2t−1)z. The flag adds at most max(t(1+b)−b,2tz). All six sums are strictly negative except the displayed binary equality. Polars preserve the plane and binary optima can do so. Increasing z slightly makes that equality strict. Twirling preserves ρ after trace normalization. This gives the claimed supremum under strict failure.
* On the two-tetrahedron frame at v=.74 the corresponding supremum is **37/150**. The symmetric costs above have ρ=a/3. An opposite-plane pair achieves binary visibility b+|a−b|≥a. At a=.74 and immediately below, the same-plane binary visibility aw is smaller and b<a(1−w). On each plane a weighted polar must cost at least min(b,a(1−w))=b. Thus all binary and polar strategies fail for a approaching .74 from below. The full planted union rescues these costs. The numerical cost SDP gave .28221756 and .24665732 respectively at the two stress trials, consistent with the exact suprema under a strictly negative score buffer.

The true unrestricted minimum of the union and the sharp supremum of ρ conditioned on binary and polar failure at the requested trials remain unknown. An exact extremizer on one frame only yields a one-sided bound on a global minimum. Even a global maximizer of ρ subject to the failure constraints would also require checking the optimized complementary strategies before identifying a worst case for the union.

## Replay

Run `python3 -IS /absolute/path/to/verify_compressed.pyz` from an empty directory. The archive contains its rational constants and the fixed upstream Gram, recovery and weighted-polar checks. The numerical proposal scripts and frame_walk_results.json are separate from the proof. No previous certificate needs to be edited or installed.
