# Directional error under volume sampling

The per-label weighted polar fails the .70 qutrit and .60 ququart tests on explicit extremal, irreducible frames. Those same frames pass .75 and .65 respectively by a different physical selector. This identifies a class of failures that can be repaired. The unrestricted bounds remain $74377460209/110940450000$ and $28555848226133/50907059200000$.

## A sharp constraint on the proposed concentration parameter

Fix a label of weight c, write $x_j=|\langle\psi_i,\psi_j\rangle|^2$, $y_j=|\langle e,\psi_j\rangle|^2$ for unit $e\perp\psi_i$, and exclude i from the sums in this paragraph. Completeness gives $\sum c_jx_j=1-c$, $\sum c_jy_j=1$. Also $t_j=x_j+y_j\le1$. Put $r=(1-c)/(2-c)$ and $r_j=x_j/t_j$ when $t_j>0$. Then
$$
 r-M_1=\sum_j c_j\,[t_j(r_j-r)^2+t_jr_j(1-r_j)(1-t_j)].
$$
This follows by expanding and using the two completeness identities. Terms with $t_j=0$ are zero. In particular $M_1\le r<1/2$; the sharp examples below attain r. Also $M_2\le M_1(1-M_1)$ by Jensen under probabilities $c_jy_j$. For $0<c<1$,
$$
 \sum_j c_jt_j(1-t_j)\le (r-M_1)/r^2 .
$$
Indeed after division by $t_j(1-t_j)$ the summand on the right side of the deficit identity is at least $(r_j-r)^2+r_j(1-r_j)=r^2+(1-2r)r_j\ge r^2$. The omitted label i has $t_i=1$. Equality in the concentration bound forces every positive-weight ray either into the plane $\operatorname{span}(\psi_i,e)$ or into its orthogonal complement, with constant population ratio on the other in-plane rays. A sharp label $c=1$ is orthogonal to all other rays and has zero polar leakage.

## Direct directional moments and a rigorous upper bound

Use $T=[\sqrt{z_j}\psi_j]_{j\in S}$, $L=TT^*$ and $U=\operatorname{polar}(T)$, so $u_i=L^{-1/2}\sqrt{z_i}\psi_i$. Conditioning on $i\in S$ leaves a projection determinantal process on the other labels, of rank $d-1$ and kernel
$$
 D_{jk}=\sqrt{c_jc_k}\langle\psi_j,(I-P_i)\psi_k\rangle.
$$
Schur complementation of the Gram determinant proves the conditional subset law. Cauchy–Binet gives the single- and double-inclusion probabilities $D_{jj}$ and $D_{jj}D_{kk}-|D_{jk}|^2$. Thus with $g_j=z_j\langle e,\psi_j\rangle\langle\psi_j,\psi_i\rangle$ the first off-diagonal spatial moment is exactly
$$
 H=\mathbb E_i|\langle e,L\psi_i\rangle|^2
 =|\sum D_{jj}g_j|^2+\sum D_{jj}|g_j|^2-\sum_{jk}|D_{jk}|^2g_j\overline{g_k}.
$$
Here and below $\mathbb E_i$ denotes conditional expectation. Cauchy–Schwarz on each size-$(d-1)$ draw gives $H\le(d-1)\sum c_j(1-x_j)z_j^2x_j y_j\le(d-1)z_{\max}^2 M_2$.

There is an explicit directional upper bound already at this order. Fix $\Lambda=d z_{\max}$, $X=L/\Lambda$, and let $u'_i=(3I-X)\sqrt{z_i}\psi_i/(2\sqrt\Lambda)$. The polynomial $p(x)=(3-x)/2$ is the first-order binomial approximant to $1/\sqrt x$. For $0\le x\le1$, $0\le 1-\sqrt x p(x)\le(1-x)^2$ by bounding the binomial tail termwise by $(1-x)^2/\sqrt x$. In column coordinates $B=T^*T/\Lambda$ this proves
$$
 \sqrt{\langle e,K_i e\rangle}\le
 \sqrt{z_i H/(4\Lambda^3)}
 +\sqrt{\mathbb E_i[(I-B)^4]_{ii}} .
