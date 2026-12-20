# Mathematical specification of Ω-Net

Vlad-Andrei Pomirleanu

## Pair state and the restricted product

For every order $n\ge4$, fix the two bounds $p_*,k_*$. For $n\le 2p_*+k_*$, store exactly one ordered array with $n^2$ entries per scalar channel. Its index map is the identity. No ridge inverse occurs in the pair product. For larger orders, use

$$
p=\min(\lfloor n/4\rfloor,p_*),\quad
k=\min(n-2p,k_*),\qquad s=2p+k\le n .
$$

The two sets of pivot entries are directional. One may contain the transpose of the other only under an additional symmetry constraint. The remaining entries store off-pivot edges of a reciprocal graph. Every mandatory edge must occur in the cross or in the reciprocal graph. The constructor rejects an insufficient degree budget. Padding has zero value and zero derivative. A transition at the threshold changes the parametrization. There is no continuity assertion in the discrete order.

For $A=U_A V_A^T+S_A$ and $B=U_B V_B^T+S_B$, the stored part of the row contraction follows from

$$
AB^T = U_A(V_A^T V_B)U_B^T
       + S_A V_B U_B^T + U_A(S_B V_A)^T + S_A S_B^T .
$$

An incidence table selects common neighbors for the last term. The restricted product uses its own transpose rule. For a cotangent $G$ extended by zeros, the two derivatives are restrictions of $GB$ and $G^T A$. Reversal exchanges the two directed incidences of every live edge. Each padding slot maps to itself. Hence $\tau^2=1$, and the reverse permutation is its own adjoint. A general vertex gather may repeat a source. Its adjoint requires a segmented sum. A graph with one vertex of degree two is already a counterexample to a universal permutation rule.

## Square-root factorization

For every real square $M$ and $\epsilon>0$, let
$A=[M;\sqrt{\epsilon}I]$, $B=[I;0]$, and use a thin factorization $A=QR$. Full column rank follows from $\|Av\|^2\ge\epsilon\|v\|^2$. The unique minimizer of $\|AW-B\|_F^2$ is $W=R^{-1}Q^TB$. The columns of $Q$ are orthonormal. The eigenvalues of $A^TA$ are the squares of the singular values of $A$. Thus

$$
\kappa_2(A)=\sqrt{\kappa_2(M^TM+\epsilon I)} .
$$

The identity concerns conditioning. It gives no universal count of correct binary digits. The implementation factors the augmented matrix. For an incoming derivative $G$, solve $R^TZ=G$ and $RY=Z$. Differentiation of the stationarity equation gives

$$
\overline A=(B-AW)Y^T-(AY)W^T .
$$

This derivative includes the lower block when the ridge depends on the entries of $M$. A directional derivative control varies the ridge and the matrix at the same time. Explicit reflectors and native rectangular QR give independent computational paths.

## Integer accumulation and reconstruction

For a finite nonzero block let $e=1+\lfloor\log_2\max_i |x_i|\rfloor$. For the zero block use $e=0$. Binary32 exponent and fraction fields determine this quantity, including subnormal inputs. Define
$q_i=\operatorname{trunc}(x_i2^{b-e})$, with $b\le30$. Each integer has magnitude less than $2^b$. For fewer than $2^{63-b}$ summands, every partial sum fits in signed 64-bit arithmetic. Reordering cannot change that integer total. Before final rounding the absolute error of the decoded sum is less than $m2^{e-b}$ for $m$ positive-count terms.

These formulas specify the intended quantizer. The original implementation meets the positive-shift bound for normal blocks. It has a counterexample for small subnormal blocks. The separate full-exponent revision and the counterexample are described below.

The map loses information. For the binary32 terms $10^{20},1,-10^{20}$, the common grid gives zero. The exact sum is one. The independent full-range control uses twenty signed bins of radix $2^{16}$. It adds integer significands in units of $2^{-149}$, propagates carries, and uses guard and sticky bits for rounding to nearest with ties to even. Fewer than $2^{30}$ finite inputs fit in the bins. Only the common grid is used for the high-throughput state. Matrix products, factorization and nonlinear functions use floating-point arithmetic.

For fixed exponents, fixed weights and a fixed conditioning tensor $D$, write $F$ and $G$ for the encoded increments. The two maps

$$
P'=P+F(Q,D),\quad Q'=Q+G(P'),\qquad
Q=Q'-G(P'),\quad P=P'-F(Q,D)
$$

