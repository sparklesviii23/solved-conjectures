# Unrestricted qutrit projective simulation at three quarters

**Theorem.** For every finite POVM \(E_1,\dots,E_m\) on \(\mathbb C^3\) the effects
\[
 \boxed{\displaystyle \frac34 E_i+\frac{\operatorname{tr} E_i}{12} I}
\]
are realized by a convex mixture of labelled orthonormal-basis measurements. A label may be repeated or unused in any one basis. Equivalently, the universal visibility \(v_3\) is at least \(3/4\). The theorem has no restrictions on ranks, probabilities, phases or the finite number of outcomes.

**Proof status.** This is an exact computer-assisted proof. The argument below reduces the theorem to a finite inequality on integers and rationals. A stand-alone checker verifies it. No numerical optimization result, tolerance, discretization of the inputs or estimate on a grid is used for acceptance. This establishes N22 subtarget 2. Determining the optimal visibility is a separate question.

## Two-file replay

Put [replay.py](replay.py) and [three-quarters.gz](three-quarters.gz) in the same directory. From it use Python 3.10 or later with the standard library only.

~~~sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/replay.py" "$D/three-quarters.gz" 3/4
~~~

The [exact replay](standalone750.log) gives
\[
\begin{aligned}
 84\delta &= 130961342284353/4398046511104,\\
 D_3 &= 12828746392047/703687441776640,\\
 D_4 &= 7385256029091717/22517998136852480,\\
 84\delta-D_3-D_4 &= \boxed{662726296582250139/22517998136852480>0}.
\end{aligned}
\]
The last number is a margin in certificate units. The visibility is the exact fraction \(3/4\).

The key step is to hold two contacts fixed and form a positive matrix using **all seven remaining choices**. Expanding this square produces terms on both three and four distinct contacts. Their combined positivity will be used only after summing the two calculations. Section 5 gives the precise construction.

## 1. Reduction to nine slots

Use a generic visibility \(0<V<1\), write \(D_V(E)=VE+\alpha\operatorname{tr}(E)I\) with \(\alpha=(1-V)/3\), and put \(R=1/\alpha-2\). At \(V=3/4\) these parameters are \(1/12\) and 10. The argument applies at any V for which the exact inequality of Section 8 holds.

For a fixed finite set of labels the convex hull of labelled bases is compact by compactness of the unitary group and finite dimensionality. A failure gives a strict separating score tuple \(H_i\) of Hermitian matrices. Since depolarization is self-adjoint for the trace pairing, maximizing the score over input POVMs gives
\[
 \max_{\substack{F_i\succeq0\\\sum F_i=I}}\sum_i\operatorname{tr}(D_V(H_i) F_i)
 =\min_{T\succeq D_V(H_i)\ \forall i}\operatorname{tr}T.
\]
Both sides have strictly feasible points, \(F_i=I/m\) and a sufficiently large scalar T. At optimality \(A_i=T-D_V(H_i)\succeq0\) annihilates the support of \(F_i\), since each \(\operatorname{tr}(A_i F_i)\) is nonnegative and their sum is zero.

Split the optimal effects spectrally. On that finite list of unit rays take a vertex of the nonnegative coefficients resolving I. At most nine are positive, since a dependence in the nine-dimensional real space of Hermitian matrices would give a two-sided perturbation. Each coefficient is at most 1. Give each retained ray its parent cost, reindex, and fill to nine slots by duplicating an existing contact at zero weight. Assigning slots to a basis always induces an assignment of original labels. With \(u_i\) three times the coefficient,
\[
 \|v_i\|=1,\quad P_i=v_iv_i^*,\quad 0\le u_i\le3,\quad
 \sum_i u_i=9,\quad \sum_i u_iP_i=3I,\quad A_iP_i=0,\quad s_i=\operatorname{tr}A_i .
\]
Strict separation says that every labelled basis of projections \(R_b\) has strictly positive loss
\[
 \sum_{b=1}^3\big[\operatorname{tr}(A_{j_b}R_b)-\alpha s_{j_b}\big]>0 .
 \tag{1}
\]
Indeed \(D_V^{-1}(B)=(B-\alpha\operatorname{tr}(B)I)/V\). Apply this to \(T-A_i\) and use \(\operatorname{tr}(D_V^{-1}T)=\operatorname{tr}T\).