$$
All terms are moments under the stated determinant law. This low-order bound can be loose. The cross terms in H and the residual term must be retained or bounded.

For tighter bounds with a uniform error bar, start $Y_1=T/\sqrt{\Lambda}$ and double the index by $Y_{2m}=2Y_m(I+Y_m^*Y_m)^{-1}$. This preserves both singular frames, replacing a singular value $t\in(0,1]$ by $f_m(t)=[(1+t)^m-(1-t)^m]/[(1+t)^m+(1-t)^m]$. The binomial inequality gives $1-f_m(t)\le1/(mt)$. Let $H_m=\mathbb E_i|e^*(Y_m)_i|^2$. An explicit two-sided estimate is
$$
 \left|\sqrt{\langle e,K_i e\rangle}-\sqrt{H_m}\right|
 \le \frac1m\sqrt{\frac{\Lambda}{z_{\min}}
                    [d^2-2(d-1)c_i]} .
$$
Indeed the squared error before expectation is at most $\Lambda\,\operatorname{tr}G_S^{-1}/(m^2 z_{\min})$, where $G_S$ is the unweighted normalized Gram. In $\mathbb E_i\operatorname{tr}G_S^{-1}$ each determinant cancels the inverse into a sum of principal minors. Deleting i contributes at most $e_{d-1}(I-c_iP_i)=d-(d-1)c_i$. For other deletions sum first over the $d-2$ remaining labels besides i. Their weighted determinant sum with i is $e_{d-2}(I_{i^\perp})=d-1$. The deleted label uses remaining weight at most $d-c_i$. Adding singular supersets only increases the bound. This proves the stated estimate without a minimum subset volume. For fixed frames the per-subset residual $\|I-Y_m^*Y_m\|_{\rm op}$ also bounds $\|U-Y_m\|_{\rm op}$, since $f_m(t)\le1$. The two rank-one column effects consequently differ in norm by at most twice that residual.

For the six rational frame columns $(e_j\pm e_k)/2$, $j<k$ in dimension three, the verifier uses $T/\sqrt\Lambda$ equal to the integer ray matrix divided by 3 (here $\Lambda=9/2$ is also a valid upper bound). It doubles six times using rational matrix inverses, sums the conditional effects and verifies the residual. Symmetry makes the error diagonal on the missing coordinate and the opposite-sign ray. The exact largest conditional eigenvalue lies in $(.06438943012,.06438943014)$, giving visibility above .8068317095 for **all** costs on these kernels, with arbitrary traces.

There is a concrete reason that $M_1$ and $M_2$ alone cannot stand in for all the moments. Take the five frame columns $e_0/\sqrt2$, $(e_0\pm e_2)/2$, $e_1/\sqrt2\pm e_2/2$. They resolve the identity. On label $i=e_0$ test $e=e_1$. Both moments vanish. Yet the ordinary polar has error at least $1/108$ in this direction. To see this, on one column of each of the last two types the three singular values of T have sum k, pair-product sum l, product m. Cayley–Hamilton gives
$$
 U=[(k^2-l)T-TT^*T+km\,T^{-*}]/(kl-m).
$$
This follows by evaluating on each singular value, or multiplying its characteristic cubic by $\sigma+k$. In the specified entry the first two terms vanish. The cofactor $mT^{-*}$ has entry of modulus $1/\sqrt6$ and $k/(kl-m)>1/l\ge1/3$ since $\operatorname{tr}T^*T=3$. The four such triples have total conditional probability $1/2$. This is an indirect coupling through $e_2$.

## Exact adversarial frames

A qubit block plus sharp remaining flags reduces the conditional polar to a two-column problem. On input label i and selected other qubit label j the squared error in the unique in-plane perpendicular direction is
$$
 \ell(i,j)=\frac{z_jx_{ij}}{z_i+z_j+2\sqrt{z_i z_j(1-x_{ij})}},
 \qquad \Pr(j\mid i)=c_j(1-x_{ij}).
