# Variational reduction for the qutrit Hesse conjecture

**Global status: open.** The new certificates prove local extremality of qutrit Hesse and of the qutrit flagged tetrahedron in the full labeled POVM space, including independent perturbations of positive split labels. They give the complete normal cone at each unsplit center and counterexamples to trace equalization as a descent rule. The arbitrary unequal-trace sharp-flag boundary reduces to a four-ball problem with explicit three-slot projective supports. Its global minimum is still undetermined.

All numeric thresholds called certified here come from the bundled exact/interval verifier. The finite corpus of the preceding run had 472 frame/contact entries across **both** dimensions. The present results concern dimension three alone. The file Local-curvature.md gives the local proofs, curvature matrices, positive radii and equality cases.

## Certified landscape, by positive label count

The table gives representatives proved to be local minima. Visibility is invariant under common rotation and changes of proportional split weights. Strictness is understood modulo precisely those equivalences near the displayed centers.

| Positive labels | Certified representative | Exact visibility | Trace multiset |
|---:|---|---|---|
| 5 | Four tetrahedral qubit rays and a sharp flag | $v_{\rm tet}=0.79845220447136\ldots$ | Four $1/2$, one $1$ |
| 6 | Same, flag split in two | $v_{\rm tet}$ | Four $1/2$, two $1/2$ for equal flag split |
| 7 | Same, flag split in three | $v_{\rm tet}$ | Four $1/2$, three $1/3$ |
| 8 | Same, flag split in four | $v_{\rm tet}$ | Four $1/2$, four $1/4$ |
| 9 | Hesse SIC | $t_3=(1+4\cos(\pi/9))/6=0.79312841385727\ldots$ | Nine $1/3$ |
| 9 | Flagged tetrahedron with five flag children | $v_{\rm tet}$ | Four $1/2$, five $1/5$ |

For a split into $k$ flag children, the unordered pairwise squared overlaps are $1/3$ six times, zero $4k$ times, and one $\binom{k}{2}$ times. Hesse has 36 overlaps of $1/4$. The exact radical defining $v_{\rm tet}$ uses $x=1/\sqrt3,\ w=\sqrt{2/3},\ k_0=4-(1-x),\ l=2k_0-2w^2$ and $v_{\rm tet}=1-3(l-\sqrt{l^2-4k_0^2 x^2})/(2k_0^2)$.

For Hesse the unitary label group is the order-216 projective Clifford group; the subgroup fixing every ray is trivial projectively. Indeed the dependent triples give the affine plane of order three. An affine-plane automorphism is determined by the images of an origin and two independent points (parallel lines then force every image), giving at most 432. The Weyl translations and Clifford determinant-one linear maps give 216. Complex conjugation realizes a determinant-minus-one permutation that changes a nonreal triple product to its conjugate, which a unitary cannot do. Connectedness of the overlap graph gives the projective kernel statement.

For four tetrahedral rays the induced unitary group is the orientation-preserving tetrahedral group $A_4$. The orthogonal line is distinguished even with split labels. The projective unitaries fixing each ray have one free relative block phase. More explicitly, in the gauge with flag entry one the unitaries are $e^{i\theta}U$ on the qubit plane with $U$ in the binary tetrahedral group, identifying $(e^{i\theta},U)\sim(-e^{i\theta},-U)$. Equal flag copies allow an independent $S_k$ of label permutations. Unequal splits preserve just the permutations of identical children. Splitting useful labels also preserves local extremality. For instance, split two different useful labels into two unequal children apiece, choosing all four resulting traces distinct and different from the unsplit traces. At seven labels the induced permutation group is trivial: a proper tetrahedral rotation fixing two vertices fixes all four. The continuous relative block phase still acts. This supplies unequal-trace, permutation-asymmetric local minima below .80 on the **refinement** stratum. Existence of additional irreducible, distinct-ray minima at six through eight labels is unresolved.

### Numerical search and certified snapshots

The exact fixed-input convex program for the projective hull uses a weight for every distinct label triple and every binary label pair. For a triple of weight $p$, its three PSD matrices have trace $p$ and sum $pI$. For a binary pair use $0\preceq X\preceq pI$ and its complement. The latter includes constant labels. Every unit-trace triple is a mixture of labeled orthogonal bases. At an extreme triple with all ranks at least two, the traceless supported perturbations have dimension at least nine and their sum lives in dimension eight. A rank-one unit-trace effect is sharp and the remaining binary pair diagonalizes on the complement. This proves exactness of the program independently of any numerical solver.

