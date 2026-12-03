# Correcting the dual selection problem

For (v>0), write (D_v(X)=vX+(1-v)\operatorname{tr}(X)I/d). For a tuple of positive semidefinite costs define

    F_v(A) = max_basis Σ_j max_a [(1−v)tr(A_a)/d − ⟨u_j,A_a u_j⟩],
    m(A) = max_Y {tr Y : Y Hermitian, Y ≤ A_a for every a}.

The proposed inequality (F_v(A)≥0) for arbitrary PSD tuples is false, even on a single label. Taking every (A_a=I) gives (-dv). Taking every (A_a) equal to the same nonzero rank-one projector gives (-v). The correct matrix-only criterion is

    v_d ≥ v   iff   F_v(A) + v m(A) ≥ 0 for every PSD tuple with n ≤ d².

**Derivation.** By separation, inclusion is equivalent to comparison of the two support functions for every witness W. Helstrom duality computes the noisy support as min tr Z subject to Z≥D_v(W_a); the scalar interior provides strict dual feasibility. Subtract (D_v^{-1}(Z)) from all W's at an optimum. This lowers both supports by tr Z. The negated shifted images A are PSD and their new optimal Helstrom upper bound has trace zero, i.e. (m(A)=0). The ONB support in this gauge is (F_v(A)/v). Conversely every PSD tuple with (m(A)=0) is realized by (W_a=-D_v^{-1}(A_a)). For arbitrary PSD A subtract an optimum Y from every cost: (m(A-Y)=0) and (F_v(A-Y)=F_v(A)+v\operatorname{tr}Y), proving the criterion. The outcome cutoff follows by rank-one refinement, decomposing scalar frame weights into extremal weights on at most d² linearly independent projectors, and coarse-graining.

Equivalently the zero-optimum test uses traceless T alone: (max_{\operatorname{tr}T=0}\min_a\lambda_{\min}(A_a-T)=0), since the left side is (m(A)/d). Its contact interpretation follows from the dual SDP (m(A)=\min_{E}\sum_a\operatorname{tr}(A_aE_a)). At zero this requires supports in the respective kernels summing to I. In particular inactive labels can be dropped while retaining a contact solution; the smaller tuple is the harder basis test. Subtracting an individual minimum eigenvalue *increases* that label's payoff by (v\lambda_{\min}(A_a)). This makes the proposed test easier. Rank deficiency alone does not restore the missing gauge condition.

## A spectral reduction in dimension three

For fixed first unit vector u and first label a, set (P=I-uu^*), (H_i=(1-v)\operatorname{tr}(A_i)I/3-A_i), (D=H_b-H_c). The exact optimum over the remaining two columns with labels b,c is

    [tr P(H_b+H_c) + sqrt(2 tr(PDPD)−(tr PD)²)]/2.

This is the spectral spread of a two-dimensional compression, by choosing the first remaining column in the top eigenspace of PDP. Maximize this quantity plus (u^*H_a u) over all ordered labels and all unit u. Repetitions are allowed. Thus failure of the corrected test in the contact gauge is an exact quartic positivity problem on complex projective two-space: for every triple require (r=-2u^*H_a u-\operatorname{tr}P(H_b+H_c)>0) and (r²>2\operatorname{tr}(PDPD)-(\operatorname{tr}PD)²) everywhere. The radical squared expands as (2\operatorname{tr}D²-(\operatorname{tr}D)²+2\operatorname{tr}D\,u^*Du-4u^*D²u+(u^*Du)^2). This reduction leaves a continuous matrix-tuple problem for a universal proof.

## Adaptive kernel selection has a sharp qutrit obstruction

Test the Hesse witness (W_a=P_a) and its tight contact frame (E_a=P_a/3). The optimal dual is scalar, and the slacks are (v(I-P_a)). Force only the first basis column into any contact kernel, leaving both other columns and all output labels free. The first contribution is one. In its orthogonal plane, all other projected rays have squared norm 3/4. For labels b,c the exact two-column score is (3/4+\sqrt{(3/4)^2-|\langle b,Pc\rangle|^2}). The squared projected overlaps for distinct remaining labels are 3/16 or 9/16, with the former attained for every first ray. Repeated labels or using the annihilated ray cannot improve the score. The verifier enumerates the overlaps over the Eisenstein integers. The best such basis thus scores ((7+\sqrt6)/4), against a target (1+2v). The largest visibility this rule can certify on Hesse is **((3+\sqrt6)/8=0.68118\ldots)**. Mixtures cannot lift this ceiling. Even a first column within sine-angle 0.045 of any kernel fails at 0.75: rotate it back by the minimum plane rotation. Every column projector moves by at most that sine in operator norm (its old and new unit vectors have real overlap at least the rotation cosine), changing the total by at most three times the sine. Relabeling can be optimized on either side of this bound.

