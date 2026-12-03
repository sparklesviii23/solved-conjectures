# Unit-trace PGM and volume-sampled projective selection

The qutrit reduction gives both a finite algebraic scaling rule and a convex program which quantifies over **all** anisotropies and traces on a fixed frame. Neither construction here proves an unrestricted visibility of .75 or .60. The established universal lower bounds remain $74377460209/110940450000$ and $28555848226133/50907059200000$. No new recovery from the old ternary simulator is used.

Write $P_i$ for the contact ray, $A_i\succeq0$ for the cost with $A_iP_i=0$, $s_i=\operatorname{tr}A_i$ and $\sum c_iP_i=I$. Each assigned column has score $(1-v)s_i/d-u^*A_i u$. For a volume subset $S$, the sampling mass is the squared determinant of its frame columns $\sqrt{c_i}\psi_i$. The inclusion probability is $c_i$ by Cauchy–Binet. For a selector retaining each label of S exactly once its expectation visibility is $1-d\,\mathbb E[\mathrm{cost}]/\sum_i c_i s_i$.

## Exact scaling, existence and repair

For independent contact rays set $M_i=P_i+\beta_iR_i$, where $R_i$ is the complementary low-cost ray, and $T=\sum w_iM_i$. The balanced PGM effects are $X_i=T^{-1/2}w_iM_iT^{-1/2}$. Their traces minus one are the derivatives in $x_i=\log w_i$ of $\log[\det T/\prod w_i]$. The logarithm can be omitted in finding a stationary point. Rank at most two gives the particularly small determinant polynomial
$$
 \det T/\prod w_i=a+\sum_{i\ne k} b_{ik}\exp(x_i-x_k),\qquad
 b_{ik}=\operatorname{tr}(\operatorname{adj}M_i\,M_j),\quad \{i,j,k\}=\{1,2,3\}.
$$
Cauchy–Binet on the concatenated square roots gives nonnegative coefficients and $a>0$. Balanced traces mean that the positive flows $b_{ik}w_i/w_k$ are conserved at each vertex.

**Finite weights exist if and only if every positive edge belongs to a directed cycle.** Summing a conserved flow on a source component of the condensation graph proves necessity. On each strongly connected component, fix the common additive gauge. The objective grows to infinity when the spread of x grows to infinity, since a path from the maximum to the minimum has a diverging positive difference. Its Hessian is a positive weighted graph Laplacian, strictly positive on the gauge complement. Thus each such component has one solution up to independent scaling. The isolated rank-one case $\beta_i=0$ for all i has no edges at all. Every positive choice balances, and generally gives a different polar basis. With ray matrix V the weights on the operators must be the **squares** of the column weights on V.

For a strongly connected triple fix $w_3=1,w_2=t$. Eliminate $w_1$ as
$$
 w_1^2=(b_{21}t+b_{31})/(b_{12}/t+b_{13}).
$$
Write $h=(b_{12}/t+b_{13})(b_{21}t+b_{31})=H+Ct+D/t$. The remaining log-coordinate derivative has sign equal to
$$
 (b_{23}t-b_{32}/t)\sqrt h+Ct-D/t .
$$
Strict convexity after elimination gives a unique zero. For rational coefficients the adjacent pgm_balance.py brackets it by rational bisection with exact radical-sign comparisons. At the pure pole with all three distinct cost rays, $\beta_i=1$ gives the reversible solution $w_i\propto\sqrt{1-|\langle\phi_j,\phi_k\rangle|^2}$, by matching each reverse pair of flows.

There is a repair for **any** finite weights, including singular scaling graphs. Set $t_i=\operatorname{tr}X_i$, $K_i=X_i/\max(1,t_i)$, $L=\sum(X_i-K_i)$, $d_i=(1-t_i)_+$. If $D=\sum d_i>0$, take $X'_i=K_i+d_i L/D$; otherwise keep $X_i$. All effects are positive, each has trace one, and their sum is I. The cost increase is at most $\sum_i d_i\|A_i\|_{\rm op}$, since discarded terms have nonnegative cost and $\operatorname{tr}L=D$. On triples one may also use any exact limit of balanced effects, as illustrated below.