We ran the program on complex and real unequal-trace Parseval starts and a symmetric seed for every count. One search used polar retraction and a support-score ascent step. A second used the fractional Helstrom update for a fixed witness, retaining the outcome count and projecting mixed effects back to a Parseval frame when necessary. It stopped a trajectory when a label would collapse below the specified cutoff. Ten additional complex starts tested the unequal-trace sharp-flag stratum directly. These are finite local searches. The exact conic formulation does not make a floating-point iterate stationary.

Seven nonsymmetric terminal snapshots below .81 have independent two-sided certificates. The entries below are outward in millionths of visibility for the exact whitened rational-frame proposal; none is classified as an additional local minimum.

| Snapshot | Certified interval |
|---|---|
| complex five-label Helstrom alternation | [.798452,.798453] |
| sharp-flag starts 1, 2, 3 | [.802732,.802734], [.809557,.809558], [.805679,.805680] |
| sharp-flag starts 5, 6, 7 | [.803841,.803843], [.809338,.809339], [.802953,.802954] |

The archive replays primal mixtures of exact trace-one triples and binary effects with a small inverse-noise repair. Rounded triple effects have their last diagonal fixed to enforce trace, and the last slot is recovered by normalization. A verified scalar padding puts every slot inside its PSD cone, after which all pattern weights are jointly normalized. For repair use the universal visibility $1/3$: sample a rank-one effect with probability $c_i/3$, test its ray, and output a fresh trace-proportional label on failure. The norm bound for $D_{1/3}^{-1}$ is five. The dual side applies exact PSD majorants to **every** binary and ternary pattern. Frame whitening error is propagated on both sides. For these snapshots diagnostic_invariants.json gives exact rational trace and overlap spectra. If $T$ has the raw frame columns, its whitened Gram is $T^*(TT^*)^{-1}T$, which is Gaussian rational even though the whitening map need not be. All seven have distinct traces, so their label permutation group is trivial. Six have one free relative block phase, and the five-label Helstrom endpoint has connected graph and trivial projective stabilizer.

No finite-start search establishes exhaustiveness. In particular uniqueness of Hesse below .79845 across all five counts remains open.

## Global reduction of the sharp-flag problem

A rank-one reducible qutrit POVM has an orthogonal $1+2$ decomposition (the commuting case is included). Merge parallel copies of the isolated line, an exactly reversible stochastic operation. For fixed qubit rays the nonnegative Parseval weights form a polytope whose vertices use at most four independent qubit projectors. Simulating the center at a fixed visibility is convex. Thus the worst reducible threshold is attained among **one sharp flag plus at most four qubit rays**, for every original outcome count. A general block-diagonal, higher-rank POVM is a coarse graining of such refinements and inherits any uniform lower bound. The entire threefold-symmetric axial family with arbitrary north trace also has exact minimum $v_{\rm tet}$, uniquely at the regular tetrahedron. Axial-flags.md gives an explicit moving-pair simulation through the tangency and a certified one-parameter continuation away from it. Equal-trace four-ray flags attain minimum $v_{\rm tet}$. The inherited all-weight bound is .77465; hence the arbitrary reducible infimum lies in $[.77465,v_{\rm tet}]$.

There is a useful additional exclusion by one heavy **qubit** label of trace $c$. For the qubit alone, use a binary test on each other ray $j$, with mass $w c_j$, assigning its complement to the heavy label. Assign a constant output $j$ with mass $(1-w)c_j/2$. Their total mass is $(1+w)(2-c)/2$, so the rest may report the heavy label. This proves qubit visibility at least $c/(2-c)$. In a sharp qutrit flag use qubit visibility $3v/(2+v)$ on its plane with probability $(2+v)/3$ and otherwise report flag there. Assign the orthogonal column with the target bottom probabilities. Therefore
$$
 v^*(\mathrm{flag}\oplus E_2)\ \ge\ c/(3-2c).
$$
In particular $c\ge12/13$ gives at least .80 for arbitrary other traces and any number of labels. Any sharp flag attaining at most $t_3$ must have every qubit trace at most $3t_3/(1+2t_3)$, also after merging proportional rays. For an excluded center at .80, all perturbations obeying $\|E'_i-E_i\|_{\rm op}\le\operatorname{tr}(E_i)/2000$ reach .794. Use mass $.794/.80$ of the center simulator. The residual after inverse $D_{1/3}$ is positive since $(6v-1)/2000<(1-v/.80)/3$ at $v=.794$. The same argument applies with the actual gap at other certified centers. This is an open neighborhood for each positive-label center in the specified classes.

