# Dual volume sampling and weighted polar bases

The corrected contact criterion uses $A_i\succeq0$, $A_i\psi_i=0$, $s_i=\operatorname{tr}A_i$, and $\sum c_iP_i=I_d$, where $P_i=\psi_i\psi_i^*$, $c_i>0$. We may refine and retain an extreme contact frame of at most $d^2$ lines. Duplicate cost labels in a refinement are returned to their parents. A basis with assigned labels scores $\sum_j[(1-v)s_{i_j}/d-u_j^*A_{i_j}u_j]$. The unitary, all projectors, and label assignments in the constructions below are physical.

| Contact costs | d=3 | d=4 |
|---|---:|---:|
| Isotropic on each kernel complement, arbitrary cost traces and arbitrary frame weights | 0.757 | 0.723 |
| Same, with equal cost traces; ordinary polar and unmodified volume probabilities | 11573/15000 | 14402471/19200000 |
| Sharp infimum for ordinary polar and unmodified volume probabilities, assigned labels, isotropic costs, arbitrary cost traces, without a binary fallback | (1+√3)/4 | 2/3 |

The first two rows are certified lower bounds. The cost traces $s_i$ and POVM frame weights $c_i$ are independent quantities. All three rows allow nearly dependent subsets. The proofs work directly on the dual score. The general Hesse conjectures remain open.

## Conditional spectral measure

Sample $S$ with probability $q_S=(\prod_{j\in S}c_j)\det G_S$. Cauchy–Binet gives total one. Inclusion probabilities for i and for a pair i,j are $c_i$ and $c_i c_j(1-x_{ij})$, where $x_{ij}=|\langle\psi_i,\psi_j\rangle|^2$. These follow by differentiating $\det(I+\sum t_i c_i P_i)$ at zero. Only independent subsets are sampled.

Choose positive $w_i$, set $z_i=w_i^2$, and write $B=W G_S W$ for the weighted Gram on S. Conditional on $i\in S$, sample an eigenvalue X of $B/z_i$ according to its spectral measure in coordinate i. For the weighted polar basis $U=T_SW B^{-1/2}$, the i-th diagonal of $WT_S^*U$ is $(\sqrt B)_{ii}$. Consequently the expectation of $\sqrt X$ is the mean *amplitude* on the intended ray. Jensen bounds the conditional mean squared fidelity below by $(\mathbb E\sqrt X)^2$.

The moments for each i obey

    E X = 1,
    E X² = 1 + U_i,     U_i = Σ_{j≠i} c_j (z_j/z_i) x_ij(1−x_ij),
    E (1/X) ≤ 1 + V_i,  V_i = (d−1)(1−c_i).

For the last bound the weight factors cancel from the diagonal of the inverse. The cofactor formula leaves the sum of the $d−1$-ray volumes from the labels excluding i. Including the terms whose completion by i is singular gives an upper bound. The enlarged sum is the elementary symmetric function of order d−1 of $I-c_iP_i$, equal to $d-(d-1)c_i$.

**Scalar interpolation lemma.** If $X>0$ has these three moment bounds with $U,V>0$ as upper bounds, then

    (E √X)² ≥ 1 / [1 + (1/√U + 1/√V)⁻²].

For a proof, take two positive nodes $l<1<h$ whose product is $p=U/V$ and sum is $1+U+p$. The two-point law of mean one at these nodes realizes both bounding moments exactly, by its quadratic equation. The cubic Hermite interpolant to $x^{3/2}$ with double nodes l,h lies below that function on $x>0$, since its fourth derivative is strictly positive. Its cubic coefficient is negative by the third divided-difference formula. Its constant is nonpositive by taking $x\downarrow0$. Divide by x. The resulting lower approximant involves $X^2,X,1,1/X$, with nonpositive coefficients on the two upper-bounded moments. Its expectation is therefore at least its expectation for the two-point law. On that law $\sqrt X=(X+\sqrt p)/(\sqrt l+\sqrt h)$, giving the displayed bound. There is also an exact polynomial check of the Hermite sign. With square-root nodes a,b, write s=a+b and p=ab. The error after substituting $x=y^2$, multiplied by $2s^3$, is $(y-a)^2(y-b)^2(y^2+2sy+p)$. Its only odd term is $2s^3y^3$. If $U=0$ or $V=0$, the law is concentrated at one. No bounded condition number of the sampled matrices is assumed.

