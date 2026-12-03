# Planted lines, volume-polar bases and universal projective visibility

The union passes .75 in dimension three and .65 in dimension four on all 52 certificate frames. The minimum ququart hybrid visibility in this corpus is in [.758019,.758021], attained on flagged Hesse. The new unrestricted bounds are .67049760 and .56097364. The exact arbitrary-frame infimum of pure planting remains open.

Run `python3 -IS /absolute/path/to/verify_planted.pyz` from an empty directory. The archive contains the data, integer and rational checks, and the fixed Gram-certificate dependencies. Values in the verifier's per-frame output are in millionths. The accompanying table gives them in visibility units.

## Which measurements are allowed

An input has effects E_i=c_i P_i with unit ray projectors P_i and Σ E_i=I. In the pure family a basis contains at least one of the P_i, and all its columns can be relabeled stochastically. In dimension four the three columns on its complement may form any orthonormal basis. We also analyze the stricter prescription that recursively plants a second projected contact. The finite ququart table uses the full adapted complement.

For the union we interpret B_plant ∪ B_polar ∪ B_pairs as a union of allowed strategies, with free convex mixing. A volume-polar basis is the unitary polar factor of the actual weighted columns f_i=√c_i ψ_i of an independent subset. The union can choose its subset distribution freely. A binary branch is any two-label projective strategy, including classical randomization. Requiring the whole polar branch to have fixed Cauchy–Binet probabilities can give a smaller set. The unrestricted theorem below also permits the earlier certified projective simulator.

## Certified finite infima

| Dimension | Pure planted | Union | Attaining fixtures in the same order |
|---|---:|---:|---|
| 3 | (3+√6)/8 = .681186217847… | (1+√(2/3))/(4−2√(2/3)) = .767423461417… | Hesse; tetrahedron with one flag |
| 4 | [.730713,.730716] | [.758019,.758021] | Two orthogonal tetrahedra; flagged Hesse |

The qutrit axial frame at c=.5 is another representation of the flagged tetrahedron. All other tested fixtures have certified lower bounds above the corresponding minimum's upper endpoint. For the ququart results the intervals enclose the optima and distinguish their attaining frames. No tilt was needed to pass either trial visibility.

**Exact qutrit Hesse calculation.** For witness W_j=P_j, planting i earns at most one on the planted column. On Q_i=I−P_i, every other Hesse ray has squared norm 3/4. Their nonzero projected directions have squared overlaps 1 or 1/3, as the verifier checks over the Eisenstein integers. A two-column basis assigned to two compressed rays has maximal score equal to the trace of the second witness plus the positive eigenvalue of their difference, allowing zero for a repeated assignment. The largest complementary score is (3/4)(1+√(2/3)). The target score is 1+2v. The projective 2-design construction below attains the resulting ceiling.

For the union the 72 independent Hesse triples have equal volume. Their unshrunk polar bases give the exact conditional visibility (1+4cos(π/9))/6; the intended squared overlap a is the square of the mean singular value of the unit-column matrix. Indeed the Gram eigenvalues are 1+cos(π/9+2πj/3), and its spectral projectors have constant diagonal. Clifford twirling fixes each intended ray and makes its two complementary eigenvalues equal. On a competing ray the largest possible overlap is (√a/2+√(3(1−a))/2)²<a. Thus the polar support of W_j=P_j is 3a. The best binary support is at most 1+√3/2 and the planted support computed above is smaller than 3a. This proves the union optimum.

**Exact flagged tetrahedron calculation.** Let B denote the qubit plane, put w=√(2/3), and take W_j=P_j−wB, W_f=0. A planted flag or a polar draw scores at most 1−w by qubit pair discrimination. On planting a useful ray the first column earns at most 1−w. Every useful witness compresses to a nonpositive matrix on the residual plane, since the perpendicular qubit direction has overlap at most 2/3 with any useful ray. Binary support is at most 1−w by the positive-part formula. The target score is 2[(1−w)v+(1−2w)(1−v)/3]. Its equality gives the displayed optimum. For attainment let q=(1−v)/3 and λ=2q/(1−w). Use paired tetrahedral polar columns and the flag with weight λ. The useful residuals are (q/2)(P_j+P_f). Their norms total 2q=1−λ. Each residual is implemented by a binary test with flag default in a basis containing the flag. This proves pure attainment as well.

## An unrestricted improvement from switching one complementary column

