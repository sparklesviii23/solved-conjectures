# Four-contact tests give unrestricted 59/80 for qutrits

**Theorem, exact and computer-assisted.** Every finite measurement \((E_i)\) on complex three-space admits a projective simulation of
\[
 V E_i+(1-V)\operatorname{tr}(E_i)I/3,\qquad V=59/80=0.7375.
\]
The simulation is a convex mixture of labelled orthonormal bases. Labels may repeat. The statement covers arbitrary weights, ranks, phases and numbers of outcomes. It improves [147/200](../qutrit-weight-four/Result.md). The target 3/4 remains open.

The extra step is a joint test on four contacts. It can allocate separate basis measurements to any of the four triples and charge the losses to one common set of costs. A weighted sum over one contact converts selected terms back to three-contact polynomials. This allows the four-contact tests to contribute even in configurations where no test on a single triple has a nonnegative score.

## Exact replay

Keep the sibling experiments in place. From this directory use Python 3.13 or a compatible interpreter with the standard library only.

~~~sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/verifyq.py" "$D/q7375.gz"
python3 -IS "$D/auditq.py" "$D/q7375.gz"
python3 -IS "$D/verifyq.py" "$D/q737.gz"
python3 -IS "$D/auditq.py" "$D/q737.gz"
~~~

The [59/80 integers](q7375.gz) give [exact net](replay7375.log)
\[
 \frac{1292483121171991863}{48548803983053946880}>0.0266 .
\]
An [earlier certificate](q737.gz) for \(737/1000\) gives [net](replay737.log) \(398119878666020268351/1949833458670056243200>0.204\). All margins are in certificate units. The [main audit](audit7375.log) and [earlier audit](audit737.log) independently evaluate adjugates, normals, orbit factors and every contracted entry over Gaussian rationals, test the triple identity on two frames, and reject six mutations apiece. [Search notes](Search.md) include a failed certificate at the same target. The argument below proves the reduction to integer and rational checks. No proof assistant is required.

## 1. Reduction and triple part

Use the [separation and cancellation argument](../qutrit-three-weights/Result.md) with \(\alpha=(1-V)/3\) and \(R=1/\alpha-2\). For clarity, strict separation from the compact convex hull of labelled bases, followed by optimization over the input POVM, gives dual slacks \(A_i\succeq 0\) and an optimizing input supported in their kernels. Split the input spectrally and take a vertex of the identity resolution on these rays. The real dimension of Hermitian three-by-three matrices gives at most nine positive coefficients. Write the resulting rank-one projectors as \(P_i=v_iv_i^*\), with unit columns, and write \(u_i\) for three times the coefficients resolving I. Thus
\[
 \sum_i u_i=9,\quad \sum_i u_iP_i=3I,\quad 0\le u_i\le3,
 \quad A_iP_i=0,\quad s_i=\operatorname{tr}A_i,\quad M=\sum_i u_i s_i/9 .
\]
Use copies of existing contacts with zero weight to fill nine slots. The inverse depolarization in the separation argument implies that every labelled basis has strictly positive loss
\[
 \sum_b [\operatorname{tr}(A_{j_b}R_b)-\alpha s_{j_b}] .
\]
A constant assignment excludes a zero cost, and assigning \(P_j\) to j and its complementary plane to i gives \(s_j\le R s_i\). Hence \(M>0\).

Use [the quartic triple test](../qutrit-weight-four/Result.md) with no trace interval, degree parameters 12, 8, 6, and side degree 6. Its 290 coefficients give a target F whose sum on the 84 unordered triples is \(84\delta M\). Its nonnegative losses and slacks, after the corrections there, sum to \(L_3\). We will add a polynomial of signed terms to the triple target, so the usual error calculation will give
\[
 84\delta M+L_3-Y\le D_3 M . \tag{1}
\]
Here \(Y\) is the four-contact sum in Section 3. The [checker](verifyq.py) inserts its negative triple expression before calculating the ten monomial charges \(D_3\). In particular the ternary correction for the triple part is unchanged.

## 2. Four-contact tests

Use ordered tuples of four **distinct slots** and the weight \(u_0u_1u_2u_3\), where 0 through 3 are temporary local names. Write \(G_{ab}=v_a^*v_b\). For a list x of integers \(4i+j\) put \(g_x=\prod_{4i+j\in x}G_{ij}\), omitting loops. A term \((a,b,x)\) denotes the Hermitian part of \(g_xv_a v_b^*\), or of \(g_x I\) when \(a=b=-1\). Every such operator has norm at most one. Reversal of every edge and exchange of a,b give the same Hermitian part. Permuting indices always permutes the column labels too.

Each Gram matrix in [the four-contact construction](four.py) multiplies generators \(g_xv_a\), \(g_x\overline{v_a\times v_b}\), or scalars \(g_x\) with the resulting square times I. The selection in [split.py](split.py) takes linear combinations with signs. It uses inward minus outward edge counts, adjusted by the column phases, to keep each generator list in one phase class. No completeness of the generator list is assumed. The checker reads the symmetric coefficient matrix, checks strict positive definiteness by integer elimination, and expands every signed generator product. Since the coefficients are real and symmetric, it can use the Hermitian part of each product and double the strictly lower triangle. In the main certificate the generator degree parameter is 4 for T and S, 3 for B and R. The earlier certificate uses 3 throughout.