A zero cost contradicts (1) by assigning the whole basis to it. Giving \(P_j\) to j and its complementary plane to i gives
\((1-2\alpha)s_i-\operatorname{tr}(A_iP_j)-\alpha s_j>0\). Thus
\[
 s_i\le R s_j\quad\text{for all }i,j,\qquad M=\tfrac19\sum_i u_i s_i>0 .
 \tag{2}
\]
No further comparability of the traces will be imposed.

## 2. Signed target on triples

Use all ordered triples of distinct slots. Denote their projectors by \(X,Y,Z\), their weights by \(u,v,w\), and their first cost by A with \(s=\operatorname{tr} A\). Let \(x=\operatorname{tr}(XY)\), \(r=2x-1\), and
\[
 L=w(Z-I/3)+[u(X-I/3)+v(Y-I/3)]/7,\qquad d=w-(9-u-v)/7 .
\]
At fixed first two slots both L and d sum to zero over the seven completions. Set \(\ell=(\operatorname{tr}XL,\operatorname{tr}YL,\operatorname{Re}\operatorname{tr}XYL)\), and let \(\operatorname{Herm}B=(B+B^*)/2\).

The vector of 290 signed coefficients **z**, divided by the positive integer scale in the file, combines the following ordered lists. This order specifies the target in full.

* For a given factor f, the conditional list contracts A against \(fr^h(I\ell,Y\ell,L,\operatorname{Herm}(YL),\operatorname{Herm}(YXL))\) for \(h=0,1,2\), then against \(fr^h d(I,Y)\) for \(h=0,1,2,3\). The first two groups of three use the entries of \(\ell\) in order.
* The row list at f is \(f(s[v-(9-u)/8],\ s[vx-(3-u)/8],\ v\operatorname{tr}(AY)-3s/8)\). It sums to zero over the second slot at fixed first slot when f depends only on u. The third slot then has seven choices. These identities use \(AX=0\) and the two frame sums.
* Use the conditional list at \(u^2,v^2,u^2v,uv^2\), the row list at \(u^2\), the conditional list at \(1,u,v,uv\), and the row list at \(u,1\), in that order. Finally use \(us/6\) with coefficient \(\delta\).

Adding the resulting scalar over all ordered triples gives
\[
 84\delta M
 \tag{3}
\]
because each first slot occurs \(8\cdot7\) times. The checker constructs these words directly in **targets**.

## 3. Valid tests and their matrix representation

For a positive semidefinite H the tests below are linear in H. We use the slot numbers 0,1,2 locally on a triple and 0,1,2,3 on a quartet.

| Code | Contribution |
|---|---|
| S | \(\operatorname{tr}(A_i H)\) |
| B | \(\operatorname{tr}((A_j-A_i)H)+[(1-2\alpha)s_i-\alpha s_j]\operatorname{tr}H\) |
| R | \(h(s_i-s_j/R)\) using a nonnegative scalar h |
| P | \(s_i\operatorname{tr}[H(3I-uX-vY-wZ)]\) on triples |
| T | Assign H to i with contribution \(\operatorname{tr}(A_iH)-\alpha s_i\operatorname{tr}H\) |

S and R are nonnegative by (2) and positivity. P is nonnegative by completeness. B follows by spectral decomposition of H, assigning each eigenvector to j and its complementary plane to i. T is used jointly for three assigned labels after the corrections in Sections 7 and 8.

For that joint use we need the following fact. Three positive semidefinite effects of equal trace summing to that trace times I are a nonnegative combination of labelled bases. A zero common trace is trivial. Otherwise divide through by that trace. At an extreme triple of trace-one effects, some effect has rank one. Indeed if all ranks \(r_i\) were at least two, the supported traceless Hermitian perturbations would have total real dimension \(\sum_i(r_i^2-1)\ge9\). Their sum has dimension at most eight, so there would be a nonzero admissible two-sided perturbation. A rank-one effect is a projection. The others are complementary on the remaining plane and diagonalize together, with eigenvalues \(t,1-t\) and \(1-t,t\). This gives a mixture of two bases. The claim follows by convexity and compactness.

For any local tuple put \(G_{ab}=v_a^*v_b\). An edge \(4a+b\) denotes \(G_{ab}\), loops give 1, and a list x denotes the product \(g_x\) of its edges. A matrix monomial \((a,b,x)\) denotes \(g_xv_a v_b^*\), or \(g_xI\) when \(a=b=-1\). Every such monomial has norm at most one. Reversal of all edges and exchange of endpoints gives the adjoint. Tracing inserts the edge \(b\to a\) for outer products and gives a factor three for I.