## Positive weights for every contact frame

For desired visibility v set $k=[1+(d-1)v]/d$, $T=\sqrt{k/(1-k)}$. The lemma gives squared fidelity at least k for *each label* whenever $1/\sqrt{U_i}+1/\sqrt{V_i}≥T$. Use the following data.

| d | v | a | b |
|---|---:|---:|---:|
| 3 | 757/1000 | 715/1000 | −56/1000 |
| 4 | 723/1000 | 765/1000 | −21/1000 |

Take $g=(1-a-db)/(d^2-1)$, $\eta=10^{-5}$, and

    H(c)=1−(a+b)c,
    z(c)=η + H(c) [T−1/√((d−1)(1−c))]₊²,    w_i=√z(c_i).

At $c=1$ take the bracket to be zero. The exact certificate proves the following scalar inequality on the entire unit square:

    c z(c) x(1−x) ≤ a c x + b c + g.

Indeed at fixed c the maximum left side minus $acx$ is $c[z(c)-a]_+^2/[4z(c)]$. The weight function is decreasing and the last factor is increasing in z. The verifier bisects [0,1] in c, bounding z at the lower endpoint and both the leading c and the negative bc term at the upper endpoint, with outward rational square roots. All leaves pass.

Sum the inequality over j≠i using $c=c_j,x=x_{ij}$, $\sum_{j≠i}c_j x_{ij}=1-c_i$, $\sum_{j≠i}c_j=d-c_i$, and $n≤d^2$. Since $g>0$, this gives $z_iU_i≤H(c_i)$. The definition of z now gives the required reciprocal-square-root inequality. For $A_i=s_i(I-P_i)/(d-1)$ the expected cost from label i is at most $c_i s_i(1-k)/(d-1)=c_i s_i(1-v)/d$. Thus every label individually pays its expected dual cost, for every choice of nonnegative radii. Some independent subset's basis achieves the inequality deterministically.

For general costs let $r=(d-1)\sum c_i\|A_i\|/\sum c_i s_i$, omitting the trivial all-zero case. Kernel contact implies $A_i≤\|A_i\|(I-P_i)$. The identical proof gives **$v≥1-r(1-v_{\rm iso})$** as a certified test visibility. For example it clears 0.75 in d=3 for $r≤250/243$, and 0.65 in d=4 for $r≤350/277$. For unrestricted anisotropy, $r≤d-1$; the estimates from this inequality alone drop to 0.514 and 0.169. These are sufficient guarantees, not upper bounds on the selection method. The prior unrestricted bounds are stronger.

Large disparities of radii can independently help. The exact optimum in pattern $d−1,1$, repeating a and using b once, is
$(1-v)[(d-1)s_a+s_b]/d-s_a-\lambda_{\min}(A_b-A_a)$.
Taking the single column on the contact ray of b gives a sufficient test when $s_b/s_a≥d/(1-v)-(d-1)$. A zero-cost label already passes by assigning the whole basis that label. For $2,2$ in dimension four use the sum of the two least eigenvalues of the difference in place of the single eigenvalue, with two copies of each trace. These formulas preserve anisotropy.

There is a separate certificate for fully anisotropic costs on a well-conditioned subset, even if other candidate subsets are arbitrarily close to collinear. Suppose a single d-subset has $\lambda_{min}(\sum_{j\in S}c_jP_j)≥1-\epsilon>0$. Choose $w_j=\sqrt{c_j}$ there. The square root X of its weighted Gram has spectrum in [a,1], $a=\sqrt{1-\epsilon}$. Its intended squared overlap is $X_{ii}^2/(X^2)_{ii}$. From $X^2≤(1+a)X-aI$, minimizing the resulting scalar ratio gives overlap at least $4a/(1+a)^2$. Consequently all label payoffs are nonnegative for arbitrary PSD costs when $\epsilon≤4\sqrt{(1-v)/d}/(1+\sqrt{(1-v)/d})^2$. The omitted frame's operator norm gives this ε directly; its total trace is a sufficient upper bound. For finite condition numbers the same argument uses the ratio of the smallest to largest singular value of any diagonally weighted ray matrix. This is an adaptive choice of S, with no probability penalty from rare subsets.

## What goes wrong with unweighted polar when radii vary