The qutrit physical interpretation follows from the extreme points of the three-effect trace-one slice. If all three effects have rank at least two, the supported traceless Hermitian freedoms have total real dimension at least nine against eight sum constraints, so the tuple is not extreme. A rank-one trace-one effect is a projector; on the remaining two-space the other effects are complements and diagonalize together. Their diagonal response is a mixture of the two permutations because both have trace one. This proves the required equality over complex ONBs, including repeated assigned labels.

## An exact mixed example where steering beats both fallbacks

In a cyclic coordinate system take the six rays $\psi_{j,\pm}=(e_{j+1}\pm e_{j+2})/\sqrt2$, with $c_i=1/2$. Set $Q_i=e_je_j^*$, $R_{j,\pm}=P_{j,\mp}$ and $A_i=H Q_i+L R_i$, $H=9/10,L=1/10$. This has intermediate anisotropy $4/5$. Use $\beta=1/8$. The triples with three distinct missing coordinates have total mass $1/4$; those with a duplicated missing coordinate have mass $3/4$. Singular triples contribute zero.

Every nonsingular distinct-type triple is sign and permutation equivalent to the all-plus triple. Equal weights balance by cyclic symmetry. The sum of targets has eigenvalue 2 on the uniform line and $(1+3\beta)/2$ on its complement. With $a=1/\sqrt2,b=\sqrt{2/(1+3\beta)}$, its three-label cost is
$$
 C_3=3[2H(a-b)^2/9+L\beta b^2] .
$$
For a duplicated type, its two targets occupy the same two-plane. Both traces being one forces the singleton to occupy the perpendicular line, but the singleton target has a plane component. Since the two equal-type targets span that plane, congruence by any invertible matrix preserves this failure of the direct-sum condition: if the two transformed effects fill their common two-plane, the singleton support must be disjoint from it; the singleton target is itself rank two. No finite positive weights balance. In the limit with singleton weight tending to zero and equal duplicated weights, the duplicated effects become $M_i/(1+\beta)$ and the singleton is the projector onto the missing coordinate. For example, the sum before weighting the singleton is $(1+\beta)$ times the plane projector. The separated positive eigenvalues stay bounded away from zero, its small eigenvalue is of order the singleton weight and its eigenline tilts by at most that order. Applying the inverse square root gives the stated limit to the two plane-supported effects; normalization supplies the last. These explicit matrices can equally be used directly. Their cost is $C_2=L[2\beta/(1+\beta)+1/2]$.

Thus the repaired/boundary PGM visibility is exactly $1-(C_3+3C_2)/4\in(.8948,.8950)$. All binary orderings are below .86 by rational positive-definiteness checks on $.86I\pm(A_i-A_j)$. The fixed weighted-polar visibility is below .83. Indeed all frame weights are equal; on the all-plus triple its summed high-axis error is $1/3$. On a duplicated triple the two orthonormal plane rays may first be expressed in aligned and perpendicular combinations relative to the singleton's plane projection. Polar orthogonalization rotates the aligned direction with the missing coordinate by $\pi/8$, giving total high-axis error at least $\sin^2(\pi/8)$ on the two duplicated labels. Retaining just these high-axis costs gives the certified upper bound.

## Uniform conditional test on a fixed frame

For each label let $\Pi_i=I-P_i$ and $L_i=\sum_{S\ni i}p_S X_{S,i}$. The following is an exact equivalence for **averaging the optimal ternary SDP**:
$$
 \text{all contact costs pass at }v
 \quad\Longleftrightarrow\quad
 \exists X_{S,i}\succeq0,\quad \operatorname{tr}X_{S,i}=1,\quad
 \sum_{i\in S}X_{S,i}=I,\quad
 \Pi_i L_i\Pi_i\preceq c_i(1-v)\Pi_i/3\ \ \text{for every }i .