A fixed input-independent random ONB distribution also has a sharp obstruction already on rotated projective inputs. Take (W_i=P_i) for an orthogonal resolution and average its common rotation by Haar. For each sampled column the overlaps have the uniform simplex law. The expected maximum is (H_d/d), by integrating the inclusion-exclusion tail (sum_{k=1}^d(-1)^{k+1}\binom dk(1-kt)_+^{d-1}). Hence some rotated input scores at most (H_d), even with optimal input-dependent labeling. The ceilings are 5/12 and 13/36. On projective inputs Haar sampling attains these values: assign each column its maximizing label, then stabilizer symmetry and trace fix the depolarized effects. This obstruction concerns samplers whose distribution of bases is fixed. An adaptive distribution can use the input measurement.

## Excluding a region of genuinely noncommuting costs

Normalize max tr A_a=1, assume the correct contact condition, and take any plane S with orthogonal projector P and complement Q. Put (delta=\max_a\|QA_aQ\|). Write (w=0.8164<\sqrt{2/3}), a universal qubit visibility. Then, whenever ((1-v)/d≤(1-w)/2),

    F_v(A) ≥ w−v − (d−2)(1+w)δ.

Indeed let E be a zero-cost contact decomposition. For the compressed costs (B_a=PA_aP|_S), the compressed POVM has cost at most ((d−2)δ). The identity (A_a^{1/2}P E_a^{1/2}=-A_a^{1/2}Q E_a^{1/2}) gives the bound by summing squared Hilbert–Schmidt norms. The corrected qubit criterion supplies a labeled plane basis with total cost at most ((1-w)\sum_{j≤2}\operatorname{tr} B_{a_j}/2+w(d−2)δ). Extend by any basis of Q assigning every additional column to a label of trace one. Use tr A≥tr B, sum of the two selected traces ≤2, and the displayed assumption to obtain the result. The omitted off-diagonal blocks of A need not vanish. Thus any counterexample at the Hesse thresholds must violate the plane-tail condition for **every** plane: (delta>1/80) in dimension three, or (delta>1/110) in dimension four. At the slightly larger rational visibility brackets checked by the verifier the estimates are still strict. Monotonicity in v transfers the result to each threshold.

Here is a self-contained qubit bound. Normalize an arbitrary witness (a_iI+r_i\cdot\sigma) to ONB roof one by a common scalar shift. Then (R_i=1/2-a_i≥0) and (|r_i-r_j|≤R_i+R_j) from the two labels in an optimal axis. A common point of balls of centers (w r_i) and radii (R_i) supplies a Helstrom upper bound of trace one. At the minimum common dilation c of the original balls, stationarity and Carathéodory give at most four active unit center directions with zero in their convex hull. Some pair has inner product ≤−1/3 by squaring this convex combination. Its centers are separated by at least (c\sqrt{R_i^2+R_j^2+2R_iR_j/3}≥c\sqrt{2/3}(R_i+R_j)). Thus (c≤\sqrt{3/2}). Zero radii follow by a limit, and coincident centers are immediate.

## Recovering universal visibility with binary tests

The following conversion applies to **any** simulator at visibility w which includes a deterministic-label strategy of mass (p_i) at each label i. For rank-one effects (E_i=c_iP_i) with (\sum c_i=d), put

    K = Σ_i p_i/(d−1−c_i),     λ=1/(1+K),     t_i=λ p_i/(d−1−c_i).

Use λ times the old scheme after removing the designated deterministic components. For each default label i run a separate mixture of binary tests of total mass (L_i=t_i+λp_i=t_i(d-c_i)). For each j≠i include a test of mass (t_i c_j) measuring (P_j); report j on success and i otherwise. In this branch each non-default gets (t_iE_j), and default i gets (t_i E_i+(L_i-t_i)I) by completeness. Thus all recovered branches give ((\sum_i t_i) E_j+λp_j I) to label j. They restore the removed scalar effects, and (sum t_i=1-λ) verifies normalization. Final visibility is ((w+K)/(1+K)).

Apply this to the **unchanged** Gram program. Triple proposals with three identical labels are exactly deterministic, with (p_i=3h(c_i/d)^3) and (h=1/3+a(3-3/d)+b(1-1/d^2)) for its fixed coefficients a,b. The four-dimensional wedge vanishes on these triples. Pad extremal rank-one frames by zeros to d² labels. Convexity of (c^3/(d-1-c)) on [0,1] and Jensen give (K≥3h/[d^3(d^2-d-1)]), including arbitrarily small traces. Frames with more labels decompose into extreme weights on their own rays and higher-rank effects are coarsened after spectral refinement. Exact bounds are

| d | Fixed-input h | New universal lower bound |
|---|---|---|
| 3 | 31235866817/225000000000 | 6725207285627/10156235866817 |
| 4 | 2814864813881/24000000000000 | 1047986056562837/1878271621604627 |

The original seven-coefficient ceilings concern the unmodified output formula. No coefficients were optimized in this conversion. The standalone archive embeds the original Bernstein checker and independently checks the recovery arithmetic.