For $z=1$, $U_i≤(d-1)/d$, by $\sum c_j x_{ij}^2≥1/d$ and $\sum c_jx_{ij}=1$; also $V_i≤d-1$. The lemma gives squared fidelity at least $(1+1/\sqrt d)/2$, equivalently visibility $(d-2+\sqrt d)/(2(d-1))$ for all isotropic costs. This lower bound is the exact infimum for the canonical assigned-label expectation.

To see sharpness, let $p=(1,\ldots,1)/\sqrt d$. Use the d frame columns $(I-\epsilon pp^*)^{1/2} e_j$ and the extra column $\sqrt\epsilon p$, $0<\epsilon<1$. These are exactly tight. Their rank-one effects are independent: apply the inverse whitening congruence to reduce the first d to coordinate effects, while the last retains nonzero off-diagonals. Choose isotropic cost trace one on the rare label and $\epsilon^2$ on all others. Conditional on selecting the rare label, permutation symmetry makes the omitted coordinate uniform. As $\epsilon\downarrow0$ the selected normalized Gram has a two-dimensional sector with diagonal 1 and off-diagonal $\sqrt{1-1/d}$, coupling the rare column to the equal superposition of the retained coordinates. All other directions have eigenvalue one. The limiting squared overlap of the rare polar column is exactly $(1+1/\sqrt d)/2$. Its score has weight of order ε versus order ε² from the ordinary labels. This proves the stated infimum even using positive traces. The binary fallback succeeds in this limit. The example certifies the cost of fixing the weights, without imposing a ceiling on the weighted hybrid.

An anisotropic variant takes $p=(e_1+e_2)/\sqrt2$, with the same exact tightening and rare trace. Given inclusion of p the omitted coordinate must be 1 or 2. The rare polar displacement is entirely in their plane. Choosing the trace-one rare cost along $(e_1-e_2)/\sqrt2$ yields limiting cost $(1-1/\sqrt2)/2$; choosing it along $e_3$ yields zero. For strictly positive spectra on the complement one can take limits of these costs. Complement-axis averaging changes the actual expectation in opposite directions in these two examples. One may rotate a candidate basis and evaluate it against the original costs, but rotating the individual costs changes the problem. More generally, phase changes of the input columns simply rephase their polar columns and leave all measured projectors fixed.

## Stronger canonical bounds when cost traces coincide

Let $D=\det G$, $e_j=e_j(G)$, and $f=(\operatorname{tr}\sqrt G)^2/d$. For each independent S the sum of intended squared fidelities is at least f by Cauchy–Schwarz on the diagonal of $\sqrt G$. The verifier proves the homogeneous spectral inequality

    D f ≥ a D + b e_(d−1) + k e_(d−2) − C

with the following rational rows divided by one million.

| d | a | b | k | C |
|---|---:|---:|---:|---:|
| 3 | 2787600 | 51600 | 0 | 194700 |
| 4 | 3444600 | 10150 | 15940 | 122390 |

It holds even on singular tuples. To check it, write the eigenvalues as $d x_i^2/R$, $R=\sum x_i^2$, and multiply by $R^{d+1}$. The result is a polynomial of degree $2(d+1)$. Order the nonnegative singular values and divide by the largest. The others are products of successive ratios in [0,1]. The checker converts monomial coefficients to tensor Bernstein coefficients using integers, then bisects with downward rounding until all lower controls are nonnegative. This is a minorant of the polar score, independent of the earlier polynomial POVM simulator.

Sum the inequality with weights $\prod_{i\in S} c_i$ over distinct unordered subsets, including singular ones. Write $p_j=\sum_i c_i^j$ and pad by zero to $d^2$ entries. The determinant sums to one. In d=3 the sum of $e_2$ is $9-2p_2$, since the pair minors sum to 3 and their weighted incidence at i to $2c_i$. The constant sums to $e_3(c)=(27-9p_2+2p_3)/6$. At equal weights the two sums are 7 and 28/9. For arbitrary weights $p_3-1/3=\sum(c_i-1/3)^2(c_i+2/3)≤(5/3)(p_2-1)$; thus the constant sum drops by at least $17(p_2-1)/18$. The signs in the certificate show that the resulting lower expression is minimized at the equal weights.