The certificate stores generator rows and lower triangles of real symmetric coefficient matrices. A row is an overlap monomial times a scalar 1, a column, or a conjugate cross product of two columns. The indicated row combinations and weight factors are described in Section 4. Every block matrix B is checked strictly positive definite by fraction-free elimination. Explicitly, with pivot p and preceding pivot q (initially 1), a trailing entry becomes \((p b_{ij}-b_{it}b_{jt})/q\) at step t. Exact divisibility and positive pivots are checked. The updated trailing matrix is p times the Schur complement of the original leading block, by induction. Hence these checks suffice. Summing \(B_{ij} f_i f_j^*\) gives a positive matrix or a nonnegative scalar. Scalar outputs multiply I except in the scalar R test.

For ordered lists of columns U and W of equal length write \(J=U^*W\). The basic polynomial identity uses
\[
 (\det J)I-W\operatorname{adj}(J)U^* .
 \tag{4}
\]
At length two this is \(\overline{u_1\times u_2}(\overline{w_1\times w_2})^*\), by expanding the two cross products. At length three it is zero by the inverse formula for nonsingular factors, then by polynomial continuity. At length four \(\det J=0\) by rank. All these statements include singular configurations.

## 4. Reading the local blocks

All rows and integer coefficients are explicit. The only arrays requiring special interpretation are given below and in Sections 5 and 6. All block contributions, zero coefficients and transfers have the same divisor as **z**.

* A triple entry is \([{\rm mode},i,j,{\rm factors},{\rm subset},{\rm rows},{\rm lower}]\). The whole block has a nonnegative factor given by the factors list and the principal Gram determinant on the subset, with empty determinant 1. A positive tag t uses weight number t with one-based indexing, a negative tag uses 3 minus weight number \(|t|\). Multiply these factors. Each row \([{\rm tags},{\rm columns},{\rm edges}]\) uses additional positive tags for the row itself. The columns list has length zero, one or two according to Section 3. The lower triangle is in row order. Apply the test in the table and sum over ordered distinct triples.
* A quartet entry is \([{\rm mode},{\rm subset},{\rm rows},{\rm lower}]\). The principal determinant is again a nonnegative factor. Each row is a sum of integer multiples of generators \([{\rm columns},{\rm edges}]\). Use \(i=0,j=1\) and for T exclude slot 3. Sum over ordered distinct quartets with multiplier \(u_0u_1u_2u_3\) in local notation.
* Each zero entry \([k,a,b,x,r]\) adds r times the real or Hermitian part of (4) multiplied by \(g_x\) for lists a,b of length three. For length four use only the determinant times I. The three arrays indexed by k are defined in Section 8. The scalar array uses length four only.

The stand-alone file has 4,780 triple blocks, 292 quartet blocks and 51 further positive blocks in Section 5. There are 693 zero entries and 786 transfers. No completeness of the generator lists is needed.

## 5. Conditional matrix squares

Fix distinct slots i,j and let K be the other seven slots. On each triple i,j,k let \(f_k\) be a column or scalar. Both matrices below are positive semidefinite,
\[
 \begin{split}
 H_0&=\left(\sum_{k\in K}u_k f_k\right)\left(\sum_{l\in K}u_l f_l\right)^*,\\
 H_1&=\sum_{k\in K}u_k f_k f_k^*
    -\tfrac13\sum_{k,l\in K}u_k u_l G_{kl} f_k f_l^*.
 \end{split}
 \tag{5}
\]
Indeed let D have columns \(\sqrt{u_k}v_k\) for \(k\in K\) and F have columns \(\sqrt{u_k} f_k\). Then \(DD^*\preceq3I\) by completeness, hence \(D^*D\preceq3I\), and \(H_1=F(I-D^*D/3)F^*\).

An entry of **kernels** is \([{\rm mode},e,{\rm generators},{\rm lower}]\). Factor the positive coefficient matrix into a sum of real outer products for the argument. Each vector of coefficients defines one linear combination of the indicated generators, used as \(f_k\) for **every** k. Sum (5) over these outer products using type \(e=0\) or 1. Apply S, B or R at the fixed slots i,j, multiply by \(u_i u_j\) and sum over ordered distinct i,j. Call the resulting nonnegative total \(L_{\rm pair}\). The checker expands both triangles of each coefficient matrix so no factorization is needed.