**Exact remaining variational problem.** Dephase a separating witness between its two blocks, and subtract its flag-label matrix. For label $i$ write its qubit block as $b_i I+d_i\cdot\sigma$ and its flag scalar as $z_i$. The flag label is zero. Write $q=(1-v)/3$. Maximizing the noisy score over all qubit POVMs on the useful labels gives
$$
 S=2\min_{a\in\mathbb R^3}\max_i\left((v+2q)b_i+qz_i+\|a-vd_i\|\right).
$$
This is qubit Helstrom duality. At an attained positive-radius contact the corresponding pure effects are in the zero eigenspaces of the dual slacks, with balancing positive Bloch weights. Four useful labels suffice by the weight reduction.

For any **ordered three-slot multiset** $(i,j,k)$, including flag and repeated labels, its *exact* projective roof is
$$
 P_{ijk}=\min_{y\in\mathbb R^3}\ 
 \max_{\text{three slot pairs }(s,t)}
 \big[b_s+b_t+z_u+\|y-d_s\|+\|y-d_t\|\big],
$$
where $u$ is the remaining slot. To prove it, dualize the unit-trace ternary program. Dephase the common majorant, writing its qubit and flag terms as $\alpha I+y\cdot\sigma$ and $\beta$. The three free trace multipliers are bounded below by $\max(b_s+\|y-d_s\|-\alpha,z_s-\beta)$. Strong duality follows from the strictly feasible $I/3$ slots. With $l=\alpha-\beta$ the remaining scalar minimization is $\min_l(2l+\sum_s(h_s-l)_+)$, the sum of the two largest $h_s=b_s+\|y-d_s\|-z_s$. This gives the formula also for repeated labels. Compactness or coercivity gives attainment. Geometrically, testing $P_{ijk}\le B$ asks for **one common point** in three filled ellipsoids with the displayed pair foci; testing $S\le B$ asks for a common point in four balls. This keeps all vector offsets, unequal scalar potentials and three-useful-label competitors. The missing sharp inequality is $S\le\max_{ijk}P_{ijk}$ for all such data at $v=v_{\rm tet}$. The tetrahedral local theorem does not establish it away from its neighborhood.

## Outcome and conditioning rigidity

The inherited four-ray bound gives $n\ge5$. At five rank-one labels a minimizer at or below $t_3$ must have $c_{\min}>.047$ and $x_{\max}<1-1/20000$. The small-trace and near-collision certificates both reach .79313. Equal-trace sharp flags, their certified slab, threefold-symmetric axial flags, the heavy-qubit flags above, and the planar sharp-flag cases are excluded. The remaining unequal, nonplanar sharp four-ray case prevents a universal exclusion of $c_{\max}=1$.

There is an equivalence worth accounting for when formulating stronger global bounds. Allow redundant positive rank-one labels as in the question, and let $n_0$ be the least count of any qutrit global minimizer. For the family of minimizers with at most nine labels, a uniform $x_{\max}<1$ holds **if and only if** $n_0=9$. The same is true for a uniform $c_{\min}>0$. If $n_0\le8$, split one effect into two parallel positive effects with arbitrarily unequal probabilities. Conversely the parameter space with zero padding is compact. Visibility is continuous there: closedness of the projective hull gives upper semicontinuity. At a center simulable at $b>v$, use mass $v/b$ of that center. For labels that vanish there, supply the entire new noisy effect using one binary branch of mass equal to its operator norm and assign its failure to any old label. Those masses tend to zero. For the remaining labels apply inverse $D_{1/3}$ to the residual; at the center each old label has the strictly positive margin $(1-v/b)c_i I/3$. Positivity persists. This proves lower semicontinuity including zero labels. Any zero or collision at a limiting minimizer then reduces its count. Likewise a uniform $c_{\max}<1$ is equivalent to excluding reducible global minimizers: a sharp rank-one effect forces all other rays into its plane; conversely merge split flag labels and take a minimum-attaining qubit weight vertex. These equivalences do not supply the currently missing numerical gaps.

There are quantitative **conditional** bounds for independent frames. Let $\sigma$ be the least singular value of the real synthesis map with columns $c_iP_i$ in Hilbert–Schmidt coordinates. At $n>5$,
$$
 (n-5)\sigma^2\le 2c_{\max}(1-c_{\max}),\qquad
 \sigma^2(c_i^{-2}+c_j^{-2})\le 2(1-x_{ij}).