This argument uses the old simulator with its certified coefficients, draw probabilities and recovery rule. Its extra ingredient is a projective strategy that keeps a high-trace contact and changes one complementary column from one low-trace label to another.

Use the contact reduction for projective inclusion. The positive costs satisfy A_i P_i=0, s_i=tr A_i, Σ c_i P_i=I, π_i=c_i/d. It suffices, for every such tuple, to find a labeled basis with total score Σ_columns [t s_label−tr(A_label P_column)] nonnegative, t=(1−v)/d. This follows by taking the optimal POVM for a supporting witness, subtracting its Helstrom dual to obtain costs with contact, and comparing the projective support. The optimizing contact need not be the frame of a specified input. This distinction matters for pure planting. For unrestricted inclusion any projective basis that passes is allowed. Extreme weights on the contact rays use at most N=d² labels, π_i≤1/d. Pad with zero weights to N. A zero-trace cost gives a constant label.

For reference, this contact test follows directly by writing A_i=Z−D_v(W_i) for an optimal Helstrom majorant Z. For every basis the score just defined equals v times [Σ tr(W_label P_column)−tr Z]. Complementarity supplies the contact POVM. Conversely a projective strategy passing for every witness implies inclusion by separation of compact convex sets.

Scale the least trace to one and set R=1/t−(d−1). If the largest trace is at least R, plant its contact and assign all remaining columns to a least-trace label. Otherwise s_i∈[1,R]. For these traces the old simulator's guaranteed unnormalized score is

    G(s) = (w−v+3uv Σπ_i²) Σπ_i s_i + v Σ s_i(Aπ_i³+Bπ_i²).

Here w is its fixed pre-recovery visibility, u is the fixed singleton mass and A=3(h_*−m−j−u), B=3(m+j/d) are the positive constants of the preceding certificate. These constants are replayed from the old Gram and repeated-label checks. No coefficient or recovery component is varied.

G is affine in s. Represent s_i as the mean of endpoint traces using one uniform threshold on [1,R], setting the endpoint to R when s_i exceeds the threshold and to 1 otherwise. At an endpoint let k labels be high, with probability mass z. Averaging π within each group decreases G by convexity of x² and Ax³+Bx². With p=z/k, r=(1−z)/(N−k), omitting empty groups, the lower estimate is the cubic

    (w−v+3uv[zp+(1−z)r]) [1+(R−1)z] + v[Rzp(Ap+B)+(1−z)r(Ar+B)].

For every integer k the allowed z interval is [max(0,1−(N−k)/d),min(1,k/d)]. Exact Bernstein subdivision gives the following strict lower bounds on these intervals.

| d | v | exceptional k | ordinary lower bound g | exceptional lower bound −l |
|---|---:|---:|---:|---:|
| 3 | .67049760 | 4 | .000064 | −.00000102 |
| 4 | .56097364 | 8 | .000012 | −.000000185 |

If G is nonnegative we have the required strategy. If G is negative, the relative length of thresholds with ordinary cardinalities is less than l/(g+l). Sort the traces. The interval producing the exceptional cardinality is a single gap in that ordered list. Thus every high trace is at least R−D and every low trace is at most 1+D, where D=(R−1)l/(g+l). Both classes contain real labels: the least-trace label is low and a high trace exceeds one, excluding padded labels.

Put η=[1−(d−2)t]D. Suppose every planted strategy fails. For *every* high i and low j, planting i and filling its complement by j then gives x_ij=tr(P_i A_j)<η. Indeed its score is t s_i−[1−(d−1)t]s_j+x_ij≥−η+x_ij. Fix a high i and a real low reference a. Keep a on its complement except for one arbitrary unit column, switched to any low j. Relative to the all-a complement the improvement on that column is the Rayleigh quotient of Q_i[(A_a−t s_a I)−(A_j−t s_j I)]Q_i. Failure for all choices gives

    Q_i A_a Q_i ≤ Q_i A_j Q_i + (η+tD)Q_i.

For a low contact ψ_j, positivity and A_j ψ_j=0 give
⟨Q_i ψ_j,A_j Q_i ψ_j⟩=x_ij |⟨ψ_i,ψ_j⟩|².
Apply the preceding inequality and split ψ_j=P_i ψ_j+Q_i ψ_j in the A_a quadratic form. Squared norm of the sum is at most twice the sum of the squared norms. Consequently
⟨ψ_j,A_a ψ_j⟩≤2(η+tD)+4η|⟨ψ_i,ψ_j⟩|².
For a high contact the left side is already <η. Summing with weights c_j and using Parseval and Σ c_j|⟨ψ_i,ψ_j⟩|²=1 yields

    1 ≤ tr A_a ≤ 2d(η+tD)+4η < 1.