Set \(c_0=1,c_1=-1/3\). For \(k\ne l\), a summand of (5) after weighting uses
\[
 u_i u_j u_k u_l\, c_e G_{kl}^{\,e} f_k f_l^* .
\]
This is a quartet contribution, with \(G_{kl}^0=1\). Slot 2 in the second generator becomes slot 3. For \(k=l\), including the first term of \(H_1\), the contribution is
\[
 u_i u_j(e u_k+c_e u_k^2)f_k f_k^* .
\]
This is a triple contribution at exponents \((1,1,1)\) and \((1,1,2)\). The same coefficient matrix supplies both parts. Write the corresponding totals as \(L_{\rm off}\) and \(L_{\rm diag}\). The sole sign inference is
\[
 L_{\rm off}+L_{\rm diag}=L_{\rm pair}\ge0 .
 \tag{6}
\]

## 6. Transferring a signed term

A transfer entry \([0,a,b,x,z,r]\) adds a signed quartet term of coefficient r to the cost at slot 0. Take the real trace pairing with the monomial \((a,b,x)\), multiplied by the quartet weight, summed over all ordered distinct quartets. Write Y for the sum of these transfers. Subtract the same sum in the triple calculation as follows.

The eliminated slot \(z\ne0\) occurs either zero times or once as a column and equally often as a conjugate column. An edge \(s\to t\) contributes one conjugate at s and one column at t. An outer product contributes one column at a and one conjugate at b. The checker verifies the counts. With the other three slots retained, a missing z sums with multiplier \(9-\sum u_h\) over the retained h. A single occurrence is linear in \(P_z\), so use
\[
 \sum_{z\ {\rm available}}u_zP_z=3I-\sum_{h\ {\rm retained}}u_hP_h .
\]
For the identity part contract the two edges through z into a direct edge. If one incidence belongs to the outer product, move that endpoint instead. An isolated \(P_z\) becomes I. For each subtracted part replace z by h and omit loops. Taking Hermitian parts commutes with the sum. All six orders of the retained slots occur. This gives exactly the triple expression subtracted in **transfers**.

## 7. Triple correction and charge

Combine the signed target, the negative transfers, the triple tests and \(L_{\rm diag}\). For each unordered triple collect all six orders into coefficients of the nonnegative weight monomials. Compute one representative \(e=(e_0,e_1,e_2)\) sorted in decreasing order, adding contributions under every permutation that puts the exponents in this order. Permuting the data gives the other coefficients. Denote the three raw T effects at this coefficient by \(T_i\) and the three total cost coefficients by \(C_i\), including the raw T losses.

For a polynomial matrix H, write \(b(H)\) for the sum of absolute coefficients after the reduction below. Every monomial has norm at most one. For the compressed bound \(b_i(H)\) omit terms with either endpoint i after reduction. This bounds \(\|(I-P_i)H(I-P_i)\|\) and is valid for pairing with \(A_i\). To reduce a scalar term containing \(G_{01}G_{12}G_{20}\), use (4) at length three with both column lists \(0,1,2\). The coefficient of this scalar cycle is 1. Replace it by the negative of all other terms. Each remaining scalar term has fewer copies of this cycle, so reduction terminates. The checker uses explicit lists of directed edges and exact coefficients throughout.

Put \(U=\sum_i T_i\) and
\[
 K_i=(2\operatorname{tr}U-3\operatorname{tr}T_i)I-3U,
 \qquad h=\max_i b(K_i)/9 .
\]
Add \(K_i/9+hI\succeq0\) to each effect coefficient. The evaluated effects remain positive because the raw polynomial was positive by the block construction and the weight monomials are nonnegative. At each coefficient the new traces all equal \(\operatorname{tr}U/3+3h\) and the sum equals that scalar times I. Thus Section 3 applies after evaluation. Let \(L_3\) denote all corrected ordinary triple tests, including their slacks. It is nonnegative.

The error bound for slot i at this monomial is
\[
 b_i\big(C_i+(K_i-\alpha\operatorname{tr}(K_i)I)/9\big)+Vh
 =:d_{e,i}.
\]
Indeed an added \(hI\) contributes \(Vhs_i\) to loss, and \(A_i\) has trace \(s_i\) and support in \(I-P_i\). The bound multiplies \(s_i\). Put \(N_t=9\cdot3^{\max(0,t-1)}\). Then \(\sum u_i^t\le N_t\) and \(\sum u_i^t s_i\le N_t M R^{[t=0]}\) by (2), \(u_i\le3\), and the definition of M. A zero power means 1 even at zero weight.