$$
For necessity normalize $\sum c_i\operatorname{tr}A_i=3$. The cost domain (positive matrices on the indicated complements) and the product of trace-one measurement slices are compact convex sets. Minimax exchanges maximum over costs and minimum over conditional measurements. Concentrating the normalized cost on a top eigenvector in a single complement gives the displayed inequalities. Sufficiency follows by tracing them against $A_i$. This tests the contact-gauge score. A full simulator for a prescribed POVM would in addition have to match its off-diagonal and on-ray entries.

The real rational certificates for the six sampled frames give the following uniform visibilities, valid for arbitrary **complex** cost matrices and arbitrary traces on the specified kernels.

| Number of labels | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|
| Certified averaged SDP lower bound | .9047 | .8773 | .8586 | .8942 | .8580 | .8419 |

The verifier recovers the unit-trace effects from rounded entries using exact affine constraints, checks positivity, recomputes every volume probability and checks every complement inequality. Unstored nonzero-volume subsets use the uniform trace-one tuple. The numerical adversary used a different optimization: with fixed frame, the costs and trace-penalized triple duals vary together, and every binary order imposes another matrix inequality at each trial v. The exported integer cost seeds are projected onto exact complements after adding $10^{-6}I$ to the rounded seeds. Trace-normalized cost spectra were free in this diagnostic, with traces constrained to $[.1,4]$ during optimization.

One adversarial real frame/cost run per count tested $\beta_i=b\alpha_i^e$ with $b\in\{.03,.2,.6,1\},e\in\{0,1,2\}$, along with the original polar and exact binary choices. On these six retained tuples, the smallest schedule-plus-binary diagnostic was .8370950 and the smallest averaged SDP diagnostic was .8420968, both at nine labels. These are floating-point observations for the finite search. The strictly mixed complex upper example below is lower than both values. In particular a finite search cannot supply the numerical infimum over all tuples.

## Complex SIC with a certified near-minimizing cost on the fixed frame

Take the nine Weyl translates of $(0,1,1)/\sqrt2$, $c_i=1/3$; use $Q_i$ for the missing coordinate, $R_i=I-P_i-Q_i$. The infimum for the averaged exact SDP plus all binary options on **this frame**, allowing all traces and all complementary eigendirections, lies in $(.790165,.790171)$. The upper certificate uses $A_i=(2477/5000)Q_i+(2523/5000)R_i$. This also bounds the global infimum of each proposed selector from above, since no ternary PGM trial can outperform the optimal conditional SDP.

For the lower bound average the costs over the Weyl label translations and the coordinate swap fixing the fiducial. At fixed target v the optimum score is convex in the costs, invariant under this averaging, and homogeneous. Normalize the sum of traces to nine. Twirling reduces to common trace one. The swap has opposite eigenvalues on $Q_0$ and $R_0$, so the remaining normalized cost is $kQ_0+(1-k)R_0$. It suffices to cover all $0\le k\le1$. The certificate supplies a trace-one triple for one representative of each positive-mass translation orbit; translate it with the labels. Its aggregate costs at both endpoints are below $1-.790165$, hence so is their affine interpolation. For the upper bound at $k=2477/5000$, each representative has a rational Eisenstein matrix $Y$ and scalars $t_i$ with $A_i-Y-t_iI\succ0$. Their weighted dual costs exceed $1-.790171$. All ordered binary scores also fail at .790171. These checks include every complex assigned basis. Translation orbits, determinant masses and principal minors are recomputed exactly by the verifier.

## A sharp averaged-selector result across a continuous complex family

For the phased SIC rays generated by $(0,1,e^{it})/\sqrt2$, the **ordinary equal-weight volume polar** alone guarantees more than .78723580 over all phases, all cost traces and all complementary eigendirections. Its sharp infimum is less than .78723582. This concerns a fixed sampling law; the older unrestricted-sampling WH simulator reaches the larger Hesse threshold on this measurement family.

Here are the calculation and the equality case. Weyl translations enforce a common conditional density, transported with each label. A diagonal cube-root phase on the missing coordinate stabilizes the fiducial and permutes the other rays. Hence the compression of this conditional density onto the cost plane is diagonal on $Q_i,R_i$ (with $R_i$ the phase-opposite ray). It suffices to know its two error eigenvalues. Of the three row types specified by the missing coordinate, triples using only two types carry total mass $3/4$. Their two prescribed relative phases can be removed by a single diagonal unitary, so their two errors are constant with t.