are inverse on the integer lattice if recomputation gives the same increments and no signed overflow occurs. State exponents are at least one. The bounded kick and the row-sum bound on the tied drift keep each increment within the grid range. The configured depth bound gives a wide signed margin. Initial grid encoding and final decoding are separate operations. Exact recovery refers to the integer state.

In real arithmetic, the fixed-drive kick is the gradient of $0.9\sum\log\cosh(0.5Q+DA+b)$. The drift is the gradient of $-g\sum\log\cosh(PW+c)$, with $g$ independent of the state. Both Hessians are symmetric. Each shear preserves the canonical two-form, and so does their composition. This proof assumes fixed $D$. It does not extend to an arbitrary state-dependent drive, rounding or a change of support. The derivative of the grid conversion uses a straight-through convention. The full-tape control uses the same convention. A constant number of terminal state arrays suffices per reversible stage. Parameters, parameter derivatives, optimizer moments and the graph still require storage.

A stack computes a drive from the triangle contraction and attention before its shears. The conditional inverse reuses this drive. Two stacks surround a discrete change of support. The CUDA cross implementation checkpoints the first stack and the drives. The backward pass reconstructs the first conditional state after the second adjoint. The reversible state cost is independent of shear count at fixed width and fixed number of support changes. The model parameters, drive computations, support changes and optimizer have additional costs. The straight-through derivative is a surrogate for the discrete map. The model as a whole has no claimed symplectic inverse.

### Boundary of the shared grid

Any nonzero subnormal binary32 magnitude can be written as $x=m2^{-149}$, with $1\le m<2^{23}$. If the block contains only zeros and subnormal values, put $j=\lfloor\log_2 \max m\rfloor$. Then $e=j-148$. The nonnegative magnitudes of the integer codes are
$$
 |q|=\left\lfloor m 2^{b-1-j}\right\rfloor .
$$
For $b=30$ the largest possible left shift is 29. A block with a single value $2^{-149}$ attains it. The original implementation limited the shift to seven. This gives 128 in place of $2^{29}$. Its decoded value rounds to zero. A block with a normal maximum has a leading significand of at least $2^{23}$. For such a block the corresponding positive shift is at most $b-24$. The state updates also impose $e\ge1$. These facts locate the counterexample in the unrestricted reductions.

In the revision the exponent comes from the unsigned magnitude bits. Every admissible left shift leaves the encoded magnitude below $2^{30}$. Decoding uses the signed integer total $s$ and power $a=e-b$. A subnormal output has spacing $2^{-149}$. Before rounding, its magnitude in units of this spacing is $|s|2^{149+a}$. For a right shift of $d=-149-a>0$, divide $|s|$ by $2^d$ with quotient $u$ and remainder $r$. Increment $u$ exactly when $2r>2^d$, or when equality holds and $u$ is odd. The result $2^{23}$ is the smallest positive normal number in these units. Constructing the output bits directly avoids a multiplication that can flush small outputs to zero. For normal outputs the integer conversion supplies the significand. A change of exponent supplies the power of two.

The exhaustive control groups every signed nonzero subnormal bit pattern by its leading bit. It checks encoding and restoration at 30 bits. It does not enumerate every possible block composition, accumulator value or exponent choice. Separate controls compare mixed exponents, rounding boundaries and signed sums to integer arithmetic. The corrected implementation has its own source manifest. Benchmark timing and accuracy remain attached to the original manifest.

## Oriented geometry and alignment

Let $e_1,\ldots,e_4$ have positive square and $e_5$ have negative square. Set $e_0=(e_4+e_5)/\sqrt2$ and $e_\infty=(-e_4+e_5)/\sqrt2$. Their inner product is $-1$. The lift $X(x)=x+e_0+\|x\|^2e_\infty/2$ is null and satisfies $X(x)\cdot X(y)=-\|x-y\|^2/2$. For every ordered star, subtraction of its first point from the other three gives

$$
-\frac{[X_i\wedge X_a\wedge X_b\wedge X_c\wedge e_\infty]_{12345}}{6}
=\frac{\det(x_a-x_i,x_b-x_i,x_c-x_i)}6 .
$$

The algebra control operates on all 32 basis blades. The fast path evaluates the determinant. The predicted signs select between two reconstructions related by inversion. If $v_i$ is a bounded odd transform of the volume and $h_i$ is the corresponding prediction, the difference between the two squared errors is $-4\sum_i v_i h_i$. A zero sum gives a tie. A wrong prediction can select the wrong orientation. Distances alone cannot resolve the sign. No probability of one half follows from this symmetry.