$$
This follows by writing the weighted $2\times2$ overlap matrix in upper triangular coordinates and taking its polar rotation. There is no out-of-plane error. For ordinary polar, Jensen gives the sharp bound at fixed c
$$
 \lambda_{\max}(K_i)=\tfrac12[1-\sum_{j\ne i}c_j(1-x_{ij})^{3/2}]
 \le \tfrac12[1-1/\sqrt{2-c}] .
$$
Here the sum is over the qubit block with remaining total weight $2-c$. Equality holds when all $x_{ij}$ are the same. Thus the supremum on this entire stratum is $(1-1/\sqrt2)/2=.1464466094\ldots$.

Take the central $e_0$ of weight c and three qubit ring rays $\sqrt{x}e_0+\omega^j\sqrt{1-x}e_1$ of weight $b=(2-c)/3$, $x=(1-c)/(2-c)$. Append the sharp flags. This frame is extremal: the two nonconstant Fourier modes give the qubit off-diagonals and the ring average and central ray give independent diagonals. The between-ring squared overlap is $1-3x(1-x)$. For the explicit grid $c\in\{.01,.2,.5,.9\}$ the following maxima are certified. Each decimal shown is a lower endpoint with an upper endpoint $10^{-11}$ larger. These are exact algebraic maxima on this grid, specified by their attaining c and the formulas here, not asserted global maxima.

| Selector | d=3 maximum above | d=4 maximum above | Attaining c |
|---|---:|---:|---:|
| Ordinary polar | .14555939749 | .14555939749 | .01 |
| Fixed weighted polar | .09175170953 | .09175170953 | .5 |
| Proportionally repaired PGM defined below | .46959933687 | .46868501292 | .9 |

In the grid's PGM give the useful plane labels target $P_i+F/8$, and the active orthogonal flag target F. Use the fixed weights $z=w(c)^2$ from the earlier polar theorem and its proportional trace repair. In d=4 run the legitimate ternary construction on the first three-space and append the other flag. For a selected useful pair their plane effects before repair are the orthogonal weighted polar projectors $U_i,U_j$. After repair the useful effects are $(1-a_i)U_i+a_i F$ with $a_i=z_i/(2z_i+z_j+8z_f)$. The flag receives the missing effect. Thus the eigenvalues for a useful label are its conditional mean $a_i$ and its conditional mean $(1-a_i)\ell(i,j)$ (and any remaining zeros). For the flag, the plane block averages $a_i U_i+a_j U_j$. Axial symmetry makes it diagonal; when a central/ring pair occurs its central entry is $a_i(1-\ell(i,j))+a_j\ell(i,j)$, and when both are ring labels the block is scalar. The central inclusion probability is c. The verifier compares all these algebraic values with outward rational square roots.

**Sharp suprema over the entire continuous axial family.** For $0<c<1$ the ordinary-polar supremum is as above. The fixed weighted-polar supremum is $f_d(c_d)$ where
$$
 f_d(c)=\ell\big((c,z(c)),(b,z(b))\big)
       =\frac{x}{1+z(c)/z(b)+2\sqrt{(1-x)z(c)/z(b)}} .
$$
Here $c_d$ is defined exactly as the unique zero of $f_d'$ in $(.58,.61)$. The two suprema are in $(.09269444500560,.09269444500561)$ and $(.09301360363994,.09301360363995)$ respectively. The checker uses the monotonicity of $z(c)$, of $x=(1-c)/(2-c)$, and of $c(1-x)$ to bound both central and ring errors on rational subintervals. It excludes the exterior and the ring curve inside the isolator, then verifies strict concavity of the central branch there by second-derivative interval arithmetic. Finally it isolates the stationary point by bisection.

For the stated PGM axes the sharp continuous supremum is $z(1/3)/(2z(1/3)+9\eta)$ in each dimension, approximately .49998546 and .49998072. Each flag-direction contribution is a convex average of $a_c,a_r,a_{rr}$. The central share $a_c$ decreases in c, the ring share in a mixed pair $a_r$ increases, and the equal-ring share is at most $1/3$. The checker compares the two endpoint values. The in-plane contribution is bounded by the original weighted polar trace budget, below .21. As $c$ tends to one a ring label is paired with the central label with probability tending to one, attaining the stated supremum in the limit. This continuous result uses the specified axial high/low costs; changing their axes changes the answer.