For a triple of three different types, diagonal row and column phases and permutations reduce its column matrix to $(I+e^{i\delta}C)/\sqrt2$ for the cyclic shift C. The product of the three relative phases specifies $3\delta$; absorb cube roots so $|\delta|\le\pi/3$. The 27 triples occur in three groups of nine. Each has squared ray determinant $(1+\cos3\delta)/4$. Its volume mass is this determinant divided by 27. Fourier diagonalization gives its polar eigenphases by halving the three arguments $\delta,\delta\pm2\pi/3$ and exponentiating. Thus, up to a common phase, its two supported entries have amplitude $2/3$ with the same sign and the missing entry has modulus $1/3$. Endpoints of singular groups have zero sampling mass. The errors on Q and R are $1/9$ and $4(1-\cos\delta)/9$.

By symmetry take $0\le t\le\pi/9$. The three reduced angles are $t,t\pm2\pi/9$. The total Q error is constant, and the phase-dependent part of the R error is
$$
 G(t)=\tfrac1{27}\sum_{\delta}(1+\cos3\delta)(1-\cos\delta)
 =\tfrac1{27}\big[3-A_1\cos t-(A_4\cos4t+A_2\cos2t)/2\big],
 \qquad A_j=1+2\cos(2\pi j/9).
$$
At $t=\pi/9$ the frame is unitarily equivalent to Hesse with output relabelings (row phases shift the common relative phase by multiples of $2\pi/9$, provided the third relative phase agrees modulo cube roots). At Hesse the Fourier transform also fixes the fiducial line and mixes its missing coordinate with the other complementary direction. Together with the diagonal stabilizer this forces scalar complementary error. The known exact Hesse polar calculation gives both errors $(1-t_3)/3$. Thus the Q error is always $(1-t_3)/3$ and the R error is this plus $G(t)-G(\pi/9)$.

To locate the worst phase, $27G'(t)/\sin t=A_1+2A_2x+8A_4x(2x^2-1)$ for $x=\cos t$. It vanishes at $c=\cos(\pi/9)$ and is strictly decreasing in x on $[c,1]$. The verifier checks the equality modulo $8c^3-6c-1$ and the derivative sign by rational enclosure. The sharp visibility is $t_3-3[G(0)-G(\pi/9)]$, attained with costs on R at $t=0$. The ordinary polar is a valid balanced $\beta=0$ option throughout.

## Physical lift and a separate ququart certificate