The signed-volume force includes the reaction on the central point. Its CUDA derivative contracts the exact Hessian of the smooth star energy with the incoming vector, up to the stated numerical rounding. The proper rigid loss uses the optimal unit quaternion and centered coordinates. At a unique optimum the envelope derivative holds the optimal rotation fixed. At a repeated optimum this derivative need not be unique. Local frames use regularized lengths to bound the response of nearly collinear stars.

## Stress and transport

The stress combines a short-range inverse-square component, an observation-edge term and a global component derived from the three-dimensional basis leverage. The softened radius and the target receive the same squared offset. This preserves the zero of the length residual. An independent cutoff on nonadjacent pairs excludes every mandatory local edge. The positive preconditioner uses a tridiagonal matrix $T$ and a weighted low-rank factor $U$. For every positive definite $T$,

$$
(T+UU^T)^{-1}r=T^{-1}r-
T^{-1}U(I+U^TT^{-1}U)^{-1}U^TT^{-1}r .
$$

The low-rank term uses anchor-to-barycenter differences on the cross and three leverage modes on the dense branch. The factorization is exact for this preconditioner. The approximation to the full stress Hessian is a modeling choice. Cyclic reduction solves the tridiagonal systems. The CUDA branch uses the adjugate divided by the determinant for the dense three by three core. Other cores use eight Newton–Schulz iterations. A separate QR path supplies a control. Three Chebyshev steps use a fixed spectral interval. A nonlinear change of the force can violate the interval assumption. No global convergence bound follows from the iteration count.

Each directed tree edge carries eight twists. The exponential uses Rodrigues coefficients and the translation Jacobian. At each doubling, an ancestor transform acts on the left of the descendant transform. Induction on the number of doublings proves the path product after $\lceil\log_2(d+1)\rceil$ stages for maximum depth $d$. Extra root factors are identities. A change of edge order can change the product. The phases use relative indices and tree distances. They are invariant under a common translation of indices on unchanged paths. Changes of graph or length can change the predictions.

Complex motif pairs use a real representation of a phase-rotated Hermitian contraction. The coefficients depend on the input, the pooled evolving pair state and transported positions. A bounded list of projected neighbors and relative offsets gives the candidate set. The spatial order uses half-unit cells with site index as the secondary key. Cell boundaries, sign choices and discrete ranking are possible sources of cross-device disagreement. Mutual positive scores modify the support. No derivative is assigned to an integer index.

For fixed widths the pair-state storage is linear above the dense threshold. Tree tables and sorting add logarithmic factors. Training metrics that explicitly evaluate every pair use quadratic storage. Large-order timings use a coordinate-square objective for the optimizer probe. The resource measurements are finite experiments and imply no universal power law.


## Statistical and geometric limits

For a fixed target distance matrix $D$ and a reconstruction from $X\in\mathbb R^{n\times 3}$, put $a_i=\|x_i\|^2$. The squared reconstruction is $a1^T+1a^T-2XX^T$. Its rank is at most five. For each nonzero target the relative Frobenius error in squared distances is therefore at least
$$
  \frac{\sqrt{\sum_{j>5}\sigma_j(D^{\circ 2})^2}}{\|D^{\circ 2}\|_F}.
$$
The archived lower bound averages this per-instance bound. A converged stress iteration only supplies a numerical reference. For this task the observed random projections also provide a centered Gram estimate. The implementation uses the specified variance and noise level. The action removes the isotropic noise term on the centered subspace. The predicted operator has weight one quarter and the empirical operator has weight three quarters. The estimator can have negative eigenvalues.

For the other generated benchmark, an optional operation screens correlations of pooled observations on contiguous spans. The candidate screen uses the observed features and links. The screen does not read the target graph or coordinates. It uses prior information about the observation process. On the public structure tasks the span screen is inactive. The fixed-weight omission measurements quantify sensitivity at the selected checkpoint. They cannot establish the result of retraining a reduced model.

The signed-volume term has no unique sign on coplanar stars. A proper fit cannot identify an unseen orientation from pairwise distances alone. Relative phases remove absolute origin dependence. They do not prove invariance to inserted vertices, changes to graph distances or changes of size. Contact recall measures coverage of a finite test set. Precision and the positive fraction of eligible pairs are necessary to interpret this coverage.


## Long-range distance bound for the primary R1 operator

The following obstruction concerns the **intermediate pair distances** only. The output distance is the Euclidean separation after spectral recovery, stress steps and the final displacement. Those operations need not preserve the bound.