$$
For the first inequality project the columns onto the five-dimensional block-diagonal algebra defined by a heaviest ray. The squared error is $\sum_{j\ne h}2c_j^2 x_{hj}(1-x_{hj})\le2c_{\max}(1-c_{\max})$ by completeness. On the kernel of the projected synthesis the error norm is at least $\sigma$ per orthonormal direction. The second test uses the coefficient vector $e_i/c_i-e_j/c_j$. Any minimal-count minimizer can be chosen independent: decompose a dependent weight vector into vertices and use convexity at a fixed visibility. No unconditional lower bound on $\sigma$ at these unknown minimizers was assumed.

## Dual symmetrization and coupled stationarity

Let $e(A)$ be the minimum total assigned cost over all labeled bases, and $m(A)$ its minimum over all POVMs. Both are concave as infima of linear functions. At unit cost traces with $m(A)=0$ the contact visibility is $1-e(A)$ in dimension three. Averaging equivalent tuples increases $e$. The contact condition is exactly the existence of a Parseval POVM supported in the new kernels. For a finite positive average of PSD costs each new kernel is the intersection of the corresponding transported kernels; this gives an exact feasibility test. For example average $A_i=(I-P_i)/2$ for a coordinate PVM over cyclic coordinate rotations while keeping labels fixed. Initially $e=m=0$. The average has every cost $I/3$ and $e=m=1$. Common-matrix gauge shifts all cost traces equally, so unequal trace differences cannot be gauged away. The complete tetrahedral normal cone above exhibits a local minimum at which no supporting contact costs have equal traces.

**Rank-preserving trace equalization can increase visibility.** Split the north qubit effect of a flagged tetrahedron into two parallel effects of trace $1/4$ each. The other three useful effects have trace $1/2$, the flag trace one. Replace the two split rows and the flag row by
$$
 e_0/\sqrt6+\omega^j f/\sqrt3,\quad j=0,1,2.
$$
Their frame operator is identical, so this is a three-row unitary move (change to symmetric and antisymmetric split axes, then use a three-point Fourier matrix). Now all six effects have trace $1/2$. The old value was $v_{\rm tet}$ and the new value exceeds **.8099** by a certified primal mixture. There is also a counterexample arbitrarily near the equal flag split. Start with two proportional flag rows of traces $1/2\pm\epsilon$ and the four useful tetrahedral rows. A small rotation of the parallel rows equalizes their norms. Follow it by a rotation of angle $\epsilon$ between one equalized flag row and one useful row. Orthogonality and equal norms keep both traces $1/2$. The whole Parseval move tends to the identity. One flag child remains on the flag while the other moves, so the result is outside the local equality class. The split-neighborhood theorem proves a strict increase for all sufficiently small positive $\epsilon$.

The same phenomenon occurs with **nine distinct rays arbitrarily near unsplit Hesse**, even if the trace imbalance decreases monotonically during a single Givens move. Phase two Hesse rows to give positive real overlap. Fix any sufficiently small angle $0<\beta<\pi/4$. Mixing the two equal-norm rows at phase $\pi/2$ and angle $\beta$ keeps their traces equal and gives a non-Hesse endpoint: the other seven labeled rays are fixed, connected and spanning, so any common unitary fixing them is scalar. Hence this endpoint has visibility strictly above $t_3$. Start instead with an arbitrarily small real mixing of the same two Hesse rows. Their half trace difference is now $\delta\ne0$ and their mutual inner product $g$ is nonzero. Choose the phase of the equalizing rotation to give $\operatorname{Re}(e^{i\phi}g)=-\delta\cot(2\beta)$, taking the branch tending to $\pi/2$ as the starting perturbation vanishes. At angle $u\in[0,\beta]$ the half difference is $\delta\sin(2\beta-2u)/\sin(2\beta)$, which decreases in magnitude to zero. By continuity the start visibility tends to $t_3$ and the end visibility to the strictly greater value just proved. Thus the increase holds for all sufficiently small nonzero starting perturbations, with both endpoints in any prescribed neighborhood by choosing $\beta$ first.