The last two strict numerical tests are rational. Hence at least one switched-column planted basis passes. This proves the unrestricted bounds for every outcome count, trace distribution and complex frame. Relative to .67049720725564 and .56097357054768 the gains are .00000039274436 and .00000006945232.

A constructive way to insist on strictly positive canonical polar weight is to take h=v−10⁻¹² and λ=(v−h)/(d−1+v). The polar measurement L has tr L_i=c_i, so 0≤L_i≤c_i I. Apply the new inclusion to F_i=D_{1/v}(D_h(E_i)−λL_i)/(1−λ). The effects are positive since their inverse-noise white term covers λc_i/v; they sum to I. Mixing the resulting simulator with the polar branch gives D_h(E). Both h still improve on the previous records. The exact v bounds use unrestricted bases from the fixed simulator as well as the new planted choice. An unrestricted inclusion at these v for the three-family union by itself is not established.

## Pure planting on all frames and on designs

Plant i with probability c_i/d and report i on that column. In dimension r=d−1 let w be any universal visibility available on the complement. Put x_ij=tr(P_i P_j), Q_i=I−P_i, k=[2+d(1−w)/(w(d−1))]⁻¹ and α=(1−2k)/d. On Q_i implement the POVM with effects

    c_j [k Q_i P_j Q_i + (α+k x_ij) Q_i].

Their sum is Q_i. A branch of weight k/w runs D_w on the compressed Parseval POVM {c_j Q_iP_jQ_i}. The residuals are nonnegative constants since α=k(1−w)/(w(d−1)); all are filled by classical labels. Write T(X)=Σ c_i P_i tr(P_i X). Direct expansion gives Σ c_i Q_i P_j Q_i=(d−2)P_j+T(P_j). The x_ij Q_i term cancels T(P_j) exactly. The resulting visibility is [1+(d−2)k]/d. This proves all-frame pure bounds .47595917… in d=3 and .43830692… in d=4. For a strictly recursive second planted line, apply the qutrit pure bound to the compressed input to obtain .39417418… in d=4.

