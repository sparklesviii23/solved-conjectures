# Ξ-Net mathematics and numerical controls

(c) 2026 Vlad-Andrei Pomirleanu

## Scope and notation

Let $V=\{0,\ldots,n-1\}$ denote the live vertices. Let $E$ denote a symmetric set of ordered pairs. Pad inactive rows with zeros. Write $\Pi_E$ for restriction to the active entries and $\iota_E$ for extension by zero. A missing slot has a Boolean mask. Its array index alone has no mathematical meaning.

The model has four stages, 16 pair channels and rank $r=16$. The complete chart covers padded orders 32 and 64. Larger charts have 24 fixed slots and at most eight additional slots per row. All identities below use real arithmetic except where an integer ring or a floating-point format is specified. The numerical tests apply to the stated finite sets of inputs.

## 1. Samples and pair states

Let $M_i\in\mathbb R^{64\times4}$ be the raw sample matrix divided by eight. Each pair has 16 sample channels,

$$
J_{ij}^{ab}=\sum_{\nu=1}^{64}M_i^{\nu a}M_j^{\nu b}.
$$

The normalization gives the sample mean of the products of raw entries. Split the sample index into four consecutive blocks of 16. For each channel, the exact global matrix is the sum of four rank-at-most-16 products. A single rank-16 product cannot represent every such matrix. The global state uses a learned projection of the 64 coordinates into 16 coordinates. The active-edge map uses the original 64 coordinates. Thus the active sample block is available independently of the global compression. The initial edge map and the insertion map both use all 16 channels.

An independent orthogonal transformation of each site's sample rows preserves $J_{ii}$ but generally changes $J_{ij}$. The regression test holds the self-products fixed and checks the response of both the output and the parameter gradients. A dependence test cannot establish that the samples are sufficient for prediction.

## 2. Semidirect jet coordinates

For one channel, define the realized pair matrix by

$$
\mathcal R_E(L,R,S)=LR^\top+\iota_E S.
$$

A state may store the realized active entries $H=\Pi_E\mathcal R_E$ instead of $S$. Conversion in either direction uses $S=H-\Pi_E(LR^\top)$. This coordinate change requires no pivot selection, linear solve or ridge term. Factor coordinates need not be unique.

### Active-edge identity

For every finite active input $H$, every pointwise map $\Phi$ for which the output exists, and every projected pair $(L',R')$, set

$$
S'=\Phi(H)-\Pi_E(L'R'^\top).
$$