In d=4 the sum of $e_3$ is $16-3p_2$ by triple incidence. The sum of $e_2$ is $48-15p_2+3p_3+B$, where $B=e_2(\sum_i c_i^2P_i)≥3/8$. To derive it, expand the allowed residual pair weights as $e_2(c)-4(c_i+c_j)+c_i^2+c_j^2+c_ic_j$ and sum with the pair volumes. To bound B, let V have columns $\sqrt{c_i}\psi_i$. For positive diagonal $C_0=\mathrm{diag}(c_i)$, $(VC_0V^*)^{-1}≤VC_0^{-1}V^*$ follows by compressing the positive block matrix with diagonal $C_0,C_0^{-1}$ and off-diagonal I, then taking the Schur complement. Its right side has trace $n≤16$. Thus the harmonic mean eigenvalue of $\sum c_i^2P_i$ is at least 1/4. The quadratic elementary symmetric mean dominates the harmonic mean by AM–GM, giving B≥3/8. The sum of the constant is $e_4(c)=(256-96p_2+3p_2^2+32p_3-6p_4)/24$.

At equal weight the three sums in d=4 are 13, 273/8 and 455/64. For any other weights, express the change in the lower expression as a sum weighted by $(c_i-1/4)^2$. Use $p_2+1≤5$, $B≥3/8$, the cubic remainder $x+1/2$ and quartic remainder $x^2+x/2+3/16$ after subtracting the tangent at 1/4. The coefficient is bounded below by

    C[4−5/8−4(x+1/2)/3+(x²+x/2+3/16)/4] −3b−15k+3k(x+1/2).

The verifier checks this is decreasing on [0,1] and strictly positive at one. This proves the lower bound uniformly over frame weights. Convert the expected sum of squared fidelities L to visibility $(L-1)/(d-1)$ for equal-trace isotropic costs to obtain the second row of the results table.

## Exact Hesse and non-Hesse benchmarks

**Qutrit Hesse.** Take the nine translates of $(0,1,-1)/\sqrt2$, with $c_i=1/3$ and $A_i=I-P_i$. Exactly 12 triples have zero determinant and all 72 others have $D=3/8$; the checker enumerates these numbers without floating point. In every nonzero triple $G$ and $G^2$ have constant diagonal from the SIC overlaps. Therefore so does $\sqrt G$, by polynomial functional calculus. The polar sum of squared overlaps is exactly $R=(\operatorname{tr}\sqrt G)^2/3$, and the dual score is $R-1-2v$. If $y=\operatorname{tr}\sqrt G$, then $(y^2-3)^2/4=9/4+2y\sqrt D$ from the elementary symmetric functions. The positive root gives $R=1+2t_3$; the verifier checks the cubic reduction and isolates the trigonometric root. Hence every supported triple and the volume average have exactly zero gap at $t_3$.

**A non-Hesse SIC.** Change the sign in the fiducial to $(0,1,1)/\sqrt2$ with the same costs. The counts at determinants $0,1/8,3/8,1/2$ are $3,18,54,9$. Write $r(D)=y(D)^2/3$ for the physical root above. The exact threshold of the canonical expectation on this tuple is

    [ (3/4)r(3/8) + (1/12)r(1/8) + (1/6)(8/3) − 1 ] / 2 = 0.790182112788… .

Even individually optimizing the basis at each selected triple cannot raise that expectation: with ray matrix T the positive matrix $(\operatorname{tr}\sqrt G/3)\sqrt{TT^*}$ dominates each selected projector by the rank-one inverse criterion and constant diagonal. Its trace attains exactly r(D). Every $2,1$ strategy has threshold at most √3/4. Here $s_i,c_i$ coincide, so all weights of the form $w(s_i,c_i)$ also coincide. Optimizing the sampling law does help: concentrating on determinant 1/2 gives 5/6 on this witness, or takes a limit of strictly positive laws.

**Five-outcome qutrit obstruction valid for any sampling and positive weights.** In a qubit plane Q take tetrahedral rays $P_i$, weights 1/2, and adjoin a sharp separate flag F. The qubit Bloch vectors can be chosen as the four sign triples of product +1 divided by √3. Set $h=\sqrt{2/3}$, $v_0=(1+h)/(4-2h)$, $q=(1-v_0)/3$, $y=v_0(1-h)+q(1-2h)$. The exact contact tuple is

    A_i = v₀(Q−P_i) + q(2h−1)F,     A_f = yQ.

