# Analytic results for the Gibbs and power-law strategies

## Gibbs contact scores

Write \(q_i=c_i/d\). Use the product reference measure in which \(U\) is Haar and the column labels \(I_1,\ldots,I_d\) are independent with law \(w\). Define

\[
S_v=\sum_{r=1}^d\bigl(t s_{I_r}-u_r^*A_{I_r}u_r\bigr),\qquad t=(1-v)/d.
\]

Then \(Z_v(\beta)=\mathbb E e^{\beta S_v}\). Its logarithmic derivative is the score expectation under the tilted joint law, and the second derivative is its variance. The stated Gibbs distribution and independent softmax labels conditional on \(U\) are the marginal and conditional laws of this tilt. Convexity gives \(\phi'(\beta)\ge\phi(\beta)/\beta\). Splitting a label with identical \(A_i\) preserves the partition function when its new weights sum to the original weight.

The event that all columns receive the same label has score \(-v s_i\), independently of the basis. Consequently, at any positive \(v\) for which the maximum score is exactly zero, \(Z_v(\beta)<1\) and \(\phi'(\beta)<0\) at every finite \(\beta>0\). This holds even for weights on the closed simplex, since some label has positive weight. At fixed finite temperature, compactness of that simplex gives a strict gap from the zero-temperature threshold even under weight optimization. For fixed positive weights the limiting tilted law concentrates in every neighborhood of the maximizing set, by continuity, compactness, and positive Haar measure of every open ball.

### A uniform finite temperature below an established floor

Suppose \(v_0>0\) is a contact floor in dimension \(d\ge2\), meaning that every admissible tuple has some projective labeling with score \(S_{v_0}\ge0\). Fix \(0\le v<v_0\le1\). Set

\[
\alpha=\frac{t}{2(d-1)},\quad \tau=d\alpha,\quad
\mu=\min\left(\frac{t}{4},\frac{v_0-v}{d}\right),\quad \delta=\frac{\mu}{4}.
\]

There is a labeling and basis \(U_0\) with selected trace sum \(T\ge\tau\) and \(S_v(U_0)\ge\mu T\). If \(\min_i s_i\ge\alpha\), take an optimizer for \(v_0\) and use \(S_v-S_{v_0}=(v_0-v)T/d\). Otherwise, choose a label of trace \(s_h\ge1\), which exists since \(\sum_i q_i s_i=1\). Align one column to its contact ray and assign all remaining columns the minimum-trace label. Then \(S_v\ge t s_h-(d-1)\alpha\ge t s_h/2\), and \(1\le T\le s_h+t/2\le2s_h\).

For a fixed labeling, \(|S_v(U)-S_v(U_0)|\le2T\|U-U_0\|_F\) since \(\|A_i\|\le s_i\). An ambient packing argument gives Haar mass at least \((1+2d/\delta)^{-2d^2}\) to the closed radius-\(\delta\) Frobenius ball about \(U_0\). Indeed, a maximal \(\delta\)-separated subset of \(U(d)\) covers it by \(\delta\)-balls. Its disjoint ambient radius-\(\delta/2\) balls lie in the ball of radius \(\sqrt d+\delta/2\) in \(\mathbb R^{2d^2}\), and all covering balls have equal Haar mass. Give half the total weight uniformly to the distinct selected labels and the other half to \(q\). The selected labeling has probability at least \((2d)^{-d}\), so

\[
Z_v(\beta)\ \ge\ (2d)^{-d}(1+2d/\delta)^{-2d^2} e^{\beta\mu\tau/2}.
\]

For a rational choice of \(\beta\), take any \(\beta\ge 2(dm+2d^2 n)/(\mu\tau)\) with integers \(2^m\ge 2d\) and \(2^n\ge1+2d/\delta\), using \(e>2\). Hence the supremum of unrestricted Gibbs floors with adaptive weights and one uniform finite temperature equals the zero-temperature contact floor. The bound requires a proved contact floor as input and gives no increase over that input. A self-contained choice is \(v_0=1/(d+1)\): on a Haar basis, independently label each column with probabilities \(c_i\lvert\langle \psi_i,u_r\rangle\rvert^2\). Completeness makes these probabilities sum to one, and the second spherical moment together with \(A_iP_i=0\) gives zero mean score at \(v_0\).

### Haar terms and the fixed Taylor truncation

For equal labels the Haar factor is \(e^{-\beta s_i}\). For \(d-1\) copies of \(A\) and a single \(B\), write \(\lambda_j\) for the eigenvalues of \(A-B\). For distinct eigenvalues the factor is

\[
e^{-\beta\operatorname{tr} A}\,(d-1)!\,\beta^{1-d}
\sum_{j=1}^d\frac{e^{\beta\lambda_j}}{\prod_{\ell\ne j}(\lambda_j-\lambda_\ell)}.
\]

This is the exponential divided difference from the uniform simplex law of squared coordinates of a Haar column. Repeated eigenvalues use its continuous extension. For \(d=4\) with multiplicities \(2+2\), the analogous reduction uses the Haar rank-two projection and the linear statistic \(\operatorname{tr}[(A-B)Q]\).

The Taylor polynomial of any fixed odd degree is a global lower bound for the exponential, since the integral remainder has even power and positive integrand. There is a limitation with the two prescribed weight laws \(w=q\) and \(w_i=q_i s_i\). On the rare-trace family below, write \(b=w_*\), and \(x\sim\operatorname{Beta}(1,d-1)\). For exactly one occurrence of the rare label, the total score is \(L Y+O(1)\), where \(Y=(x-h)/(d-1)\) and \(h=1-(d-1)t\). For \(v>(d-2)/(2(d-1))\) we have \(h>1/2\). Reflecting the positive side of \(x-h\) about \(h\), the beta density there is at most the density at its reflected point. The unmatched negative side has positive measure. Therefore \(\mathbb E[Y^m]<0\) for every positive odd \(m\).

For fixed \(\beta>0\) and odd top degree \(m\ge3\), the leading term of the integrated Taylor polynomial is \(d b L^m\beta^m\mathbb E[Y^m]/m!\). The terms with multiple rare labels are \(O(b^2 L^m)\), the lower powers are \(O(1+bL^{m-1})\), and \(b\) is \(1/(dL^2)\) or \(1/(dL)\) respectively. The polynomial bound diverges to minus infinity even though \(Z_v(\beta)\) tends to infinity for \(v<1\), as seen by restricting the one-rare-label integral to any fixed positive-score cap. This example concerns fixed truncation and the two prescribed laws. The exact exponential can exploit the same rare label.

## Exact trace invariants on U(3)

For any \(m\), expectation over a uniform unit vector in \(\mathbb C^m\) gives the following identity for arbitrary complex matrices \(C_j\):

\[
\mathcal S_m(C_1,\ldots,C_n)=\mathbb E\prod_{j=1}^n u^*C_ju
=\frac{1}{m(m+1)\cdots(m+n-1)}\sum_{\pi\in S_n}\prod_{(j_1\cdots j_\ell)\in\pi}\operatorname{tr}(C_{j_1}\cdots C_{j_\ell}).
\]

This follows by integrating the rank-one tensor power, which is the projector onto the symmetric tensor subspace divided by its dimension. The following finite formula for \(J(n_1,n_2,n_3;X)\) is an orthogonal-column Haar-Weingarten contraction written in terms of \(\mathcal S_2\) and \(\mathcal S_3\). The variable \(X\) is an optional test observable on the first column.

1. In \(\prod_r(u_r^*B_r u_r)^{n_r}\), replace the last quadratic by \(\operatorname{tr}B_3-u_1^*B_3u_1-u_2^*B_3u_2\). Expand with the multinomial theorem.
2. Given \(u_1\), apply \(\mathcal S_2\) to the second-column factors compressed to \(Q=I-u_1u_1^*\). A cycle gives \(\operatorname{tr}(C_{j_1}Q\cdots C_{j_\ell}Q)\). Expand each \(Q\). With zero selections of \(-u_1u_1^*\) the cycle remains a constant trace. A nonempty selection of \(p\) positions breaks the cycle after those positions into ordered blocks \(D_1,\ldots,D_p\) and gives \((-1)^p\prod_h u_1^*D_hu_1\).
3. Apply \(\mathcal S_3\) to the first-column factors, including all blocks and optional \(X\). Every resulting term is a rational coefficient times a product of ordered matrix traces.

For power \(k=2,3\) take all \(n_r=k\). For primal moments use \(B_r=P_{i_r}\) and weights \(a_i=c_i\). For dual moments use \(B_r=I-\gamma A_{i_r}\) and \(a_i=w_i\). With \(J(\mathbf i;X)\) referring to the corresponding triple of matrices and the common exponents,

\[
D=\sum_{i_1,i_2,i_3}a_{i_1}a_{i_2}a_{i_3}J(\mathbf i;\varnothing),\qquad
\operatorname{tr}(XM_i)=\frac{3a_i\sum_{j,\ell}a_ja_\ell J((i,j,\ell);X)}{D}.
\]

Each output has an integral representation as a nonnegative scalar times a rank-one projector. The sum of outputs is the identity by column permutation symmetry. The scalar denominator is strictly positive for the admissible primal and dual inputs, since their column mixture is positive on a full-measure set. Its degree in the \(B_r\) is \(3k\), with one additional factor of the testing observable in the numerator. Expanding \(B_r=I-\gamma A_{i_r}\) expresses the dual formula solely in ordered trace invariants of the costs. The implementation is in `invariants.py` and requires only a callable supplying these traces.

## The direct primal output can leave the depolarizing line

Take one qutrit flag with \(P_0=|e_1\rangle\langle e_1|\) and \(c_0=1\). In the orthogonal plane, use the six eigenstates of the three Pauli matrices with weight \(1/3\) apiece. Their Bloch vectors are the signed coordinate vectors. They give exact spherical moments through degree three because the first and third moments vanish and the second moment is \(I/3\). For \(k=2,3\) the column mixture is therefore

\[
F_k(x)=x^k+\frac{2}{k+1}(1-x)^k,\qquad x=\lvert\langle e_1,u\rangle\rvert^2 .
\]

The squared coordinates of the flag row are uniform on the simplex. With \((x_1,x_2,x_3)\sim\operatorname{Dirichlet}(1,1,1)\), the flag output has trace \(3\mathbb E[x_1^kF_k(x_2)F_k(x_3)]/\mathbb E\prod_r F_k(x_r)\). The factorial simplex moments give the following exact values.

| \(k\) | Normalizer | Flag trace |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 8837/68040 | 8865/8837 |
| 3 | 11897/369600 | 11949/11897 |
| 4 | 94147/8043750 | 660705/659029 |
| 6 | 1043240833/372623291040 | 1043587475/1043240833 |
| 8 | 446497704043/448523275221450 | 2232538111899/2232488520215 |

For rows above degree three, replace the six planar states by any finite positive cubature reproducing all spherical moments to degree \(k\). It exists by applying finite-dimensional convexity to the vector of all monomials of degree at most \(k\) on the compact Bloch sphere. The degree-one identities enforce completeness. In each displayed case with \(k>1\), the trace differs from \(c_0=1\), so the direct output differs from \(v c_0P_0+(1-v)c_0 I/3\) for every \(v\). A scalar contact score associated with the outputs can still be defined using a cost tuple, and simulating the actual noisy POVM requires additional processing or an additional argument.

The same construction in dimension four uses a flag and a weighted complex projective \(k\)-design in the orthogonal three-space. Then \(F_k(x)=x^k+3(1-x)^k/\binom{k+2}{2}\), with the uniform four-coordinate simplex law. The exact flag traces are as follows.

| \(k\) | Qutrit-sector flag trace in \(d=4\) |
|---:|---:|
| 2 | 19560/19457 |
| 3 | 448743760/444168943 |
| 4 | 387055355/383934479 |
| 6 | 50174517937768672/50085861993874417 |
| 8 | 364004611778010683/363927246758761151 |

Here the same finite convexity argument applies to the degree-\(k\) matrix tensor power of a rank-one projection, whose Haar mean gives the column factor. Its partial traces give the lower moments and therefore completeness. A concrete design through degree three uses squared-coordinate vectors drawn from the permutation orbits of \((1,0,0)\), \((1/2,1/2,0)\), and \((1/3,1/3,1/3)\) with total masses \(3/20,2/5,9/20\). Give each nonzero coordinate an independent phase uniform on \(\{1,i,-1,-i\}\), identifying common phases. The phases remove every unbalanced monomial through bidegree \((3,3)\). The three symmetric amplitude moments \(\mathbb E[x_1^3]=1/10\), \(\mathbb E[x_1^2x_2]=1/30\), and \(\mathbb E[x_1x_2x_3]=1/60\) match the uniform simplex, and \(x_1+x_2+x_3=1\) then gives the lower moments. This yields 31 planar rays with Gaussian-rational projectors and exact positive weights. For degree two one may also use the nine Hesse SIC rays in the three-space. Their pairwise squared overlaps \(1/4\) yield symmetric-tensor frame potential \(9+72/16=81/6\), attaining the trace-square lower bound for the six-dimensional symmetric subspace and making the moment proportional to its projector.

## Contact-score obstructions for the primal rule

A finite weighted full-space complex projective \(k\)-design makes every column factor the constant \(d/\binom{d+k-1}{k}\), so the basis distribution is Haar. A single-column moment and invariance under the stabilizer of \(P_i\) give

\[
M_i=c_i\left(\frac{k}{d+k}P_i+\frac{I}{d+k}\right).
\]

Indeed the output trace is \(c_i\), and its fraction of trace along \(P_i\) is the ratio \(\mathbb E[x^{k+1}]/\mathbb E[x^k]=(k+1)/(d+k)\), where \(x\) is the overlap of a Haar column with that ray. For unit-trace isotropic contact costs this gives precisely the visibility \(k/(d+k)\). Thus this value is an upper bound on the unrestricted worst-case scalar contact score visibility of the direct primal rule as well.

In dimension three a vanishing-coefficient family gives stronger upper bounds for \(k=2,3\). Choose \(\psi_\pm=(e_1\pm e_2)/\sqrt2\). The coordinate-ray effects have coefficients \(1-\varepsilon,1-\varepsilon,1\), and the effects of \(\psi_\pm\) both have coefficient \(\varepsilon\). Give every label except \(\psi_+\) trace \(\varepsilon\) and use isotropic contact costs for them. For \(\psi_+\), choose cost \(s_+ P_{\psi_-}\) with \(s_+=(3-(3-\varepsilon)\varepsilon)/\varepsilon\). The effects sum to identity, the costs annihilate their contact rays, and the coefficient-weighted trace sum is 3.

As \(\varepsilon\to0^+\), only the \(\psi_+\) weighted trace contributes to the score ratio. The other-column factors converge uniformly to \(\sum_{j=1}^3 |\langle e_j,u_r\rangle|^{2k}\). The normalized \(\psi_+\) conditional cost ratio therefore tends to

\[
\frac{\sum_{a,b=1}^3 J(P_{\psi_+},P_{e_a},P_{e_b};P_{\psi_-})}{\sum_{a,b=1}^3 J(P_{\psi_+},P_{e_a},P_{e_b};\varnothing)}.
\]

The exponent on every column in \(J\) is \(k\). In `primal_rare_qutrit_limit`, interchange of columns 2 and 3 and interchange of coordinates 1 and 2 reduce each sum to four weighted terms. Their trace words are cyclic products of exact rational dot products between the unnormalized real vectors, divided by their squared norms. The limiting cost is \(3/14\) at \(k=2\) and \(43591/218958\) at \(k=3\). The corresponding scalar visibility ceilings \(1-3\operatorname{cost}\) are \(5/14\) and \(29395/72986\). These are upper bounds on the worst-case visibility of this particular rule.

A finite rational witness follows from elementary bounds on the same tuple. Write \(F_\varepsilon\) for its column mixture and \(m=3^{1-k}\). The coordinate mixture satisfies \(F_0\ge m\), and \(|F_\varepsilon-F_0|\le\varepsilon\) because the perturbation is the difference of the sums of powered overlaps for two orthonormal pairs. Completeness also gives \(F_\varepsilon\le1\). For \(\varepsilon<m\), the rare conditional cost at \(\varepsilon\) is at least its limiting value times \(((m-\varepsilon)/(m+\varepsilon))^2\), by comparing the two other-column factors pointwise. The rare weighted trace \(s_+\operatorname{tr}M_+\) is at least

\[
B=3[3-(3-\varepsilon)\varepsilon](m-\varepsilon)^2\frac{2}{(k+1)(k+2)},
\]

using the one-column moment and \(D\le1\). The ordinary weighted trace is at most \(3\varepsilon\), because the output effects sum to the identity. Their costs are nonnegative, so the full cost ratio is at least the rare conditional cost times \(B/(B+3\varepsilon)\). Substituting \(\varepsilon=10^{-5}\) gives exact visibility upper bounds below \(1/2\) for both powers, approximately \(0.357336\) and \(0.404571\). `primal_rare_qutrit_finite_upper` implements the rational inequalities.


## The finite-degree dual family has a universal ceiling

### Family and limiting optimum

For \(L>1\), take the standard coordinate rays with an additional copy of the first ray. Give the additional ray coefficient \(L^{-2}\) and trace \(L\). The original first ray has coefficient \(1-L^{-2}\), and the other coordinate rays have coefficient 1. All original rays have trace \(s=(d-L^{-1})/(d-L^{-2})\). For each label use the cost \(A_i=s_i(I-P_i)/(d-1)\). These effects sum to the identity and the weighted trace sum is \(d\), exactly.

Use any weight law, writing \(b\) for the rare-label weight, and any \(\gamma\) allowed by the rule. Then \(\eta=\gamma L/(d-1)\in(0,1]\). The rare-label factor is \(f(x)=(1-\eta+\eta x)^k\), where \(x\) is the squared first coordinate of a column. The ordinary factors lie in \([a,1]\) for \(a=(1-s/L)^k\). For the moment, replace every ordinary factor by 1 and call the resulting total column mixture \(g_0(x)=1-b+b f(x)\).

The first-row squared magnitudes are uniform on the \((d-1)\)-simplex. Conditional on \(x_1=x\), the remaining vector is \((1-x)\) times a uniform vector on the \((d-2)\)-simplex. Hence the conditional expectation \(H(x)=\mathbb E[\prod_{r=2}^d g_0(x_r)\mid x_1=x]\) decreases in \(x\). The density tilt \(f(x)H(x)/x^k\) decreases in \(x>0\), since \(f(x)/x^k=(\eta+(1-\eta)/x)^k\). Thus under the single-rare-term measure tilted by \(f(x)H(x)\), the mean of \(1-x\) is at least its mean under tilt \(x^k\), namely \((d-1)/(d+k)\). This monotone covariance rule follows by integrating the product of pairwise differences of the two decreasing functions against the \(x^k\)-tilted law twice.

With the true column mixtures restored, their product over the remaining columns lies pointwise between \(a^{d-1}\prod_{r=2}^d g_0(x_r)\) and \(\prod_{r=2}^d g_0(x_r)\). Therefore the rare-term cost per trace is at least \(a^{d-1}/(d+k)\), uniformly over \(b\) and \(\gamma\).

The limiting optimized visibility on this family equals \(k/(d+k)\). The finite exclusion for every larger visibility follows below. For the lower direction, choose \(\eta=1\), \(b=L^{-1/2}\), and distribute the remaining weight over the ordinary labels. The product of the other column mixtures converges uniformly to 1, so the rare-term cost per trace converges to \(1/(d+k)\). The rare weighted trace is of order \(bL\) with a nonzero Haar factor, and the ordinary total trace stays bounded. The normalized score has a positive sign for all sufficiently large \(L\) at every fixed \(v<k/(d+k)\).

### Exact finite inequalities

Fix \(v>k/(d+k)\), let \(b_0=v/(4d)\), and assume

\[
\frac{dks}{L}\le\frac{v(d-1)}{4d},\qquad
\Delta=\frac{a^{d-1}}{d+k}-t>0,\qquad
b_0 L d\Delta a^{d-1}\frac{(d-1)!(k!)^d}{(d(k+1)-1)!}>1.
\]

These conditions eventually hold and use only rational arithmetic for rational \(v,L\).

- If \(b\le b_0\), the multiplier of every ordinary score term (its own factor and the column mixtures for all other columns) lies in \([a^d(1-b)^{d-1},1]\). With multipliers replaced by 1, the ordinary score sum for each label is exactly \(-v s\). The change per ordinary label after restoring the multipliers is at most \(s d(1-a^d(1-b)^{d-1})/(d-1)\le sv/2\). The second inequality follows from \(1-a^d(1-b)^{d-1}\le dks/L+(d-1)b\). The ordinary sum is strictly negative and the rare term is nonpositive.
- If \(b>b_0\), the ordinary unnormalized score is at most \((1-b)sd t\le1\). Since \(f(x)\ge x^k\), every column mixture is at least \(a x^k\). The rare-term mass for one column, before multiplying by \(b\), is therefore at least \(a^{d-1}\mathbb E\prod_r x_r^k\). The third rational condition says that the sum of the rare terms is strictly below \(-1\).

The denominator of the physical expectation is positive, so in both cases the actual contact score is negative. This gives obstructions uniform in the optimized law and in \(\gamma\). They apply to this specific dual strategy and do not give upper bounds on the true all-POVM visibility.

| \(d\) | \(k\) | Target excluded | Certified \(L\) |
|---:|---:|---:|---:|
| 3 | 2 | 0.670825 | \(10^6\) |
| 3 | 3 | 0.670825 | \(10^7\) |
| 3 | 4 | 0.670825 | \(10^9\) |
| 3 | 6 | 0.670825 | \(10^{14}\) |
| 3 | 8 | 0.75 | \(10^{16}\) |
| 4 | 2 | 0.56100229 | \(10^8\) |
| 4 | 3 | 0.56100229 | \(10^{11}\) |
| 4 | 4 | 0.56100229 | \(10^{14}\) |
| 4 | 6 | 0.65 | \(10^{19}\) |

The equality of the limiting optimum for this family and the exact counterexamples do not establish the exact global infimum of the dual strategy. Likewise, the uniform finite-temperature Gibbs result transfers existing contact floors without improving either benchmark floor.