Let $g=|i-j|\ge12$ on a valid nonadjacent slot and let $h$ denote its graph distance estimate. For these entries $h\ge1$. On the R1 path the ordered neighbors are the only mandatory local edges. The mixing coefficient has reached its cap. Thus the positive prior is
$$
 P(g,h)=0.35\,\frac{6g}{\sqrt{1+0.12(g-1)+(g-1)^2/36}} + 0.65\,10\sqrt{h+1}.
$$
Write the quadratic in the denominator as $ag^2+bg+c$. Both $b=0.12-2/36$ and $c=1-0.12+1/36$ are positive. The derivative of $g(ag^2+bg+c)^{-1/2}$ has numerator $bg/2+c>0$. The minimum of the prior on this domain therefore occurs at $g=12,h=1$.

The primary map is $d(P,z)=P(\sqrt{1+t^2}+t)$, with $t=0.88\tanh z$. Its multiplier increases strictly with $t$. Hence for every finite real residual $z$,
$$
 d(P,z)>P(12,1)\left(\sqrt{1+0.88^2}-0.88\right)>8.
$$
The bound does not apply to padding or to the distances computed from the final coordinates. The latter can produce false positives. A positive final call does not contradict the inequality.

In the separately frozen range study, the negative branch for eligible pairs uses
$$
 d_-(P,z)=P\exp(0.88\max\{z,-32\}),\qquad z<0.
$$
The value and first derivative match the primary branch at zero. The guard keeps the exponent in the finite working range. For every measured prior, the interval of represented lengths contains the decision threshold. A witness for length $r$ on this branch is $z=\log(r/P)/0.88$ when the value lies inside the guard. Feasibility of a target is weaker than its recovery by a fitted operator. The original weights, test decisions and lock form a separate record.

For the conditional uniform control, let case $c$ contain $m_c$ eligible entries, $p_c$ positives and $k_c$ calls. Uniform sampling without replacement gives $\mathbb E H=\sum_c k_c p_c/m_c$. If sampling is independent across cases, the probability of zero hits is $\prod_c \binom{m_c-p_c}{k_c}/\binom{m_c}{k_c}$. No independence across seeds is assumed. The calculation is descriptive. It has no role in the score or the choice of parameters.


## Repeated inputs

For a fixed split, group the cases by exact equality of the ordered arrays `feats`, `M` and `chords`. Compare shapes, types and all element bytes in row-major order. Let group $g$ have $n_g$ cases with $m_g$ eligible unordered pairs. If the order is $N_g$ and the minimum separation is $s$, then $m_g=t(t+1)/2$ for $t=\max(0,N_g-s)$. For pair $j$, let $h_{gj}$ count the cases in the group that have a positive label. Denote the number of pairs with any positive label by $u_g$ and the number with unanimous positive labels by $a_g$.

An unrestricted deterministic binary rule assigns one value to each distinct input and pair. A negative decision makes $h_{gj}$ errors. A positive decision makes $n_g-h_{gj}$ errors. Thus the exact minimum number of mistakes is
$$
\sum_g\sum_{j=1}^{m_g}\min(h_{gj},n_g-h_{gj}).
$$
A prediction with no false positives can select only unanimous positive pairs. Selecting all of them attains $\sum_g n_g a_g$ hits. Full recall requires every pair with at least one positive label. Selecting exactly those pairs takes $\sum_g n_g u_g$ calls. Each construction uses the finite label table. A geometric decoder can impose additional restrictions. These bounds do not certify out-of-sample performance.

For the grouped uniform control, keep the observed number $k_g$ of selected pairs per input. Choose a uniform subset of this size independently for each group. Reuse this one subset in every case of its group. Linear expectation and counting give
$$
\mathbb E[H]=\sum_g\frac{k_g}{m_g}\sum_j h_{gj},\qquad
\Pr(H=0)=\prod_g\frac{\binom{m_g-u_g}{k_g}}{\binom{m_g}{k_g}}.
$$
Every group in the measured test set has positive $m_g$. The numerator is zero when the subset size exceeds the number of always-negative pairs. Repetition can leave the expectation unchanged while changing the probability of zero hits.

The [census](results/r1_inputs.json) stores a histogram for each test group. The first entry in a histogram row is an integer mask. Bit $i$ is the observed label for the case at position $i$ in the zero-based member list. The second entry counts eligible pairs with that pattern. The masks determine all quantities above. The [verification code](scripts/input_counts.py) checks the implied number of positives for each case against the independent coordinate certificate. It can also rebuild the groups from the original observations.