These are the slacks of $W_i=P_i-hQ,W_f=0$ with optimal noisy dual $yQ$. Each prescribed input effect annihilates its slack. Every independent triple includes the flag, so every diagonally weighted polar preserves the plane and flag. On the plane, two distinct useful labels score at most $1+h-2h=1-h$ for W by the binary spectrum, achieved by the unweighted two-ray polar. One useful column scores at most $1-h$, repeated useful labels at most $1-2h$, and the flag line scores zero. Arbitrary reassignment still obeys the bound. For any two labels the full $2,1$ optimization diagonalizes a block-diagonal witness difference, so the optimum also has a block-preserving realization. The target W score is $2(v_0+q)-2h(1-q)=1-h$. Thus the best hybrid score in the contact gauge is exactly zero at $v_0=0.76742346141747\ldots$ and strictly negative above it (all traces are positive). This is an exact ceiling on this tuple for *every* choice of probabilities or positive diagonal weights, even with all binary bases. It bounds the global worst case from above. We have not proved that this tuple minimizes the hybrid over all contact frames. A general tilted ternary basis can do better; the prior exact POVM threshold of this input is 0.79845220447136… .

**Sharpness across the entire orthogonally flagged qubit stratum.** On every rank-one qubit POVM plus a sharp qutrit flag, the hybrid of freely weighted polars per independent triple and exact binary patterns always reaches this same $v_0$, for *arbitrary* contact costs, including cross-block entries. Thus the tetrahedral tuple above is an exact worst case over this whole stratum.

Use a qubit simulator at $w=\sqrt{2/3}$. This qubit bound follows from the spectral ball argument: normalize the two-label ONB roof to one. The Bloch-space balls have pairwise center separations at most the sum of their radii. At their minimum common dilation, up to four active unit directions have zero in their convex hull by stationarity. Two have inner product at most −1/3 by squaring that convex combination. Their center distance is at least the dilation times $\sqrt{2/3}$ times their summed radii. Hence shrinking all centers by $w$ suffices for intersection, which is the trace-one Helstrom dual condition. Zero radii follow by compactness.

With probability $2q$, draw a qubit label i with probability $c_i/2$, test its line in the plane, and assign both other qutrit columns to the flag. Otherwise use the qubit $D_w(E)$ simulator on the plane. On the spare flag line, with probability $2q/(1-2q)$ copy the label of a uniformly random plane column; otherwise report flag. This is a valid probability. The useful top signal is $q+(1-2q)w=v_0$, the white coefficient is $(1-2q)(1-w)/2=q$, and each useful bottom probability is $qc_i$ since its simulated qubit trace is $c_i$. This reproduces the labeled noisy input.

Resolve the stochastic rules into deterministic assignments. Every strategy is binary or deterministic except for two distinct useful plane labels i,j and the flag on F. For this latter strategy each useful cost restricted to the plane is a nonnegative scalar times $Q-P_i$ or $Q-P_j$, regardless of its couplings to F. The plane optimum therefore maximizes a positively weighted sum of two squared ray overlaps. It is attained by a diagonal-weighted two-column polar: maximize the square root of that sum as a weighted linear sum of amplitudes over nonnegative unit Euclidean coefficients, rephase the columns, and apply the polar trace maximum. Both optimal weights are positive for distinct nonparallel rays with positive coefficients (zero intended overlap on one qubit column would leave only a strictly suboptimal single weighted overlap; aligning the other ray already gives that single optimum plus a positive contribution). Orthogonal rays give their own basis. If the plane coefficient of any useful label vanishes, giving the entire plane to that label and the flag line to the flag already has zero cost. Extremal frames discard duplicate rays. Hence every component score can be matched or exceeded by the specified hybrid. Its maximum is at least the zero contact score of the simulated input. This is a score proof; it does not require the different substituted polar bases to reproduce that input as a tuple.

**Flagged Hesse.** Use the nine qutrit Hesse rays and flag F, and write $Q=I-F$. In the exact threshold notation $h,m,e$ are the decreasing positive singular values of a noncoplanar triple, $u=(h+m)/(3-e)$, $t=(4u^2-1)/3$, $b=-17/25$. The fixed witness is $W_i=P_i+bI+eF, W_f=0$. Put $c=(1-t)(1+4b+e)/4, y=t(1+b)+c$. The contact costs and threshold score are

    A_i = t(Q−P_i) − [t(b+e)+c]F,    A_f=yQ,
    K = 3b+e+(3−e)u²,      s = tr A_i,   s_f = 3y.