The qubit constant w=√(2/3) also follows from the contact criterion above. Take at most four contact Bloch vectors with zero weighted mean. Some pair has dot product ≤−1/3 by squaring that mean and using Σπ_i²≥1/4. The unit Bloch axis along their difference has projection at least √(2/3) on the first and its opposite has the same projection on the second. A qubit positive cost vanishing on a ray is its trace times the perpendicular projector. Both columns have nonnegative contact score at w, independent of the cost traces. [Hirsch et al., qubit projective simulation](https://arxiv.org/abs/1609.06114)

A different choice on the complement gives a stronger frame-dependent bound. Run D_w on the unmodified compressed POVM and keep the intended planted labels. Put D=w+(1−w)/(d−1). The output divided by c_j is

    [ (1+(d−2)w)P_j + D T(P_j) + (1−w)(d−2)I/(d−1) ] / d.

A weighted projective 2-design has T(P_j)=(I+P_j)/(d+1), giving exact visibility [1+(d−2)w+D/(d+1)]/d. In d=3 this proves the **sharp infimum over all weighted qutrit projective 2-designs**, since Hesse attains the matching ceiling. In d=4 it gives .6242653866… with the new adapted qutrit input.

There is also an overlap test with no tomography penalty. For a trial v set A=dv−(d−2)w, K=1−v−(d−2)(1−w)/(d−1), and D as above. On the planted column report j with probability r_ij=A δ_ij+c_j(K−D x_ij); keep the same unmodified complementary D_w simulator. These rows sum to one. They are nonnegative if K≥D max_{i≠j}x_ij, A≥0 and A+K−D≥0. The new planted response cancels the T(P_j) term of the complementary measurement exactly and produces D_v(E). In qutrits this gives .675 if every distinct pair has squared overlap at most .256, and .75 if at most .174. In ququarts the corresponding certified pairs are .60 at .230 and .65 at .166. The inequalities use the current universal qutrit input in the adapted ququart complement.

For near-designs, let Ω=Σ c_i c_j |⟨ψ_i,ψ_j⟩|⁴−2d/(d+1). This equals the squared Hilbert–Schmidt norm of the difference of the frame superoperator T and the design superoperator: both preserve I and tr T=d as a superoperator. The difference annihilates I. Thus each output misses its design target by at most (c_j D/d)√[(1−1/d)Ω] in Frobenius norm. Using the tomography repair below gives pure visibility at least the design value divided by 1+(D/γ)√[(1−1/d)Ω], γ=(d−2)/d².

There is a separate frame-only regime near a classical measurement. For any allowed planted basis B, let δ=max_j ||P_j−diag_B P_j||_F. Measuring that basis and using the diagonal response of E_j produces diag_B E_j. The same repair gives visibility 1/(1+dδ/γ). In particular δ<1/81 suffices for .75 in dimension three. Minimizing δ over allowed bases makes this test invariant under unitary and label changes. These sufficient regimes leave an intermediate region. The unrestricted switching theorem does not require either frame-only test.

For the pure family, arbitrary n can be reduced to a worst-case search over at most d² positive effects: decompose the Parseval weights into extremes of Σ c_i P_i=I. Every basis permitted by a restricted support is still permitted by the original frame. Convex mixing and label extension give the claim. The exact unrestricted pure infima remain undetermined. Neither a pure all-frame record above the preceding unrestricted constants nor a frame with certified pure ceiling below .681186 was obtained.

## Positive compressed intercept without a positive common minorant

For a fixed i, the compressed Helstrom value m(B) has Hermitian dual variables Y satisfying Y≤B_j. A positive optimal trace can require a negative eigenvalue of Y. This occurs on a contact frame, even though m(A)=0.

Take four real unit vectors in dimension three with weights 3/4. The pivot is e₀. The other three are ψ_j=−e₀/3+(2√2/3)h_j with unit trine vectors h_j in its orthogonal plane. The trine is balanced and its frame operator is 3I₂/2, proving tightness. In that plane let b₁=b₃=e₁ and b₂=(e₁+e₂)/√2. Set u_j=b_j+2√2⟨h_j,b_j⟩e₀ and A_j=u_j u_j*. Set A₀=I−P₀. Then every A_j kills its contact and the Parseval POVM has total cost zero. The three compressed costs are exactly b_j b_j*. The two different ranges intersect trivially, so zero is their only common positive semidefinite minorant. Yet the optimum trace of a Hermitian minorant is 1−1/√2>0 by binary discrimination (merge the duplicate). Equivalently take Y=(B₁+B₂−|B₁−B₂|)/2. Thus an argument at nonzero intercept must retain the full Hermitian shift. If m(B)=0, the lower-dimensional dual contact theorem applies directly to the compressed costs with their compressed traces.

## How the finite certificates work

Every lower certificate is a finite weighted list of labeled bases, followed by a rigorous residual repair *inside the pure planted family*. Plant Haar-random complementary columns to a pivot chosen with probabilities c_i/d. Its response map on Hermitian scores, denoted by G, is

    G(X)=Σ_i(c_i/d)[P_i tr(P_i X)+(Q_i X Q_i+Q_i tr(Q_i X))/d].

The two-copy Haar moment on the r-dimensional complement is (I+swap)/(r(r+1)); summing its r columns gives the formula. A finite cubature with the same moments also exists by compactness and convexity. For the Hilbert–Schmidt inner product, G dominates 1/d times the mean pinching operator. The latter has quadratic form at least (1−2/d)||X||_F², using Σ(c_i/d)P_i=I/d and the nonnegative remaining diagonal terms. Therefore G≥γ I on the operator space. If a proposed physical mixture at v has errors H_j=D_v(E_j)−M_j with ||H_j||_F≤e_j, use it with weight s=1/(1+max_j d e_j/(γc_j)). In the extra branch add s/(1−s) times the response tr(P_column G⁻¹H_j) to the baseline c_j/d. The response probabilities are nonnegative and sum to one since ΣH_j=0. The exact target becomes D_{sv}(E). This argument requires arbitrary adapted complements; the finite ququart conclusions refer to that model.

Rounded bases are first replaced by actual bases. The Gram defect bounds their distance to a unitary polar. For a planted basis a two-plane rotation then aligns its first line with the exact ray. For a volume-polar basis the verifier proves invertibility on its selected subset and bounds the error to its required polar by a strictly positive Hermitian lower eigenvalue test. A binary branch only needs a unitary correction. The effects and error budgets are accumulated with integers and rational ceilings. Named algebraic frames use outward enclosures. Generic exact inputs are the packed rational columns whitened by the inverse positive square root of their frame operator. The older hard fixtures use the same packed integers as their earlier certificates. The checker verifies unequal traces and connected ray-overlap graphs for the generic adversarial inputs.

For an upper certificate W, the plant score at pivot i is the best first-column score plus the full support on its complement. In two complementary dimensions each label pair j,k gives exactly tr B_k+tr(B_j−B_k)_+ for B_j the compressed witness. The maximum includes repeated labels. In three complementary dimensions the checker either verifies a common Helstrom majorant or uses a separate matrix Y and scalars t_l for each assigned triple: Y+t_l I≥B_label(l) bounds the complementary score by tr Y+Σ t_l. For symmetric fixtures it enumerates pattern orbits under the pivot stabilizer. Tetrahedral even permutations are realized by qubit rotations; independent rotations and a block swap act on the double tetrahedron. Translations and SL(2,3) on the Hesse labels are generated by Weyl operators, the Fourier matrix and a diagonal shear. Permuting flags is allowed in the symmetry proof, and every transported strategy has its output labels transported with the matrices. The verifier encloses the distance from the rounded witness to the exactly covariant one and pays it twice in the support comparison.

The three-dimensional triple relaxation with three positive effects of trace one is actually exact. At an extreme point with no rank-one effect the three traceless supported perturbation spaces have total real dimension at least 9, greater than the 8 traceless equations for their sum. A small two-sided perturbation precludes extremality. If one effect has rank one it is a projector, and the remaining two trace-one effects are complementary on its perpendicular two-space. Spectral decomposition yields a mixture of ordered bases. The upper certificates only need weak duality.

The union additionally tests every binary pair and every independent volume-polar subset against the witness. Binary upper checks use Hermitian positive-part majorants. On ill-conditioned subsets where a polar orientation is unresolved, the checker can use a separate all-projective upper bound for the whole fixture. That bound uses W_j=P_j: if two assigned rays have squared overlap x, their two columns score at most 1+√(1−x). Minimizing the largest pair overlap over d distinct labels covers every assignment, since repeats have overlap one. Several generic ququart upper brackets are consequently wider than the symmetric brackets. All upper bounds allow reoptimization over the full family.

## Scope of the adversarial search

The certificate corpus contains the earlier 34 hard and symmetric fixtures and one new finalist at each of the 18 outcome counts across the two dimensions. At each count the search initialized from three complex Parseval frames, also considering Hesse for the nine-outcome qutrit, and made 35 local proposals. Its minimized screening objective was a union support upper estimate at W_j=P_j, including planted, freely selected polar and binary scores. For three-dimensional complements the screen bounds a triple using its best two-column discrimination bound and its remaining column. Endpoints were then tested with optimized witnesses and labeled primal mixtures. Separate qutrit explorations near Hesse and on the Weyl family sought a pure-planted ceiling below the Hesse value. Smooth support objectives and numerical optimization were only used for proposals. The finite-floor claim concerns the 52 replayed inputs; intermediate search proposals do not have individual floor certificates.

## Frame-by-frame certificates

The bounds enclose each optimum. Width varies with the available supporting witness. All decimal endpoints here are rounded outwards. For identical tetrahedral inputs and for Hesse the exact formulas above take precedence. Rows labeled walk are the adversarial finalists.

| Frame | d | n | Pure planted | Union |
|---|---:|---:|---:|---:|
| adv3 | 3 | 8 | [0.804687, 0.804689] | [0.828500, 0.828502] |
| axial-3-10 | 3 | 5 | [0.822071, 0.822091] | [0.822071, 0.822091] |
| axial-3-200 | 3 | 5 | [0.790871, 0.790873] | [0.790870, 0.790872] |
| axial-3-500 | 3 | 5 | [0.767423, 0.767424] | [0.767423, 0.767424] |
| axial-3-894 | 3 | 5 | [0.861683, 0.862278] | [0.861684, 0.861685] |
| axial-3-8944 | 3 | 5 | [0.861979, 0.862196] | [0.861980, 0.861981] |
| axial-3-900 | 3 | 5 | [0.866221, 0.866301] | [0.866221, 0.866223] |
| fourier-3-200 | 3 | 9 | [0.888692, 0.889609] | [0.888692, 0.984446] |
| fourier-3-908 | 3 | 9 | [0.871229, 0.978475] | [0.880673, 0.978475] |
| hesse | 3 | 9 | [0.681185, 0.681187] | [0.793128, 0.793129] |
| minframe3 | 3 | 7 | [0.969676, 0.969704] | [0.969920, 0.969947] |
| opordinary3 | 3 | 7 | [0.967503, 0.967512] | [0.968171, 0.968180] |
| oprepaired_pgm3 | 3 | 9 | [0.906078, 0.906139] | [0.910222, 0.910228] |
| opweighted3 | 3 | 9 | [0.882243, 0.883004] | [0.893944, 0.893965] |
| random-3-9-0 | 3 | 9 | [0.882688, 0.882818] | [0.886971, 0.886973] |
| random-3-9-2 | 3 | 9 | [0.845603, 0.845605] | [0.864220, 0.864221] |
| tet | 3 | 5 | [0.767423, 0.767424] | [0.767423, 0.767424] |
| wh | 3 | 9 | [0.713273, 0.713275] | [0.808966, 0.815503] |
| walk-3-4 | 3 | 4 | [0.829155, 0.830037] | [0.886190, 0.886323] |
| walk-3-5 | 3 | 5 | [0.822319, 0.822392] | [0.852064, 0.852065] |
| walk-3-6 | 3 | 6 | [0.810574, 0.810575] | [0.838141, 0.838142] |
| walk-3-7 | 3 | 7 | [0.791546, 0.791550] | [0.825907, 0.825909] |
| walk-3-8 | 3 | 8 | [0.851242, 0.851926] | [0.855981, 0.855982] |
| walk-3-9 | 3 | 9 | [0.720924, 0.720925] | [0.792643, 0.792645] |
| adv4 | 4 | 16 | [0.778999, 0.909093] | [0.846238, 0.924818] |
| axial-4-10 | 4 | 6 | [0.824116, 0.955339] | [0.831116, 0.955339] |
| axial-4-200 | 4 | 6 | [0.805939, 0.953555] | [0.806335, 0.953555] |
| axial-4-500 | 4 | 6 | [0.784169, 0.938833] | [0.785581, 0.938833] |
| axial-4-900 | 4 | 6 | [0.812097, 0.984488] | [0.812097, 0.984488] |
| axial-4-9025 | 4 | 6 | [0.814568, 0.984850] | [0.814568, 0.984850] |
| double | 4 | 6 | [0.784700, 0.785584] | [0.785581, 0.785584] |
| flaghesse | 4 | 10 | [0.757963, 0.758021] | [0.758019, 0.758021] |
| fourier-4-200 | 4 | 16 | [0.812395, 0.995521] | [0.903047, 0.995521] |
| minframe4 | 4 | 13 | [0.825811, 0.919152] | [0.838332, 0.919152] |
| opordinary4 | 4 | 7 | [0.860345, 0.966978] | [0.867992, 0.971198] |
| opweighted4 | 4 | 10 | [0.836233, 0.912435] | [0.846372, 0.978159] |
| random-4-10-0 | 4 | 10 | [0.804800, 0.931768] | [0.879873, 0.931840] |
| random-4-13-2 | 4 | 13 | [0.818725, 0.914107] | [0.832134, 0.914107] |
| random-4-16-0 | 4 | 16 | [0.764003, 0.927420] | [0.865836, 0.927420] |
| sicsic | 4 | 8 | [0.730713, 0.730716] | [0.773375, 0.773402] |
| walk-4-10 | 4 | 10 | [0.810022, 0.875790] | [0.825772, 0.875790] |
| walk-4-11 | 4 | 11 | [0.813916, 0.882047] | [0.828659, 0.882047] |
| walk-4-12 | 4 | 12 | [0.813739, 0.898041] | [0.828452, 0.898929] |
| walk-4-13 | 4 | 13 | [0.826096, 0.896939] | [0.834120, 0.896939] |
| walk-4-14 | 4 | 14 | [0.825440, 0.892788] | [0.837019, 0.895587] |
| walk-4-15 | 4 | 15 | [0.801225, 0.881083] | [0.824717, 0.882898] |
| walk-4-16 | 4 | 16 | [0.805790, 0.894600] | [0.831454, 0.895618] |
| walk-4-5 | 4 | 5 | [0.816973, 0.919133] | [0.837830, 0.920096] |
| walk-4-6 | 4 | 6 | [0.790125, 0.895353] | [0.815631, 0.895353] |
| walk-4-7 | 4 | 7 | [0.797582, 0.894115] | [0.821367, 0.894115] |
| walk-4-8 | 4 | 8 | [0.791048, 0.881454] | [0.823700, 0.881454] |
| walk-4-9 | 4 | 9 | [0.818898, 0.889932] | [0.829895, 0.895343] |