A trace-one measurement on a three-space can be decomposed there into bases, then completed by a perpendicular pivot column. On a flagged lift of a certified qutrit contact frame, give that line to the flag. Its cost is zero. The trace of each ququart cost is at least its compressed trace, so the qutrit uniform conditional bound h gives ququart visibility $(4h-1)/3$. It applies to arbitrary cross-block cost entries. More generally a conditional density $B_i=L_i/\operatorname{tr}L_i$ with $\|\Pi_i B_i\Pi_i\|\le e$ satisfies $\|\Pi'_iB_i\Pi'_i\|\le(\sqrt e+\|\Pi_i-\Pi'_i\|)^2$ by the triangle inequality applied to $B_i^{1/2}\Pi'_i$. Keeping the certified mixture therefore covers perturbations of **every** contact line in operator distance .01 around each of the six flagged frames at ququart visibility .76, including perturbations that destroy the orthogonal splitting. This neighborhood uses the anchored mixture.

There is also a directly sampled irreducible eight-label ququart frame. The certified bound on **every** contact cost there is $1653/2000=.8265$. Candidate bases start at the weighted polar of each quadruple or at the weighted polar in a pivot's perpendicular three-space. Rotate the pivot with the least left singular direction in that space (using cosines and signed sines $(1,0),(.96,\pm.28)$ here). For each candidate plane pair $V=[u_i,u_j]$, form $D=V^*(A_i-A_j)V$. Diagonalizing D with its lower eigenvector assigned to i gives cost reduction $D_{11}-\lambda_{\min}(D)$. The formula using an absolute diagonal difference gives the gain beyond the better of the two old assignments. Retain the best pair rotation or the starting basis. All these operations preserve unitarity in four dimensions.

The final mixture stores rational Householder versions of the proposed bases, with rational probabilities conditional on the volume quadruple. The checker verifies each basis exactly and recomputes the conditional operator inequalities in all three perpendicular dimensions. The nonorthogonality graph of the frame is connected and the frame spans the full space. This rules out an orthogonal block decomposition. The unchanged exact Flagged Hesse pivot certificate also replays in the archive. No four-dimensional rank-vector relaxation is used as a physical trial.

## Remaining global problem and replay

The positive graph-scaling test and trace repair settle admissibility. The unresolved estimate is the size of the **complementary conditional cost** uniformly over frames. For the exact averaged qutrit SDP the matrix inequalities above give a finite convex test per frame. For the PGM the conditional effects must additionally belong to the scaled or repaired family. Failure of an average could still be rescued by the binary branch. For unrestricted projective simulability even a failure of both selectors could be rescued by changing the subset probabilities. The complex SIC already separates the fixed-volume goal from $t_3$. No global minimizing tuple or unrestricted threshold is inferred from these results.

Run verify_pgm.pyz with Python 3.10 or newer under -IS. The bundled proof checks require only the standard library. The separate pgm_search.py is an optional numerical diagnostic requiring NumPy, SciPy, CVXPY and the adjacent existing mixed_diagnostic.py. It takes a new output filename.

## Stronger upper example away from the SIC locus

A further fixed-frame optimization over costs on 80 complex Weyl orbit proposals gave a lower candidate. The exact exported fiducial is $(0,4,5)/sqrt{41}$, and $k=24333/50000$ gives normalized cost $kQ_i+(1-k)(I-P_i-Q_i)$. Each effect is $P_i/3$. For the exact averaged SDP plus binary selector, the fixed-frame infimum over all costs and traces is rigorously enclosed by **(.789553,.789560)**. The same primal and dual checks as for the plus SIC apply. The diagonal unitary multiplying only the missing coordinate by a cube root permutes the orbit with labels and fixes the fiducial; it eliminates the two complement off-diagonal entries after translation symmetrization. Thus the one-parameter reduction is valid even though the two nonzero coordinates have different magnitudes. Additional diagnostic tests varied row populations and used two or three equally spaced phases per row; they supplied no stronger certified upper example.

Consequently **.789560 is a strict global upper bound for both fixed-volume methods** on their worst inputs, even with the binary fallback and for arbitrary valid choices of ternary effects. The actual attainable universal projective visibility can be higher when the sampling law is freed. From the old weighted-polar conditional theorem, both averaged methods have global lower bound .514 provided the original weighted polar is retained: each normalized cost is at most twice its isotropic counterpart on the contact complement. This lower bound for the actual selectors is distinct from the higher, independently proved unrestricted bound.

There is a more restrictive obstruction for a natural convention of the PGM. Impose $eta(0)=0$ and use the displayed proportional trace repair (or the finite-scaling limit). On the previously certified blind flagged-tetrahedron cost tuple, the flag cost is isotropic on its complement, so its target is the flag projector. Each of the two useful targets consists of a plane contact ray plus a scalar flag projector. For any positive weights, the plane part of the PGM is the two orthogonal weighted-polar projectors. Every effect is diagonal in this common block basis, and the proportional repair preserves commutation. It is therefore a classical postprocessing of the same block basis. The old flagged-tetrahedron witness bounds all such strategies and all binary bases by $(1+sqrt{2/3})/(4-2sqrt{2/3})=.76742346141747ldots$ on this tuple; the ordinary equal-weight pair polar attains it. Allowing a nonzero low-plane choice at the isotropic flag, or a different noncommuting trace repair, changes this argument. The .789560 upper certificate does allow these alternatives.