All supported quadruples are a noncoplanar triple plus F. Their Gram splits into a 3-by-3 block and a scalar. Multiplying the flag column by *any positive weight* leaves its polar column exactly on F, even when the other three weights vary. The best W score for an independent SIC triple and a flag on the flag line is $B=3b+(h+m+e)^2/3<K$, by the qutrit polar roof. If the flag column has a SIC label and a qutrit column has the flag label, the same label pattern scores at most $3b+e+1+\sqrt3/2<B$.

For the fixed costs above, the resulting exact visibility ceiling, including optimized $2,1,1$, $2,2$, $3,1$ and deterministic fallbacks, is

    v_polar = t − 4t(K−B)/(3s+s_f) = 0.78076729060544… .

Indeed any strategy with label counts r has dual score $t(\langle W,M\rangle-K)+(t-v)\sum r_i s_i/4$. At the displayed root all non-active label-pattern classes have strictly negative upper scores, even with unrestricted bases: the verifier replays the 715-multiset finite ceiling certificate and checks this stronger comparison at the new root for every one of the other 14 classes. The unweighted polar attains zero. This covers arbitrary relabeling and any sampling law on weighted polars.

An actual singular-plane rotation changes the conclusion. In a triple SVD $L\operatorname{diag}(h,m,e)R^*$, take qutrit block $L\operatorname{diag}(1,1,l)R^*$; complete its third singular direction with the flag to a two-dimensional rotation. Its W score is $3b+e(1-l^2)+(h+m+el)^2/3$. The concave quadratic is maximized at $l=u<1$ and equals K. This gives zero at t on every supported quadruple, as requested for the independently tilted extension. Optimizing a diagonal flag weight cannot implement this rotation.

## Spectral balls and the outstanding global test

In the normalized one-sided-ball notation $H_i≤C R_i I$ with $\operatorname{tr}H_i=0$, put $A_i=C R_i I-H_i$. Optimal ball contact gives the tight kernel frame and $s_i=d C R_i$. The score proved nonnegative is exactly $\sum_j(\langle u_j,H_{i_j}u_j\rangle-v C R_{i_j})$. The ONB roof bounds its first sum by $\sum_j R_{i_j}$, so $C≤1/v$ in the nondegenerate case; if a radius is zero, its shifted traceless matrix is zero. Using it on all columns except one then gives $H_i≤R_i I$ for every i from the ONB roof, so $C≤1$ suffices. Thus in d=3 the direct spectral argument proves $C≤1000/757$ for isotropic $H_i=C R_i(3P_i-I)/2$, with *unequal* radii. With general anisotropy it proves the weighted eigenvalue condition above. Its fully unrestricted qutrit guarantee 0.514 is weaker than the previously certified universal 0.662175177… . A concentrated rank-one cost can put all its weight along the polar column's error direction; controlling fidelity alone cannot distinguish this from tangential errors in the other direction.

There is an exact fixed-frame way to express what is missing. Define $K_i=\mathbb E[(I-P_i)u_i u_i^*(I-P_i)\mid i\in S]$. A rule with fixed sampling and weights $independent of the costs$ passes **all** PSD costs on these contact kernels if and only if $K_i≤(1-v)I_{P_i^\perp}/d$ for every i: pairing with each PSD cost is sufficient, and concentrating the cost on a top eigenvector is necessary. The weighted proof here bounds $\operatorname{tr}K_i$, which suffices for the isotropic test. Cost-specific weights, select-and-relabel rules, and optimized pattern fallbacks can bypass this matrix inequality. Their full worst case remains unidentified.

For three distinct assigned labels in d=3 the unrestricted basis optimization is equivalently the minimum of $\sum\operatorname{tr}A_i X_i$ over positive effects with unit traces and sum I: every extreme such triple is a mixture of bases, by the support-dimension argument of the preceding milestones. If unrestricted bases and arbitrary sampling are both allowed, maximizing over sampling just takes the best triple. For full-spark contact rays this, the exact binary optimum, and deterministic strategies exhaust the original projective roof. Thus this last optimization is as strong as the original master test on generic tuples. The weighted-polar ceilings above cannot upper-bound it. Neither global conjecture has been proved or disproved.