For ordered lists of columns \(V_J,V_K\), let \(H=V_J^*V_K\). For length two,
\[
 (\det H)I-V_K\operatorname{adj}(H)V_J^*
 =\overline{v_{j_1}\times v_{j_2}}\,(\overline{v_{k_1}\times v_{k_2}})^* .
\]
This follows by expanding both sides in coordinates. For length three the left side vanishes by the adjugate identity, first for nonsingular factors and then by continuity. The full four-by-four Gram determinant also vanishes. The signed zero terms in the file use exactly the latter two identities times scalar monomials. They need no inverses. The normal expansion uses the length-two identity.

For a positive block H the uses are as follows.

* T assigns H to slot 0 in a ternary measurement on slots 0,1,2. Slot 3 is excluded. Its loss is \(\operatorname{tr}(A_0H)-\alpha s_0\operatorname{tr}H\). Corrections to the ternary measurements are given below.
* B assigns the singleton to 1 and the complementary plane to 0 by spectral decomposition. Its loss is \(\operatorname{tr}((A_1-A_0)H)+[(1-2\alpha)s_0-\alpha s_1]\operatorname{tr}H\).
* S contributes \(\operatorname{tr}(A_0H)\).
* R contributes a nonnegative scalar times \(s_0-s_1/R\).

All uses are summed over the 24 orders. The last three have nonnegative loss or slack under strict separation. For T the positive effects are summed by their assigned labels for each choice of the excluded label.

## 3. Transferring a signed term to triples

A cost term is written with cost in slot 0. Contract its operator with \(A_0\), treating I as \(s_0\). Remove terms with either outer-product endpoint 0 by support. Add the directed edge \(b\to a\) to count occurrences of a nonscalar term. For each vertex, the incoming and outgoing counts match. A surviving term can be transferred if a noncost slot z has count zero or one. The checker verifies this condition for every transfer. Denote the signed sum of these terms, including weights and all orders, by Y.

For each fixed ordering of the other three slots, a missing z of count zero sums out with factor \(9-\sum_{i\ne z}u_i\), the sum here over the retained slots. At count one the dependence is linear in \(P_z\). Replace it by
\[
 3I-\sum_{i\ne z} u_i P_i .
\]
For the I part two edges through z contract to the direct edge. If one edge is the outer-product edge, replace the corresponding endpoint instead. An isolated \(v_zv_z^*\) becomes I. For each subtracted part replace z by that retained slot, and remove loops. This is [collapse.py](collapse.py). Taking Hermitian parts commutes with the real weighted sum. All six orders of the retained slots are used in (1). Thus the signed sum is identical, and its weight exponents are only permutations of 111 and 211. No independence of the four chosen rays is used.

## 4. Correcting four-contact effects

The [verifier](verifyq.py) accumulates three arrays indexed by monomials. Each array uses one representative under conjugation and the following permutations. The norm \(e_k\) is the sum of absolute coefficients in array k, divided by the common scale. Representative coefficients are **sums**, with no division by a stabilizer. This is valid because each use below takes a sum over the full permutation group indicated.

* Array 0 records the raw cost contributions, signed transfers and cost identities, after moving the cost to slot 0. Permutations fix slot 0. Summing over all 24 orders gives the original weighted cost sum. Terms are bounded by \(s_0\).
* Array 1 records \(H-I\operatorname{tr}H/3\) from T and operator zero identities, under permutations fixing slot 3. For a fixed excluded label let \(T_i\) be the raw effects on the other three slots, \(U=\sum_i T_i\), \(\tau=\operatorname{tr}U/3\). The six orders give \(\|U-\tau I\|\le6e_1\).
* Array 2 records \(\operatorname{tr}H\) with coefficients \(2,-1,-1\), moving the respective slot to position 0, together with scalar zero identities. Permutations fix 0 and 3. The two orders sum to \(2\operatorname{tr}T_i-\sum_{j\ne i}\operatorname{tr}T_j=3(\operatorname{tr}T_i-\tau)\) on the three assigned slots. Thus \(|\operatorname{tr}T_i-\tau|\le2e_2/3\).

For each fixed exclusion use
\[
 h=2e_1+2e_2/9,\qquad
 T'_i=T_i+(\tau-\operatorname{tr}T_i)I/3-(U-\tau I)/3+h I .
\]
The increments lie between zero and \(2hI\). The effects now have a common trace and sum to this trace times I. After normalization they are mixtures of labelled bases by the [three-effect argument](../qutrit-three-weights/Result.md). Indeed an extreme triple of trace-one effects must have a rank-one effect, since otherwise the supported traceless variations have total dimension at least nine and only eight sum constraints. A rank-one effect is a projector, leaving complementary effects on a plane that diagonalize together. Zero total trace is trivial.

Each increment increases the loss by at most \(2h s_i\). In an unordered quartet each label occurs in three ternary measurements. Thus this correction costs at most \(6h\sum_i s_i\) per quartet before weighting, exactly h times the ordered sum of \(s_0\). For fixed first label, the sum of products over the ordered remaining three is at most \(8\cdot7\cdot6(9/8)^3\) by the elementary symmetric mean inequality on the other eight weights. It also follows by averaging any unequal pair at fixed sum, which does not decrease the third elementary symmetric polynomial. Since \(\sum u_i s_i=9M\), the corrected four-contact losses and slacks satisfy
\[
 L_4+Y\le D_4 M,\qquad D_4=9\cdot8\cdot7\cdot6(9/8)^3(e_0+h). \tag{2}
\]
Both files use only the three arrays above. In particular there is no separate trace-mean contribution on quartets.

Adding (1) and (2) and using \(L_3,L_4\ge0\) gives \(84\delta\le D_3+D_4\). Exact replay gives the strictly positive net \(84\delta-D_3-D_4\) displayed above. This contradiction proves the theorem.