If \(g_e\) permutations preserve e, one can sum over ordered distinct triples and divide by \(g_e\). This averages any dependence of the bound on the representative. Bounding those nonnegative sums by unrestricted products gives
\[
 D_3=\sum_e\frac{\prod_i N_{e_i}}{g_e}\sum_i R^{[e_i=0]}d_{e,i},
 \qquad
 84\delta M-Y+L_3+L_{\rm diag}\le D_3 M .
 \tag{7}
\]
The replay lists all ten charges.

## 8. Quartet correction and conclusion

Use three arrays of coefficients on the local slots \(0,1,2,3\). In each array group a monomial and its adjoint, taking the Hermitian part, and group permutations as specified below. All groupings add coefficients without division. This preserves the sum over the indicated orders because a relabelling permutes its summands. Let \(e_k\) now denote the sum of absolute coefficients of array k, including division by the file scale.

* Array 0 records the ordinary quartet costs, the transfers Y, \(L_{\rm off}\) and cost identities. Move the cost label to slot 0, discard terms killed by \(A_0P_0=0\), and permute the other three slots. Summing over all ordered quartets gives an upper bound by the sum of \(e_0 s_0\) times the quartet weights.
* Array 1 records \(H-I\operatorname{tr}H/3\) from each T entry and zero identities, under permutations fixing the excluded slot 3. For a fixed exclusion, sum over the six orders of the remaining slots. Write \(T_i\) for the total effects assigned to each of those slots, \(U=\sum_i T_i\), \(\tau=\operatorname{tr}U/3\). Then \(\|U-\tau I\|\le6e_1\).
* Array 2 records \(\operatorname{tr}H\) with coefficients \(2,-1,-1\) according as the marked label is the assigned slot or one of the other two. Move that mark to 0 and keep the exclusion fixed. After adding scalar zero identities there are two permutations fixing 0 and 3. Their sum gives \(3(\operatorname{tr}T_i-\tau)\) for each mark i. Consequently \(|\operatorname{tr}T_i-\tau|\le2e_2/3\).

For each fixed exclusion use
\[
 h=2e_1+2e_2/9,\qquad
 T'_i=T_i+(\tau-\operatorname{tr}T_i)I/3-(U-\tau I)/3+hI .
\]
The increments lie between zero and \(2hI\). The new effects have common trace \(\tau+3h\) and sum to this trace times I. Their losses are nonnegative in total by Section 3. Each increment increases loss by at most \(2h s_i\). In each unordered quartet a label belongs to three choices of the assigned triple. Thus the cost of correction is at most \(6h\sum_i s_i\) before weighting, precisely h times the ordered sum of \(s_0\).

For each fixed first slot, the sum of products over the remaining three ordered distinct slots is at most \(8\cdot7\cdot6(9/8)^3\). Indeed the other eight weights have total at most 9, and averaging a pair at fixed sum cannot decrease their third elementary symmetric polynomial. Since \(\sum u_i s_i=9M\), the corrected ordinary quartet tests \(L_4\ge0\) satisfy
\[
 D_4=9\cdot8\cdot7\cdot6(9/8)^3(e_0+h),\qquad
 Y+L_4+L_{\rm off}\le D_4 M .
 \tag{8}
\]
Adding (7) and (8) cancels Y. By (6),
\[
 84\delta M\le 84\delta M+L_3+L_4+L_{\rm pair}\le (D_3+D_4)M .
\]
The exact inequality at the beginning contradicts this because \(M>0\). Therefore no strict separator exists. This proves the theorem.

The same simulation is possible at every smaller nonnegative visibility by mixing with the input-independent measurement that assigns label i with probability \(\operatorname{tr}(E_i)/3\).

## Checks and reproducibility

The [optional controls](audit.py) reject incorrect pivots, a singular matrix, an indefinite matrix, a bad tag and a transfer eliminating the cost slot. Removing the conditional squares from this specific file makes the net negative. Restoring them in a different summation order gives the same positive fraction. See the [control log](audit750.log). See also the [separate replay and numerical history](Search.md).
