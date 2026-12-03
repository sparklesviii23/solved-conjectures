# Every ququart POVM with a common two-dimensional reducing space passes flagged Hesse

**Theorem.** Let a finite labeled POVM on complex dimension four have a common invariant plane. Its critical projective visibility is at least $782441/1000000$. This is strictly greater than the flagged-Hesse value in $(0.78233002283305,0.78233002283306)$. The effects in the two planes can be different, noncommuting, and of arbitrary ranks. The construction is primal and controls every witness. Combined with [the earlier double-flag result](../../reducible/Reducible.md), this settles every reducible block type in four dimensions except those requiring a general irreducible three-dimensional block.

## Two independent qubit experiments in one projective basis

Self-adjointness makes the orthogonal complement of the invariant plane invariant too. Resolve each block's effects into rank-one effects and give the two blocks disjoint labels. Write the first qubit effects as $c_i(I+n_i\cdot\sigma)/2$ with $\sum c_i=2$, $\sum c_i n_i=0$, $|n_i|=1$. The other qubit has its own ray directions, weights and labels. Merging labels after simulation recovers the original measurement.

Fix $v=782331/10^6$, $e=(1-v)/2$ and $k=\sqrt v$. A random oriented pair for the first qubit reports labels $i,j$ and carries orthogonal unit Bloch vectors $m,l$. Its two own-block effects have trace $1-e$ and Bloch vectors
$$
 e m+k l,\qquad e m-k l.
$$
A Bloch vector $a$ and trace $t$ denote the matrix $(tI+a\cdot\sigma)/2$. Require the inclusion probability of $i$ among the pair labels to be $c_i$ and the sum of its expected Bloch-vector contributions to be $b c_i n_i$. Then the mean $m$ vanishes because the desired label vectors sum to zero and each pair contributes $2e m$.