**First-order contact system.** At a global visibility $v<1$, take a supporting $W$ at $D_v(E)$ of positive radial slope, and denote the projective roof by $B$. The white tuple on the positive labels is interior, so every non-gauge support there has positive radial slope. Global inclusion gives a noisy Helstrom majorant $Z$ such that
$$
 Z-D_v(W_i)=A_i\succeq0,\quad A_if_i=0,\quad
 \sum f_i f_i^*=I,\quad \operatorname{tr}Z=B,
 \qquad E_i=f_if_i^* .
$$
There is a mixture of active labeled bases with mean $D_v(E)$, using at most $9(n-1)+1$ atoms by Carathéodory. In each active basis, $\sum_i[W_i,M_i]=0$. Equivalently $\langle u_s,(W_{\ell_s}-W_{\ell_t})u_t\rangle=0$ for every pair of columns. For every anti-Hermitian $G$, $\sum_i\operatorname{tr}W_i[G,[G,M_i]]\le0$. Preserve all tied bases. For a witness perturbation $H$, the one-sided gap derivative is the maximum over all maximizing noisy POVMs minus the maximum over all maximizing bases, both evaluated in direction $H$. At a global touching witness it is nonpositive in every direction.

A finite conic version keeps each rank pattern $r$. Use $L_{ri}=Y_r+t_{ri}I-W_i\succeq0$ on present labels and $z_r=B-\operatorname{tr}Y_r-\sum_i r_i t_{ri}\ge0$. The active mixture has subnormalized effects $X_{ri}$, scalars $p_r\ge0$ with $\sum p_r=1$, $\sum_iX_{ri}=p_r I$, $\operatorname{tr}X_{ri}=p_r r_i$, $\sum_r X_{ri}=D_v(E_i)$, $L_{ri}X_{ri}=0$ and $p_rz_r=0$. The exact ternary hull justifies aggregation by pattern and the converse decomposition into bases. This is the primal-dual first-order system; no numerical assumption that a rank-pattern relaxation is exact is needed.

**Second-order necessary test.** Take a feasible twice differentiable joint arc in the roof epigraph and the Parseval manifold, through the contact, with $\dot W=H$, $\dot f_i=u_i$, $\sum_i(u_if_i^*+f_iu_i^*)=0$. Keep the base multipliers fixed. There is an exact finite-increment identity
$$
 B(s)-\langle W(s),D_v E(s)\rangle=
 \sum_r p_r z_r(s)+\sum_{ri}\operatorname{tr}X_{ri}L_{ri}(s)
 +\sum_i f_i(s)^*A_i f_i(s)
 -\langle W(s)-W,D_v(E(s)-E)\rangle .
$$
It follows by substituting the marginal equations and $\sum E_i(s)=I$. The left side is nonnegative at a global contact. Along every first-order critical feasible arc,
$$
 \sum_r p_r\ddot z_r+\sum_{ri}\operatorname{tr}X_{ri}\ddot L_{ri}
 +2\sum_i u_i^*A_i u_i-2\langle H,D_v\dot E\rangle\ \ge0 .
$$
For a two-sided PSD arc, compression to the base kernel gives $Q\dot L Q=0$ and $Q\ddot L Q\succeq2Q\dot L L^\dagger\dot L Q$ by the Schur complement on the positive support. A one-sided critical arc uses the kernel of the first-order compression within the base kernel. A support-function version valid even without a smooth selection of roof multipliers requires the lower second difference of $P(W+sH)-P(W)-s\langle H,D_vE\rangle$, multiplied by $2/s^2$, to dominate $2\langle H,D_v\dot E\rangle-2\sum_i u_i^*A_i u_i$. This follows by testing the actual moving input $E(s)$ against the full reoptimized roof. These are necessary variational equations. A global competitor at another frame can still defeat a locally regular solution.

The flagged tetrahedron and Hesse have different incidence and Gram structures yet both pass the local curvature conditions. At an interior tetrahedral witness the Helstrom optimizer is unique on five fixed labels by the strict slacks and projector independence. Near that witness, compactness forces Helstrom optimizers near the tetrahedron. Its local theorem therefore even gives the nonpositive support-gap test locally in witness space at $v_{\rm tet}$. This stationary example is reducible and is not a qutrit complex projective 2-design. The local contact and second-order tests alone do not force a 2-design or Weyl–Heisenberg covariance. Selecting the globally lowest stationary value remains the missing step.

## Replay

Run the standalone archive from any directory, with assertions enabled:

    python3 -IS /absolute/path/to/verify_variational.pyz

The numerical search and proposal generators use NumPy, CVXPY and numerical solvers. The archive contains the exact/interval checkers and all required data and uses only the Python standard library.