Changing the cost axes can make the same PGM rule much worse in operator norm. Give the central ray low-cost direction F, each ring ray its low-cost direction **in the qubit plane**, and the isotropic flag target F. Use $\beta=1/8$ on the useful rays. On every draw containing the central label i, before repair its flag eigenvalue is $y=\beta z_i/(\beta z_i+z_f)$ and its plane trace is $u=h/(1+h)$ with $h=(z_i/z_b)[x+(1-x)/\beta]$, by the rank-one inverse-update formula. At $c=.8944$ in d=3 or $.9025$ in the 3D-span ququart rule, $y+u>1$, so after repair the flag eigenvalue is exactly $y/(y+u)$. It exceeds .980260258 and .976710614 respectively (the verifier checks the unrounded rational enclosures). It is the largest eigenvalue because it exceeds $1/2$. Here $M_1(i,F)=0$. The large eigenvalue is in the central label's low-cost direction; its magnitude alone cannot certify failure against that label's actual cost.

## Full-dimensional extremal counterexamples to the fixed weights

Take $m=7$ in d=3 with characters $(0,1,3)$, or $m=13$ in d=4 with $(0,1,3,9)$ modulo m. Fix $\epsilon=10^{-30}$. Use central column $\sqrt c e_0$, flags $\sqrt{1-\epsilon}e_k$ for $k\ge2$, and m Fourier columns indexed by j, whose kth coordinate is $\zeta^{j h_k}/\sqrt m$ times the corresponding amplitude in $(\sqrt{1-c},1,\sqrt\epsilon,\ldots,\sqrt\epsilon)$. Root-of-unity orthogonality gives exact tightness. All nonzero character differences occur exactly once, so vanishing of the off-diagonal entries of a linear dependence forces the Fourier coefficients of its ring labels to be constant. The $e_1$ diagonal then sets that constant to zero. The remaining coordinate projectors are independent. The frame has $d^2$ effects and is extremal. The central ray overlaps every ring ray and each flag overlaps every ring ray, so its nonorthogonality graph is connected and the frame is irreducible.

On the central conditional draw the event of taking all flags and one ring ray has mass $(1-\epsilon)^{d-2}$, directly from the determinant. Compare its weighted column matrix to the planar one with the **same weights**, replacing the ring ray by its normalized plane projection. Its Frobenius change is at most $\sqrt{z_b(d-2)\epsilon/(2-c)}$. The least singular value of the planar matrix is at least $\sqrt{10^{-5}(1-\sqrt x)}$, where $x=(1-c)/(2-c)$. Comparing the two polar trace optima gives $\|U-U_0\|_F\le2\|T-T_0\|_F/\sigma_{\min}(T_0)$: the loss against $T_0$ is at least $\sigma_{\min}(T_0)\|U-U_0\|_F^2/2$. Subtract this error from $\sqrt{\ell(i,b)}$, square, and multiply by the event mass.

| Dimension and c | Certified weighted-polar error along $e_1$ exceeds | Budget exceeded |
|---|---:|---:|
| 3, $c=1/5$ | .12196251 | .10 for $v=.70$ |
| 4, $c=1/5$ | .13297509 | .10 for $v=.60$ |
| 3, $c=227/250$ | .08389242 | $1/12$ for $v=.75$ |

In the last row $M_1=(1-c)/(2-c+(d-2)\epsilon)<.0843$. Thus a rule which assumes weighted-polar success below a cutoff greater than .0843 already fails. In all three rows use actual cost $|e_1\rangle\langle e_1|$ on i, and $(I-P_j)/[1000(d-1)]$ elsewhere. The total trace-weighted budget is proportional to $c+(d-c)/1000$. Even without adding any of the other costs, the expected central cost exceeds the total allowed at the indicated visibility. This is a fixed-selector failure, not a gap over all projective measurements.

## Identical moments give opposite operator-budget verdicts

The Fourier construction also gives **two pairs of extremal, irreducible frames with identical $c_i,M_1,M_2$ at the tested label and direction**. In each pair even the weighted overlap measure $\sum_{j\ne i}c_j\delta_{(x_{ij},y_{ij})}$ is identical. With $S=2-c+(d-2)\epsilon$, every ring ray contributes at the single point $((1-c)/S,1/S)$, with total ring weight S. The flags contribute at $(0,0)$ with identical total weight. Hence these frames match every moment of that measure. The per-label weights within the ring differ, which changes the prescribed polar steering.