Substitution gives $\Pi_E\mathcal R_E(L',R',S')=\Phi(H)$. The cancellation holds for arbitrary factor projections. The implementation uses root-mean-square normalization and learned projections. Storing $H$ avoids a second subtraction and addition at readout.

### Outgoing and incoming products

Write $A=L_AR_A^\top+S_A$ and $B=L_BR_B^\top+S_B$, with both residuals extended by zero. Define

$$
P=[L_A(R_A^\top R_B)+S_AR_B\mid L_A],\qquad
Q=[L_B\mid S_BR_A].
$$

Direct multiplication gives

$$
PQ^\top=L_A(R_A^\top R_B)L_B^\top+S_AR_BL_B^\top+L_AR_A^\top S_B^\top.
$$

The missing term is $S_AS_B^\top$. For any learned compression $L_Y=PW_P,\ R_Y=QW_Q$, store

$$
(S_Y)_{ij}=\sum_{k\in N(i)\cap N(j)}(S_A)_{ik}(S_B)_{jk}
+(PQ^\top-L_YR_Y^\top)_{ij}\quad ((i,j)\in E).
$$

The active output is exactly $\Pi_E(AB^\top)$. This proof imposes no rank condition on the compressed factors. The transpose action interchanges $L,R$ and reverses the residual indices. Its square is the identity on the symmetric support. Applying the outgoing calculation to the reversed states gives $A^\top B$. The implementation combines both orientations in the channel axis.

For a cotangent $G$ extended by zero, the two real product derivatives are $GB$ and $G^\top A$. Restriction gives the sparse adjoints. The paired incidence maps use this identity to avoid a repeated-index floating-point scatter.

### Algebraic limits

The phrase *semidirect jet* specifies the coordinates and the defect rule. The fixed-rank matrices do not form a ring under ordinary addition. Two rank-one matrices can have a rank-two sum. A prescribed sparsity pattern can also gain entries under multiplication. Even a single diagonal residual can have a nonzero square. Consequently the residual space in this calculation is no square-zero ideal. The explicit residual product above is required.

The exact statement is an equality on $E$ after reconstruction. It implies equality of the realized matrices on complete support. It does not imply a category equivalence of arbitrary rings, multiplicativity of a nonlinear map, uniqueness of the factors or exact reconstruction on unobserved edges. A truncated product followed by further projection need not be associative.

## 3. Complete support and the dense chart

For complete support every entry has a residual. The dense and explicit charts can therefore evaluate the same realized matrix using the same parameters. An explicit check uses the split

$$
a=2^{-9}\operatorname{round}(2^9x),\quad
b=2^{-9}\operatorname{round}(2^9y),\qquad
xy^\top=ab^\top+(x-a)y^\top+a(y-b)^\top.
$$

The dense arm evaluates the first term by a contiguous matrix product. The explicit arm expands the first term by the factor and intersection identity of Section 2. The leading factors use a grid of spacing $2^{-4}$. Rescue retains the difference. Both arms evaluate both remainder terms by full-support products. No remainder is discarded. The global compression uses the original gates.

During differentiation $a,b$ are held fixed. The two remaining terms have differential $dx\,y^\top+x\,dy^\top$. This is the exact real product differential, including at a change of the leading term. A common summation order for the remainders reduces sensitivity to floating-point rounding. This comparison checks the explicit leading-term expansion and its reconstruction. Separate direct product tests exercise the unrestricted factors and their derivatives.

For a live selector $P$ with $P^\top P=I$, the zero extension $A\mapsto PAP^\top$ preserves products. Masks remove inactive keys, external indices and inactive normalization weights. The live count supplies the denominator where the formula calls for an order. Padding and compact evaluation share reduction tiles. The explicit tests compare outputs and every parameter gradient. A strict absolute error of $10^{-6}$ applies to each test. This finite check gives no worst-case condition number.

## 4. Integer arithmetic and reversible updates

A finite binary32 block uses a shared exponent $e$ determined by the largest magnitude. The zero block takes $e=0$. For a nonzero block $2^{e-1}\leq\max |x_i|<2^e$. Integer decoding of the exponent and fraction fields includes subnormal inputs. The 30-bit grid encodes a signed magnitude with truncation toward zero. Put $h=2^{e-30}$. In exact real arithmetic each term has a grid error below $h$. A sum of $m$ terms has an absolute grid error at most $mh$, before rounding of the decoded result. The launch guard requires $m<2^{33}$ for a signed 64-bit sum.

The wave core, residual-factor contractions and sparse intersections use deterministic integer reductions. Cancellation can make the relative error large. The grid calculation need not equal a correctly rounded arbitrary real sum. The derivative of the sum uses the real linear rule. The integer field operations themselves have no such derivative.

With a fixed drive and stored grid exponents, an elementary shear over $\mathbb Z/(2^{64})$ has the form

$$
p'=p+F(q),\qquad q'=q+G(p').
$$

Reconstruction subtracts $G(p')$ first, then $F(q)$. The same proof applies to a composition in reverse order. Bit reversibility concerns the encoded states with identical drive and parameters. Encoding can lose information. The full model also contains selection, projection and masking. These operations need not be reversible.

A pair query attends to the active row and 16 global summary keys in two heads. The score is a scaled query-key matrix product with a mask. A single normalization covers the permitted local and summary keys. The values supply the matrix-weighted output. This signal and both triangle products drive each of the four reversible stages.


## 5. Cooperativity and the capped normalization

For an undirected chord $(i,j)$, count the distinct edges $(i+a,j+b)$ with $a,b\in\{-1,1\}$ and four distinct vertices in the ordered chart. These edges close parallel or antiparallel non-backtracking quadrilaterals with two unit steps. Denote the count by $c$. Let $f$ be the regularized cosine of the supplied endpoint features. The reliability is

$$
g=0.10+0.14\sigma(2f),\qquad \gamma=1-(1-g)e^{-4c}.
$$

A unit step or an unrestricted graph edge has weight one. Otherwise $0<\gamma<1$. If $c=0$ the weight is below 0.24. If $c\geq1$ the weight exceeds 0.98. The order of operations matters. The tree uses the trusted set $\gamma>0.5$ before transport. Non-unit graph lengths can use $1/\gamma$ so weak chords still carry information. Their active records can remain in the representation. A local count is a cooperativity statistic. It does not evaluate an Ihara determinant or guarantee a correct graph.

The vertex features include confidence, its one-step variation and the observed degree. The capacity uses $u_i=\sigma(\ell_i)$ on live rows. The logit is learned from node and pair features. It has no prescribed negative degree term. The training algorithm can still learn a degree dependence.

### Four sweeps and the failure of the uncapped rule

For two positive eight-channel fields, concatenate five oppositely shifted windows. Include the shifted capacity in each factor and use zero extension. For the resulting nonnegative matrices $A,B$, put $K=AB^\top$. Start with unit column weights on the live rows and repeat four times,

$$
r=u\oslash(Kc+\varepsilon),\qquad c=u\oslash(K^\top r+\varepsilon),
\qquad \varepsilon=10^{-8}.
$$

Define $P=\operatorname{diag}(r)K\operatorname{diag}(c)$ and $S=(P+P^\top)/2$. The last update controls the columns of $P$. It does not control every row of $S$.

A fixed counterexample uses 16 vertices, capacities $1/2$ and eight channels $k=0,\ldots,7$. The first field has value 1 when $(i<8)$ and $(k<4)$ have the same truth value. Otherwise its value is $1/1000$. The second field replaces 8 by 12 in the vertex cutoff. The kernel is

$$
K_{ij}=\tfrac14\sum_{t=-2}^{2}\sum_{k=0}^7 A^0_{i+t,k} B^0_{j-t,k}.
$$

Here the two fields with superscript zero have no capacity factor. Represent a positive interval by integer endpoints divided by $H=10^{30}$. Each $HK_{ij}$ is an integer. If $l_j,h_j$ enclose the current scaled input, the scaled denominator lies between

$$
D_- = H^2\varepsilon+\sum_j(HK_{ij})l_j,\quad
D_+ = H^2\varepsilon+\sum_j(HK_{ij})h_j.
$$

Use $\lfloor H^3/(2D_+)\rfloor$ and $\lceil H^3/(2D_-)\rceil$ as output endpoints. Positivity proves enclosure at each update. The lower endpoints after four sweeps give

$$
10^4\sum_j\bigl(l^r_6(HK_{6j})l^c_j+l^r_j(HK_{j6})l^c_6\bigr)
>5198\cdot 2H^3 .
$$

Thus row 6 of $S$ has mass above 0.5198. The integer test is in tests/test_certificate.py. The independent real comparison is in scripts/gate.py.

### Primary operator and proof

Let $m_i=\sum_j S_{ij}$, $t_i=\min(1,u_i/(m_i+\varepsilon))$ and $S'_{ij}=t_iS_{ij}t_j$. For any finite nonnegative symmetric $S$ and $u\geq0$,

$$
0\leq\sum_j S'_{ij}\leq t_i m_i\leq u_i .
$$

Symmetry gives the column bound too. Zero capacity gives a zero row. The same action follows by multiplying each row of both factors of $P$ by $t_i$. This proves feasibility. It does not prove that the result minimizes a distance to the original matrix or that every capacity is saturated.

## 6. One differentiable path composition

Let $I$ be the landmark set. Write the positive edge kernel as $H=FF^\top+B$, where $F$ has eight columns and $B$ has the fixed support. Let $b_k$ denote the boundary feature and put $\beta=0.36$. The one-step update is

$$
T_{ij}=-\beta^{-1}\log\sum_{k\in N(i)\cup I}
 H_{ik}\exp(4.5\beta b_k)H_{kj}.
$$

A Boolean union avoids a duplicate contribution from a local landmark. For $H_{ik}=\exp(-\beta d_{ik})$ the argument is a soft minimum of $d_{ik}+d_{kj}-4.5 b_k$. With $m$ positive terms and smallest cost $a$, the exact value is in $[a-\log(m)/\beta,a]$. A clip before the logarithm protects the finite computation. The implementation averages the two directions. One pass enforces neither positivity of every resulting cost nor a global triangle inequality.

For large orders the local term excludes landmarks. Its dense factor part contracts through a row summary. Its sparse term uses the intersection product. The separate landmark term evaluates the actual 16 columns of $H$. Thus the intermediate sum is exact in real arithmetic for each proposed pair. The eligible outputs above order 512 form a bounded symmetric set with up to 24 nonlocal proposals beyond the static slots. An exhaustive search through all $n^2$ possible endpoints can choose a different pair.

Score a nonlocal candidate by

$$
s_{ij}=\log(1+2nS'_{ij})-\beta (T_{ij}+T_{ji})/2.
$$

Clip $s$ to $[-64,64]$ and take $q=\lfloor64s+1/2\rfloor$. For computational order $m$ sort by the ascending integer $(4096-q)(m+1)+j$. This implements an exact lexicographic tie break on the *quantized* score. Exclude existing edges and gaps smaller than 12. Keep at most eight choices per row and require mutual selection. Consequently every inserted edge has its reverse. Some rows acquire no new edge. The new value before the shared score injection is $\langle L_i,R_j\rangle+W_{\rm opm}J_{ij}$. Selection occurs after two stages. The score is differentiated on a fixed selected set. The integer decision has no gradient. On complete support every edge is already present.


## 7. Rational frames and a positive displacement solve

Write $A=[\omega]_\times$, so $A^\top=-A$, $A\omega=0$ and $A^2=\omega\omega^\top-\|\omega\|^2 I$. Direct multiplication gives

$$
R(\omega)=(I+A)(I-A)^{-1}
=\frac{(1-\|\omega\|^2)I+2A+2\omega\omega^\top}{1+\|\omega\|^2}.
$$

The denominator is at least one. The two polynomial factors commute and are transposes, so $R^\top R=I$ and $\det R=\det(I+A)/\det(I-A)=1$. This formula requires neither a square root nor a trigonometric function. A finite generator excludes a half-turn in a single chart. The guarantee holds in real arithmetic. Large finite machine inputs can overflow.

Start with tree products of proper rotations. For each of two updates form a weighted sum of transported neighbor frames. Take the skew part of its product with the current transpose. Multiply the current frame on the right by a Cayley rotation of one eighth of the axial vector of the antisymmetric difference. Each product remains in $\mathrm{SO}(3)$. The finite iteration need not minimize a global synchronization error.

Learned symmetric positive confidences on the active off-diagonal edges are normalized by the square root of the two row masses. With local displacements $v_{ij}$, put

$$
u_{ij}=\tfrac12(Q_iv_{ij}-Q_jv_{ji}),\qquad f_i=\sum_j w_{ij}u_{ij}.
$$

Then $u_{ij}=-u_{ji}$ and $\sum_i f_i=0$ in exact arithmetic. The tridiagonal matrix is $T=I+0.45D^\top C D$, with first-difference operator $D$ and a nonnegative diagonal chain mask $C$. Let $U$ contain the scaled centered probe and feature columns. Here the low-rank weight has been absorbed into $U$. The solved energy is

$$
\tfrac12\operatorname{tr}(X^\top(T+UU^\top)X)-\operatorname{tr}(X^\top f).
$$

Its Hessian is positive definite because $x^\top(T+UU^\top)x\geq\|x\|^2$. The minimizer is unique. The matrix is a regularized tridiagonal and low-rank form. The learned confidences enter the divergence. They do not specify a full learned graph Laplacian.

Prepare $Z=T^{-1}U$ and $W=Z(I+U^\top Z)^{-1}$ by linear solves on the host. The inner matrix is also positive definite. The right-hand side uses one tridiagonal solve $Y=T^{-1}f$ followed by $X_C=Y-W(U^\top Y)$. Multiplication by $T+UU^\top$ verifies this formula. For rank $r$, preprocessing costs $O(nr^2+r^3)$ and application costs $O(nr)$ for three right-hand sides. The small stationary solve belongs to the geometry readout. The pair trunk has no pivot solve.

## 8. Metric projection and fusion

For the live centering operator $H=I-\mathbf1\mathbf1^\top/n$, the metric action uses

$$
G=-\tfrac12 H D^{\circ2} H.
$$

The identity follows by expanding $\|x_i-x_j\|^2$ and cancelling the two norm columns. Predicted distances need not be Euclidean. Thus $G$ can be indefinite. For orders through 512 the operator starts from the complete prior and replaces the active entries. For larger orders it uses a landmark partition of unity and the exact discrepancy on the active entries. The off-support completion is then an approximation.

The basis starts from centered contrasts. Two shifted subspace steps with three-column orthogonalization give a basis $B$. For each basis column $b$, the scale uses the smoothed positive part of $b^\top G b$. These are finite subspace iterations. They do not ensure the three dominant eigenvectors for every input. An orientation score compares the predicted signed volumes with the two coordinate signs.

For D, the centered sample matrix $Y$ also supplies the action $62.5(0.25 YY^\top-0.09H)$. The subspace action has weight 0.75 on this term and 0.25 on the distance action. The prior uses the sample difference with the registered diagonal noise correction. The frame weight is exactly zero in D. The other modes use a learned sigmoid at each vertex and a common norm ratio for the two starts. Center the convex combination after fusion.

For D at the measured orders, twelve complete-distance majorization steps follow the joint refinement. With fixed observed distances $a_{ij}$ and current regularized distance coefficients $r_{ij}$, the scalar objective

$$
\min_s\ \sum_{ij}(s r_{ij}-a_{ij})^2 + 10^{-8}s^2
$$

has minimizer $s=\langle r,a\rangle/(\langle r,r\rangle+10^{-8})$. The model uses the observation-derived prior for $a$. The true ten-dimensional coordinates enter only training loss and independent scoring. The stabilizers distinguish this coefficient problem from exact unregularized minimization over the final Euclidean coordinates.

### Rank falsifier

For any $n$ points in $\mathbb R^3$, the squared distance matrix has rank at most five. It is the sum of two rank-one norm terms and a Gram term of rank at most three. For any nonzero reference squared distance matrix $A$, the best rank-five approximation in Frobenius norm gives

$$
\frac{\|D^{\circ 2}-A\|_F}{\|A\|_F}
\ \geq\ \frac{(\sum_{k>5}\sigma_k(A)^2)^{1/2}}{(\sum_k\sigma_k(A)^2)^{1/2}} .
$$

This lower bound does not require the best rank-five matrix to be a squared distance matrix. The verifier obtains its singular values in binary64, estimates the rank relative to $10^{-9}\sigma_1$ and checks each margin. The inequality is exact. The reported singular values are numerical. D1 uses the mean bound. D2 applies the registered distance limit. D3 uses the same-device Dense distance error.

## 9. Four coupled hypotheses

The continuum well is a positive geometric prior multiplied by $\sqrt{1+a^2}+a$. A uses a calibrated $1.58(\ell+0.05)^{2/3}$ path law with direct-link exceptions. The other observed graph modes use arc and edge-length priors. The short well is $3.0001+4.9998\sigma(b)$, inside $(3,8)$. The log-odds intercept uses the smoothed training frequency of gaps at least 12 with distance below 8. A single intercept is fixed before each run. Pair outputs, the capped mass and the path score adjust these log odds. Local constraints and D use the continuum limit in the refinement.

For posterior $p$ and multiplier $c\in\{0.2,1,4,16\}$ use $cp/(1-p+cp)$ to mix the two target distances. Broadcast the four multipliers in one array. Internal positions have shape $n\times4\times3$. A transpose exposes $4\times n\times3$. The loop index is a refinement step, never a sheet number.

The three Chebyshev steps use a local inverse-distance weight, a global leverage weight and a local constraint weight. A regularized norm controls the radial force. The repulsive term vanishes on prescribed edges. Two oriented incidence stencils encode three-neighbor stars and ladder turns. For a triple $(a,b,c)$ the signed volume is $a^\top(b\times c)/6$. Its three partial derivatives are the cyclic cross products divided by six. The adjoint of the incidence map distributes each derivative to the endpoints. A reflection reverses the volume. A proper rotation preserves it. A correct frame determinant alone cannot prevent a reflected coordinate fit.

The sheet score includes a two-well negative log likelihood, a continuum stress term and a repulsion penalty. With scale $s$ and $\rho(t)=\sqrt{t^2+0.0225}-0.15$, the two-well term is

$$
-\log\big[p e^{-\rho((r-d_1)/(0.45s))}+(1-p)e^{-\rho((r-d_0)/s)}\big].
$$

A shifted log sum evaluates it. Training averages the four coordinate arrays with weights proportional to $\exp(-4E_m)$. Evaluation selects the least energy and takes the first index at a tie. A finite Chebyshev iteration has no general global minimization guarantee for this nonconvex energy.


## 10. Training, evaluation and asymptotic scope

The supervised objective compares pair and coordinate distances. D uses the relative errors on distances and their squares. The other modes use proper alignment, two-well likelihood, local distance error, a volume error and auxiliary terms. The active topology can depend on the input. The loss can read training labels after the input-only forward pass. The host constructor accepts only the feature array, the sample array and the supplied edges. The test target can enter independent scoring only. The scrambling check compares array bytes after permutation or corruption of the coordinates. This is a finite direct test of the implemented data path. It cannot rule out every possible bias in an upstream data source.

For the bounded graph, the factor products cost $O(nr^2+ nKr)$ per channel. Store a reverse slot and an intersection table of size $O(nK^2)$. Once this table is available, the common-neighbor products take $O(nK^2)$. The portable constructor can use $O(nK^3)$ comparisons. A row attention block has $K(K+r)$ scores per vertex and head. At fixed rank, channel count, width, proposal count, depth and sheet count the large-order device representation has linear storage in the order. The factor and intersection terms must both be included when width varies.

The complete support path uses dense products. For orders through 512 some prior, candidate and incidence operations also use square arrays. For larger orders the forward pass uses the bounded chart, landmark columns and sparse corrections. The supervised loss still forms complete distance arrays on the supervised orders. No linear upper bound is claimed for arbitrary-order supervised training, host shortest paths or global all-pair selection. The scaling objective is the mean square of the coordinate array. It measures the forward path and a full parameter gradient followed by one Adam update.

The reported scaling exponents fit $\log t = a+\alpha\log n$ and $\log M=b+\beta\log n$ by ordinary least squares over successful powers of two starting at 2,048. Failed allocations remain explicit. The timing medians exclude the warmup and include device synchronization. The data support empirical fits over finite intervals. They cannot establish asymptotic order by themselves.

## 11. Pair-count controls

For one example let $L$ denote the number of eligible unordered pairs. Let $m,c,h$ denote the numbers of true pairs, calls and hits. Then false positives equal $c-h$, false negatives equal $m-h$, precision equals $h/c$, recall equals $h/m$ and prevalence equals $m/L$. A zero denominator leaves a rate undefined. Pool counts before computing the per-seed rates.

A uniform sample of $c$ distinct pairs has expected hits $mc/L$. Its zero-hit probability is

$$
\frac{\binom{L-m}{c}}{\binom{L}{c}}
=\prod_{j=0}^{m-1}\frac{L-c-j}{L-j}
$$

when $m+c\leq L$, and zero otherwise. For independent examples multiply the individual probabilities. For identical input arrays with one predicted set, replace $m$ by the size of the union of the positive sets for the zero-hit event. Multiply across distinct inputs only. The expected number of hits counted with repetitions still follows by linearity of expectation. Shared inputs can change the distribution without changing this expectation.

## 12. Replayable evidence

The numerical checks use the files below. The sign-off compares their SHA-256 digests with the locked inventory.

| Property | Implementation | Check |
| --- | --- | --- |
| Sample cross-products and input restriction | src/xi/observations.py, src/xi/trunk.py | tests/test_regressions.py |
| Products and compression residual | src/xi/algebra.py | tests/test_jet.py |
| Complete and compact support | src/xi/tiles.py, src/xi/algebra.py | scripts/duality.py |
| Symmetric normalization | src/xi/capacity.py | scripts/gate.py, tests/test_certificate.py |
| Closure and mutual insertion | src/xi/junction.py | tests/test_regressions.py |
| Rational frames and geometry | src/xi/connection.py, src/xi/model.py | tests/test_regressions.py, tests/test_fused.py |
| Reversible stream and subnormal range | base/src/omega | base/tests |
| Transfer and captured optimizer | src/xi/training.py | tests/test_packet.py, scripts/capture_graph.py |
| Scores, rank bound and timing | scripts/measurements.py | scripts/verify_xi.py |
| Partitions and repeated inputs | scripts/partition.py, scripts/audit.py | scripts/verify_xi.py |

From the experiment directory, the commands below reconstruct the evidence without a new cloud job.

~~~sh
.cache/env/bin/python -B scripts/verify_xi.py --precheck
.cache/env/bin/python -B closeout/verify_stopped.py
~~~