Independently draw a pair for the other qubit. A single four-dimensional ONB realizes both pairs. For the two choices of axes take qubit unitaries $L_1,L_2$ carrying the positive $z$ and $x$ axes to their respective $m,l$. Put
$$
 C=\operatorname{diag}(1,k),\quad S=\operatorname{diag}(0,\sqrt{1-v}),\quad
 R=2^{-1/2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
$$
Use the columns of the unitary
$$
 \begin{pmatrix}L_1&0\\0&L_2\end{pmatrix}
 \begin{pmatrix} C&-S\\ S&C\end{pmatrix}
 \begin{pmatrix}R&0\\0&R\end{pmatrix}.
$$
Assign the first two columns to the first pair and the last two to the second pair. The own-block effects are exactly the two displayed above. Each cross-block column has effect $e(I-m_{\rm opposite}\cdot\sigma)/2$. Its mean conditioned on its label is $eI/2$ by independence and the zero mean of the opposite axis. Randomizing the relative sign of the two planes removes all off-block terms. Thus every useful label gets own-block trace $(1-e)c_i$ and opposite-block effect $e c_i I/2$. With $b=v$ these are exactly the effects $D_v(E_i)$. The two draws use genuinely mixed four-dimensional projective bases.

## A contraction criterion for obtaining each local pair law

On each unordered edge $i,j$ let $w_{ij}>0$ be the pair's mass, with weighted endpoint Bloch vectors $u_{ij},u_{ji}\in\mathbb R^3$. It suffices to have the exact marginals
$$
 \sum_{j\ne i}w_{ij}=c_i,\qquad \sum_{j\ne i}u_{ij}=bc_i n_i,
$$
and on each edge the operator inequality
$$
 \left\|\left[\frac{u_{ij}+u_{ji}}{2e},\frac{u_{ij}-u_{ji}}{2k}\right]\right\|_{\rm op}\le w_{ij}.
$$
Divide the displayed real $3$-by-$2$ matrix by $w_{ij}$. Every contraction of this size is a mixture of matrices with orthonormal columns. Indeed take its singular value decomposition and independently replace each singular value by a sign of the prescribed mean. Those sign matrices give actual oriented pairs $m,l$. This characterization controls their correlations. The three separate norm constraints in the earlier single-plane proof do not by themselves ensure simultaneous realizability.

## Exact coverage of the qubit geometry

For a given finite list of rays, decompose its tight weights into vertices. Such a vertex has at most four positive labels, because completeness uses only four real linear equations. Coarse-grain after recombining the simulations. A planar vertex has at most three labels. For a nonplanar four-label vertex, pair the weighted directions. The sums of the two pairs are opposite. If they are zero then the directions are coplanar. Otherwise use the diagonal between the pair sums as the polar axis. Each pair lies on a meridian. The following interpolation follows [the archived two-meridian construction](../../reducible/Reducible.md) and works with the oriented-pair experiment defined above.

On each meridian use the regular 52-gon containing the two poles. Replace each direction by a convex combination of grid directions averaging to $g n$ with $g=\cos(\pi/52)$. This follows from the polygon inradius. Give the refinements their own labels, reduce the tight weights to vertices on the new rays, and finally merge. Planar vertices lie on one of the meridians or are axial: horizontal balance requires two nonaxial directions on each meridian if both distinct meridians are used. Three points on one grid circle with positive independent weights have cyclic gaps $a,b,c<26$ totaling $52$ steps. By rotation, reflection and relabeling they can be sorted. There are 56 such types. Antipodal endpoints admit a single pair with $l$ along the measured axis and the sign of $m$ randomized. They therefore attain any signal up to $k$.

For a nonplanar grid vertex, order the two polar indices of each pair about its own mean pole, writing them as $(u,v')$ and $(x,y)$ with entries positive and each pair sum less than 26. This last inequality follows because the pair mean has positive component along its own pole, whose sign is that of the sine of the sum of its two polar angles. Both transverse components must cancel inside each pair. Write $h_a=\sin(a\pi/26)$, $z_a=\cos(a\pi/26)$. At fold angle $\phi$ the directions are
$$
 (h_u,0,z_u),\ (-h_{v'},0,z_{v'}),\ 
 (h_x\cos\phi,h_x\sin\phi,-z_x),\ (-h_y\cos\phi,-h_y\sin\phi,-z_y).
$$
The conditional weights in each pair are proportional to the *other* ray's sine. The absolute vertical means are $A=h_{u+v'}/(h_u+h_{v'})$ and $B=h_{x+y}/(h_x+h_y)$. The total pair weights are $2B/(A+B)$ and $2A/(A+B)$. These are independent of the fold. Orthogonal transformations of the Bloch sphere preserve pair feasibility, including reflections, since any orthonormal two-frame $(m,l)$ is realizable by a qubit rotation.

For every ordered choice of the two index pairs, up to exchange of pairs, the checker covers each interior coarse fold angle $m\pi/16$. There are 183,690 nodes. At all except three it proves signal $0.7848$. At those three it proves $0.7841$, and it verifies six new midpoints to either side at the latter signal. Fold endpoints $0,\pi$ are planar on the same grid. Their tight weight vertices therefore use the planar check. Where a lower signal is desired, multiply both axes by a common random sign of that mean attenuation.

Between successive folds, rotate each endpoint's entire experiment around the polar axis through minus half its signed fold error. The transverse angular errors of the two meridians are opposite. Choose common interpolation weights so the imaginary part of the weighted half-error phases is zero. Their real part $r$ is at least $\cos(\pi/64)$ in a coarse cell or $\cos(\pi/128)$ in a refined cell. This is the inradius of the arc's chord. The axial signals remain exact. Reflect across the horizontal plane with probability $(1-r)/2$ to contract them by the same $r$. Incidence weights are unchanged. Thus the minimum achieved signal after the original polygon interpolation is at least
$$
 b_*=\cos(\pi/52)\min\{0.7848\cos(\pi/64),\;0.7841\cos(\pi/128)\}>0.782331 .
$$
This supplies every qubit input with the required oriented-pair law and proves the four-dimensional construction above on all two-plane inputs.

At zero leakage the two blocks can instead independently use the qubit projective simulator at $p=0.81649<\sqrt{2/3}$. For completeness, normalize an arbitrary qubit witness's projective bound to $2T$. Its Bloch vectors $d_i$ and scalar parts $t_i$ then give radii $r_i=T-t_i\ge0$ with $|d_i-d_j|\le r_i+r_j$. At the center minimizing the dilation of these balls, the active unit radial directions have zero in their convex hull. Four suffice, so some pair has dot product at most $-1/3$. Their squared separation forces the dilation to be at most $\sqrt{3/2}$ by the pairwise bound, including zero radii by a limit. This yields a trace-$2T$ Helstrom majorant for the shrunk witness and proves the qubit bound by separation. Mix the positive-leakage construction with this zero-leakage experiment, giving the former mass $(1-v')/(1-v)$ at $v'=0.782441$. The block masses now equal those required at $v'$, and the weighted signal is strictly higher than $v'$. Isotropic Bloch attenuation supplies equality.

## Arithmetic and replay

The included proposals have integer coefficients in units of $10^{-9}$. The independent verifier recomputes the trigonometric coordinates by rational alternating series and outward integer intervals. It requires every proposed weight and vector marginal to differ from the desired value by at most 20 integer units per component. For a four-ray simplex let $a_i$ be the deficit in the weight incidence at label $i$. Increase each edge $i,j$ by $(a_i+a_j)/2-\sum_h a_h/6$. This repairs every incidence and changes each edge by less than 40 units. For a three-ray simplex the correction is $(a_i+a_j-a_k)/2$, also below 40. Give an equal share of each label's vector deficit to all its incident endpoints. Its Euclidean size per endpoint is below 20 units. The associated operator norm perturbation of the two-column matrix above is at most $\sqrt{(20/e)^2+(20/k)^2}<210$ units. Checking the original matrix against weight $w-250$ is therefore sufficient, including positivity of every repaired weight. This check uses the diagonal minors and determinant of the exact two-by-two Gram matrix with the radicals cleared. No numerical optimization output is accepted as a proof.

Run `python3 -IS verify_two_blocks.pyz` from any working directory. The standard-library package contains all three data files, the checker, and the numeric-free cone test. The optional proposal scripts use the older double-flag dataset as starting coefficients. Of the nonplanar coarse nodes, 32,237 required new contraction-feasible proposals.

## A uniform neighborhood including irreducible measurements

Write $\Pi$ for pinching to any two complementary planes. The neighborhood bound
$$
 \sum_i\|E_i-\Pi(E_i)\|_{\rm op}\le 3\times10^{-12}
$$
ensures projective simulation at $v=0.782331$, still above flagged Hesse. This absolute bound permits arbitrarily small output weights and any finite outcome count.

Put $h=0.782441$, $\lambda=v/h$, $\eta=3\times10^{-6}$. Write $c_i=\operatorname{tr}E_i$ and discard zero effects. Call a label exceptional when $\|E_i-\Pi(E_i)\|_{\rm op}>\eta c_i$. Their summed trace is at most $\beta=10^{-6}$ by the displayed hypothesis. Each exceptional output is supplied by a binary spectral test of mass $\|D_v(E_i)\|_{\rm op}\le c_i$ that returns its exact target on success. Distribute the failure over the other labels with weights proportional to their $c_i$. Each such label receives a positive effect $L_i$ of norm at most $\beta c_i/(4-\beta)$. More precisely use the sum of the actual remaining traces for this distribution; its lower bound is $4-\beta$.

On the remaining labels $S=\sum\Pi(E_i)\succeq(1-\beta)I$. The normalized effects $G_i=S^{-1/2}\Pi(E_i)S^{-1/2}$ have a common reducing plane. Since $I\preceq S^{-1/2}\preceq(1+\beta)I$, the difference from $E_i$ has norm at most $(\eta+3\beta)c_i$. Spend mass $\lambda$ on $D_h(G)$ using the theorem. After subtracting this and the failure contributions, apply inverse depolarization $D_4$ to the residual. Each remaining effect becomes
$$
 (1-\lambda)c_i I/4 +\lambda D_{4h}(E_i-G_i)-D_4(L_i).
$$
For $a\ge1$, the operator-norm bound for $D_a$ on Hermitians is $2a-1$. Exact rational arithmetic verifies
$$
 \lambda(8h-1)(\eta+3\beta)+7\beta/(4-\beta)<(1-\lambda)/4.
$$
The residual is positive and its sum is a positive scalar identity, since the binary masses total at most $\beta<1-\lambda$. Its normalization is a POVM, and every ququart POVM is simulable at $1/4$: refine to $c_iP_i$, sample label $i$ with probability $c_i/4$, perform its binary ray test, and report an independent label with its trace probability after failure. This completes the residual simulation. The checker verifies these constants.