| Dimension | Central c | Smaller ring and upper bound on $\lambda_{\max}(K_i)$ | Larger ring and lower bound |
|---|---:|---|---|
| 3 | $1/5$ | $m=3$, characters $(0,1,2)$, below .07858 | $m=7$, above .12196 |
| 4 | $7/10$ | $m=4$, characters $(0,1,2,3)$, below .09908 | $m=13$, above .11119 |

The smaller rings still have distinct characters and their off-diagonal differences cover every nonzero frequency, which is all the independence argument requires. For the upper bound, on the one-ring event project the perturbed polar column orthogonally to the central ray. Its norm is at most $\sqrt{\ell(i,b)}$ plus the polar stability error already given. On all other events its squared norm is at most one. The lower bound uses the same fixed test $e_1$. These are comparisons at the central label, without any claim that all other labels of the small ring pass. Thus no exact handoff decision for this weighted selector can depend only on the two proposed moments. A conservative sufficient cutoff or a criterion retaining the individual weights and joint Gram data remains possible.

## Projective fallback with a quantitative concentration criterion

Let $B$ project onto the plane of $\psi_i,e$ and let $C=I-B$. Pinch the input POVM into the two blocks and temporarily give the two pieces separate labels. On $2+1$ blocks the previous qubit-plus-flag simulator reaches
$$
 h_3=(1+w)/(4-2w),\qquad w=\sqrt{2/3}.
$$
This covers arbitrary pinched inputs: refine the plane measurement to rank one, use one sharp line flag, then distribute its label with probabilities given by the individual line effects and coarsen the plane refinements. The old proof is replayed in the verifier.

On $2+2$ blocks there is a symmetrical simulation at $h_4=1/(3-2w)=.73152523608\ldots$. On each plane, with probability $h_4$ run the qubit $D_w$ simulator for the measurement on that plane. Otherwise draw an own-plane rank-one label with probability equal to half its trace and test its ray. Report the own label on success, and draw an opposite-plane label from its half-trace distribution on failure. The own signal is $h_4 w+(1-h_4)/2=h_4$ and the own white coefficient is $h_4(1-w)/2=(1-h_4)/4$. The mean failure projector is half the plane identity, giving the same opposite-label white coefficient. Choices on the two planes can be made independently before the measurement. The direct sum of the chosen plane bases is a physical ququart ONB; any stochastic responses are classical. This simulates the depolarized **pinched** POVM exactly.

There is also a $3+1$ option. With a universal qutrit simulator of visibility $w_3$, call the analogous isolated-flag white coefficient $q=2(1-w_3)/[3(3-w_3)]$. On the three-space sample a sharp input-ray test with probability $3q/2$ using trace divided by three as the sampling probability, and assign failure to the flag. Otherwise use the qutrit simulator. The useful white coefficient is $(1-3q/2)(1-w_3)/3=q$ and the failure coefficient is q. The own signal is $1-4q$. On the flag line choose the target classical distribution. The present universal qutrit input gives $1-4q>.62$. Arbitrary cross-block costs can be evaluated on the resulting physical bases. One can also take the better score of this construction and any planted-pivot tilt or exact binary rank selection.

For either partition define
$$
 J(B)=\sum_j c_j\langle B\psi_j,A_j B\psi_j\rangle,\qquad S=\sum_j c_j s_j .
$$
Contact implies the same J for the complementary block, since $A_j^{1/2}B\psi_j=-A_j^{1/2}C\psi_j$. The trace marginals of the pinched simulation are still $c_j$. Evaluating the actual costs on the simulated tuple therefore certifies
$$
 v_{\rm trial}\ \ge\ h_d[1-2d J(B)/S] .
$$
This is a cost-adapted test on **any** input; it does not require the costs to commute with B. It also gives a sufficient frame-only criterion. Since $A_j\le s_j(I-P_j)$,
$J(B)\le s_{\max}\sum c_jt_j(1-t_j)$. At a trial v, a zero trace already succeeds. If $s_{\max}/s_{\min}\ge R=d/(1-v)-(d-1)$, take one column along the greatest-trace contact, and assign all remaining columns to the least-trace label. Their total cost is at most $s_{\min}$, within the budget. Otherwise $S\ge d s_{\min}$ and the sharp deficit inequality yields the following uniform certificate for every cost on these kernels:
$$
 \boxed{\quad M_1\ge r-\frac{r^2}{2R}(1-v/h_d)\quad\Longrightarrow\quad
 \text{a labeled projective strategy passes at }v,\qquad 0<v<h_d.\quad}
$$
The Fourier examples have $r-M_1=O(\epsilon)$ with the exact rational deficit computed by the checker. They all pass the indicated fallback at .75 or .65, even if all of their traces and cost axes are varied. The combination of the directional polar bound, this block test and the binary selector is rigorous. The current missing case is a frame/cost tuple for which the directional budgets fail while the pinching leakage and the binary scores are too large and too small, respectively, for these sufficient tests. No proof here eliminates every such tuple or exhibits a universal minimizer.

## Numerical diagnostics and reproduction

A separate diagnostic started at 72 complex qutrit and 144 complex ququart random Parseval frames, using all label counts $d+1,\ldots,d^2$, then applied 240 candidate unitary row rotations to the retained frame for each selector. The highest observed conditional eigenvalues after refinement were:

| Dimension | Ordinary polar | Fixed weighted polar | Fixed repaired PGM |
|---|---:|---:|---:|
| 3 | .145930 | .115074 | .826150 |
| 4 | .142698 | .095104 | — |

In the qutrit search, R is orthogonal to the contact and to a top error axis of the fixed weighted polar. The trial uses $P_i+R_i/8$, the published squared weights and proportional trace repair. The ququart random scan uses genuine polar bases; the PGM values in the analytic grid use only a three-dimensional PGM completed by a fourth physical column. The random extrema are floating-point diagnostics. The larger analytic examples and the exact maxima on the four-point axial grid are reported separately. There is no uniquely defined maximum over all cost-adapted PGM rules without fixing targets, weights, repair and fallback. Even for the particular fixed rules here, the globally maximizing frame has not been certified.

For context, the sharp ordinary-polar supremum on the qubit-block stratum also occurs as a limit in the broader single-rare-label construction. Take an extra column $\sqrt{\epsilon}\,p$ and the ordinary columns $(I-\epsilon pp^*)^{1/2}e_j$ in any dimension. Put $x_j=|p_j|^2$. Conditional on including the rare label the omitted coordinate has probability $x_j$ by the determinant cofactor formula. In the limit the ordinary polar column for p is the normalized sum of p and the phase-aligned omitted coordinate: outside their two-space it is unchanged and the two-column polar divides the angle equally. Thus $K_p$ tends to $\Pi_p\operatorname{diag}[x_j/(1+\sqrt{x_j})]\Pi_p/2$. The increasing concave function $f(x)=x/(1+\sqrt x)$ gives norm at most $f(1/2)/2$. Indeed if some $x>1/2$, a unit perpendicular test vector has at most $1-x$ mass on that coordinate, giving an upper bound $[(1-x)f(x)+xf(1-x)]/2\le f(2x(1-x))/2$. Equality occurs at populations $(1/2,1/2,0,\ldots)$. No dimension-independent optimality outside these strata is claimed.

The old .1874 ququart equal-trace figure concerns an average over labels under its sampling law; it does not provide a per-label trace bound. All tests above distinguish a per-label operator guarantee from a trace-weighted guarantee for a particular tuple. The global lower bounds are unchanged and neither conjecture is resolved.

Run the adjacent verify_operator.pyz with Python 3.10 or newer and assertions enabled. It includes the fixed input certificates, the new arithmetic checks, the exact example specification and this note. The JSON search proposals require no trust for any theorem. For the qutrit projective-simulation framework see Oszmaniec, Guerini, Wittek and Acín, [Simulating positive-operator-valued measures with projective measurements](https://arxiv.org/abs/1609.06139).
