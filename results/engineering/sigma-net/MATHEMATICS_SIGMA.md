# Σ-Net | Mathematical specification

(c) 2026 Vlad-Andrei Pomirleanu

## Observation boundary

The feature map and predictor are functions of the observed record and fixed parameters. They do not use the target. For R1 and R1-Scratch the domain is a word of length $N$ in an alphabet with four symbols. The input is the first four columns of the vertex table. The other fields are deterministic functions of the word. For A, D and R2 the observations are the vertex table, edges and sample field. The first twelve periodic columns are suppressed for A and D. The generator key is excluded.

The input seal covers the full local archives. A loader retains training and validation partitions during development. A separate verified path opens the test partition after the lock. A fixed checkpoint test permutes target rows and replaces each target by a nonfinite array. An additional check removes every other field on the four-symbol path. The byte comparison includes metadata, topology, all preprocessed tensors and every output. This is a finite test. The observation restriction follows separately from the input whitelist in `src/sigma/observations.py`.

## Pair space and anchors

For $N\leq80$ the quotient stores every ordered pair once. For larger orders, a site stores eight pivot columns, the corresponding eight pivot rows and sixteen residual slots. The static slots contain required graph edges outside the pivot set. Six slots per site admit additional edges. The residual support is symmetric and excludes the pivots. A missing entry has a zero mask. The diagonal has a zero mask in both layouts.

Let $F$ be the observed feature matrix after column scaling. The pivot rule starts with $R=FF^\top$. Each step selects the first maximum diagonal element $R_{jj}$ among unused rows. A positive step subtracts $R_{:j}R_{j:}/R_{jj}$. A vanishing residual uses the first remaining index. The code stores the Cholesky columns. The Schur residual is positive semidefinite in exact arithmetic.

Each sample matrix has shape $64\times4$ and includes the inverse square root of the sample count. Every stored pair receives all sixteen entries of $J_{ij}=M_i^\top M_j$. The symbol-only version uses the symbol, neighboring symbols and expected opposite symbols with a fixed cosine basis. The population field in a reference method is reconstructed with its original graph convention.

A pair consists of two vectors of width 32. The site width is 96. Two directional stages use independent banks of forty maps of a 64-channel pair-row mean. A normalized gate mixes these maps. The output modulates the pair field before the contraction and attention operators. There is no parameter padding. The count is the sum of all parameter array sizes. The parity archive contains one gradient array per parameter array.

### Restricted triangle product

For one channel, let $C,V$ denote the two stored crosses, $W=C[P,:]$ and $H$ the values on the residual support $E$. Define

$$
\lambda=\tfrac12\left(\|W\|_F^2/|P|+10^{-4}\right),\quad
G=\arg\min_Z\|WZ-I\|_F^2+\lambda\|Z\|_F^2,\quad U=CG.
$$

Householder reflectors reduce the augmented matrix $[W^\top,\sqrt\lambda I]^\top$. Its thin orthogonal factor has orthonormal columns. Positive regularization gives full column rank. The represented matrix is $A=UV^\top+S$, with $S_{ij}=H_{ij}-U_iV_j^\top$ on $E$ and zero elsewhere. Thus the active residual entries are exact. Regularization allows the reconstructed pivot values to differ from the stored ones.

For any two represented matrices the identity

$$
 A B^\top =
 [U_A(V_A^\top V_B)+S_A V_B]U_B^\top+
 U_A(S_B V_A)^\top+S_A S_B^\top
$$

follows by expansion. The Metal incidence table identifies the common indices for the last term. The row operator evaluates only the two crosses and the residual slots. The second stage reverses the pair orientation. Each direction has sixteen triangle channels. The dense branch uses the full product. For row $i$, $K_{\rm eff}$ is the number of unmasked stored slots. Each product is divided by $\sqrt{\max(1,K_{\rm eff})}$ before the bounded nonlinearity. The row attention excludes the diagonal and all empty keys. A zero mask also removes invalid queries.

### Integer reductions and reversible updates

For a nonzero finite binary32 block define $e=1+\lfloor\log_2\max |x|\rfloor$. The all-zero block uses $e=0$. The integer encoder truncates $2^{30-e}x$ toward zero. It reads the sign, exponent and fraction as integer words. For a subnormal whose highest fraction bit is $k$, the exponent is $k-148$. The lattice step is $2^{e-30}$. The error of one truncation is less than one step. A wide range of magnitudes can still cause loss of low bits.

A sum with fewer than $2^{33}$ terms cannot exceed the signed accumulator range. The masked mean divides the magnitude of the signed integer sum by the live count. An exact tie rounds to the even integer. The output is decoded from the grid without addition of a floating zero. The adjoint uses the real linear mean. For each of the $2(2^{23}-1)$ signed nonzero subnormal words, the exhaustive check uses an exponent band, two equal live values and an excluded value. It checks the raw words after the mean, the sum of one term and both edge permutations.

The edge reversal takes $(i,h)$ to $(j,k)$ when neighbor $h$ of $i$ is $j$ and neighbor $k$ of $j$ is $i$. Padding maps to itself. Uniqueness and symmetry imply $R^2=I=R^\top R$. The derivative of the reversal is its own adjoint. A reverse star sum replaces an unordered scatter. For $D_{ij}=U_i V_j^\top$, the reverse action on $V$ is the product of the reversed residual with $U$. The common-edge kernel uses the same identity twice. The direct dense contraction and directional-derivative checks cover these adjoints.

A shear of the first component has the form $(a,b)\mapsto(a+f(b),b)$ over $\mathbb Z/(2^{64})$. Subtraction gives its inverse for every function $f$ that reproduces the same words. A shear of the other component has the same property. Reverse composition reconstructs the pair state on its fixed grid. The backward pass differentiates the smooth shear functions with a straight-through rule for grid conversion. It is not the derivative of a discrete map. Large-order stages are checkpointed. The device recomputes their internal arrays during the backward pass.

## Observation metrics

### A | Screened elastic response

Let $D$ be the first-difference matrix of the open chain. An edge within an observed run has weight 2.4. Other edges have weight 1. Put $L=D^\top W D$, $T=L+0.02 I$. Let $B$ contain the incidences of the supplied links and of additional bridges. The latter use correlations of the observed block means. The bridge search uses a fixed window and a degree bound of two. Let $K$ contain the positive coupling weights 0.15 and 0.75. Define

$$
 H=(T+BKB^\top)^{-1}T,\qquad
 C=H L^\dagger H^\top .
$$

For every vector $v$, $v^\top C v\ge0$. Both systems are positive definite after the diagonal shift. A centered load $f$ on a chain gives the flow $\sum_{j>i} f_j$ across edge $i$. Division by $W_{ii}$ and a prefix sum give one solution of $Lz=f$. Subtraction of the centroid gives $L^\dagger f$. This proves the covariance action used by the sparse eigensolver. The reference test compares it with an explicit centered Green matrix and a dense inverse. The three leading directions receive weights proportional to the eigenvalues raised to 0.875. The total coordinate norm is $0.89\sqrt{N(16+0.22N)}$.

The target metric combines graph distances with local run lengths, observed chords and bridge lengths. A bounded relative correction and positive compliance modify the springs. Direct sums of weighted relative displacements prevent cancellation between large absolute positions. Short-range exclusion remains active. A final two-step correction acts on separations of at most four. The alignment convention for A permits reflection.

### D | Observed stress and dilation

The registered observation law has ten coordinates, a length scale of 2.5 and independent sample noise of standard deviation 0.3. Let $Z$ be the flattened normalized field divided by two. Compute the ten leading eigenpairs $(s_i,q_i)$ of $ZZ^\top$. For $h=N/(N+208)$ the auxiliary coordinates are

$$
 Y_i=2.5\sqrt{10}\ q_i
     \sqrt{\max\{(1-h)(s_i-0.09)+hN/10,10^{-5}\}} .
$$

Here $Y_i$ denotes a column. Center the rows and let $D_{\rm obs}$ be their distance matrix. The four starting frames use the leading three directions of $Y^\top\operatorname{diag}(\|Y_{j:}\|^{-a})Y$ for $a=0,2/3,4/3,2$. Positive powers use a radial correction. The norm denominator has a positive numerical floor.

Each sheet uses twelve simultaneous complete-graph majorization steps. For the corrected observation metric $d$ and current coordinates $X$ the step is

$$
 B_{ij}=d_{ij}/\sqrt{\|X_i-X_j\|^2+10^{-6}},\qquad
 X^+=N^{-1}(\operatorname{diag}(B\mathbf1)-B)X .
$$

Let $r$ be the ordinary distance matrix after these steps. The dilation $s=\langle r,D_{\rm obs}\rangle_F/\langle r,r\rangle_F$ minimizes $\|sr-D_{\rm obs}\|_F^2$ for $\|r\|_F>0$. This follows by differentiation of a quadratic. A denominator floor protects a degenerate input. The output uses the least observed stress across the four sheets. The final score compares the resulting three coordinates with the original ten-dimensional distances. The squared distance matrix of points in dimension $d$ has rank at most $d+2$ by the identity $r^2=q\mathbf1^\top+\mathbf1 q^\top-2XX^\top$. The rank statement does not give a minimizer of ordinary distance stress.

## Stack ensemble

Use the order A, C, G, U. Give the unordered pairs AU, CG and GU the weights $1.65,3.10,0.88$. Give each other pair weight zero. These dimensionless numbers are model constants. A rung has separation at least four. A maximal ladder of length $l\ge2$ has weight $\alpha \sigma^{l-1}\prod a_{ij}$ with $\alpha=0.055$ and $\sigma=2.8$. Use the product over ladders. Unpaired positions have weight one.

Let $Q_{ij}$ sum all permitted noncrossing structures on the inclusive interval. Let $U_{ij}$ exclude the outer pair. Let $H_{ij}$ denote an open ladder with one or more rungs and no initiation cost. Set $Q=U=1$ and $H=B=0$ on empty intervals. Take $a_{ij}=0$ at forbidden separations. Then

$$
\begin{aligned}
H_{ij}&=a_{ij}(U_{i+1,j-1}+\sigma H_{i+1,j-1}),\\
B_{ij}&=\alpha a_{ij}\sigma H_{i+1,j-1},\\
U_{ij}&=Q_{i+1,j}+\sum_{i<k<j}B_{ik}Q_{k+1,j},\\
Q_{ij}&=U_{ij}+B_{ij}.
\end{aligned}
$$

The first position is free or it initiates exactly one maximal ladder. At the end of that ladder the next interval excludes its outer pair. Induction on the interval length gives a disjoint enumeration. Replace sums by maxima and record the selected branches to obtain the minimum of minus log weight. This is a discrete energy model. It has no temperature calibration.

Temporarily assign an independent weight to each admissible pair. A monomial contains that variable once or zero times. For $Z=Q_{0,N-1}$, the reverse sweep gives

$$
P^{\rm bp}_{ij}=\frac{a_{ij}}{Z}\frac{\partial Z}{\partial a_{ij}},
\qquad u_i=1-\sum_jP^{\rm bp}_{ij}.
$$

Zero weights give zero probability. The sample space is a matching, so the events at a vertex are disjoint. Thus $u_i\in[0,1]$ in exact arithmetic. The implementation uses double precision for the sweep and single precision for the output. Small cases have a separate enumeration test.

### Finite band

For $N\le300$, storage is quadratic and the worst-case time is cubic. For $N>300$, the ensemble changes. Limit each outer span to $j-i<W=96$. Permit a run of rungs with a free interior and disjoint outer intervals. This restriction excludes nested distinct ladders. Set $H_{ij}=a_{ij}(1+\sigma H_{i+1,j-1})$. With $F_0=1$, use

$$F_{j+1}=F_j+\sum_{i<j,\ j-i<W} F_i B_{ij}.$$

Compute prefix ratios in log space. The forward, maximum and reverse recurrences need $O(NW)$ work and storage. This bound applies to the banded partition only. The face and joint sheet calculations on the short public chains use square arrays. The large-order scaling experiment uses the task A graph. It gives no large-order timing for the sheet calculation.

## Oriented boundary cycles

Close the chain with a marked exterior corner. Let $\rho$ be cyclic succession. Let $\iota$ exchange each pair of matched darts and fix each free dart. The cycles of $\rho\circ\iota$ trace the oriented boundaries. If there are $m$ ribbons and $b$ cycles, the surface retracts to one vertex with $m$ loops. Thus

$$
1-m=2-2g-b,\qquad 2g=1+m-b.
$$

For the initial noncrossing diagram, $g=0$ and $b=m+1$. The sum of the boundary classes is zero. Remove the exterior class. Orient each ribbon and record its two signs on the adjacent faces. Call the reduced incidence matrix $E$. The dual graph is connected and has $m$ edges on $m+1$ vertices. It is a tree. Let $T$ contain the signed paths from the exterior to each remaining face. Cancellation along each path gives $ET^\top=I_m$ over the integers. This proves unimodularity. The test also computes the determinant by exact fraction-free elimination.

The thickened surface with boundary has $H_1(\Sigma_0;\mathbb Z)\simeq\mathbb Z^m$. The path functionals give the dual cohomology basis. The closed sphere after capping has trivial first homology. These two surfaces have different boundary conditions. The squared distance of two path rows counts the dual edges on their connecting path.

A chord between distinct arcs of one boundary splits that boundary. The genus stays fixed. A chord between two distinct boundaries joins those boundaries. Then $m$ increases by one and $b$ decreases by one. This adds one handle. Use separate new darts at groove attachments. The genus statement is for a single proposed chord against the base diagram. It does not assert additive genus for a set of simultaneous constraints.

### Proposal rule

Use separation at least twelve. Exclude the rung and its adjacent screw constraints. The core requires free positions on distinct arcs of one face of degree at least three, or of an internal face of degree two with unequal arc lengths. A sibling proposal joins free positions in distinct loops with a common parent. A groove proposal joins a free position to a position on a different boundary of a stem.

For a free position use the distance to the closer corner less one, floored at zero. Use zero at a groove. Denote the two offsets by $c_i,c_j$, the dual distance by $h$, and the capped mass by $S'_{ij}$. The three classes have coefficients $k=1,0.65,0.91$ in the order above. The score is

$$
k(0.11+0.89e^{-0.72(h-1)_+})e^{-0.185(c_i+c_j)}
\frac{0.70+\sqrt{N S'_{ij}}}{\sqrt{1+|i-j|/80}} .
$$

Sort by decreasing score and then by the two indices. Inject selected pairs through the same masked slots at both sides of the dense threshold. Zero-weight enrichment uses only the input-derived ranking. The fitted sheet order uses the posterior on eligible proposals. Greedy disjoint extraction has no claim of maximum total weight.

## Symmetric capacity projection

Let $u\ge0$ and let $K=AB^\top$ have nonnegative factors. Mask zero capacity rows on both sides. Use a five-position window with opposite offsets for the two factors. Starting with $c=\mathbf1_{u>0}$, repeat the two divisions four times with $\varepsilon=10^{-8}$.

$$
r=u/(\varepsilon+Kc),\qquad c=u/(\varepsilon+K^\top r).
$$

Write $Z=\operatorname{diag}(r)K\operatorname{diag}(c)$ and $S=(Z+Z^\top)/2$. The alternating updates alone give no row bound on $S$. Use

$$
t_i=\min\{1,u_i/(\varepsilon+\sum_j S_{ij})\},\qquad S'_{ij}=t_iS_{ij}t_j.
$$

For every row, $0\le \sum_jS'_{ij}\le t_i\sum_jS_{ij}\le u_i$. Symmetry is preserved. Neither marginal equality nor convergence to a transport optimum is required. Multiply the rows of both scaled factors by $t$. This gives the same product after symmetrization. A dense reference has the identical cap. Rounding error is tested separately.

### Four-sweep counterexample and integer certificate

Use 16 rows, eight channels, $u_i=1/2$ and zero-based indices. Let $a(i,k,b)$ be zero outside the row range. Otherwise use 1000 if the predicates $i<b$ and $k<4$ agree. Use one elsewhere. Take

$$
K_{ij}=\frac1{4000000}\sum_{k=0}^7\sum_{d=-2}^2 a(i+d,k,8)a(j-d,k,12).
$$

Use the integer scale $s=10^{30}$. The kernel has exact integer entries after multiplication by $s$. Start with both endpoints equal to $s$. For each positive denominator interval $[L,H]$ in units of $s^{-2}$, store the endpoints $\lfloor s^3/(2H)\rfloor,\lceil s^3/(2L)\rceil$. Positive multiplication preserves endpoint order and reciprocal reverses it. These directed divisions enclose the exact iterate by induction. Sum the products at the two endpoints and divide by $2s^3$ for the symmetric row mass. Row six exceeds $0.5198>1/2$. Replay `scripts/capcheck.py` with `interval()`. The qualification record stores both integer endpoints. The verifier regenerates them.

## Three-dimensional sheet dynamics

### Screw and orientation

For rung $k$ use two points
$$
(R\cos(k\theta+\phi_t), R\sin(k\theta+\phi_t), hk+z_t),
\qquad t\in\{0,1\}.
$$
Use $R=11.543765698667173$ Å, $\theta=0.4537589640535134$ radians and $h=2.8$ Å. Use $(\phi_0,z_0)=(0,0)$ and $(\phi_1,z_1)=(1.23690148101011,-7.095760346157815)$ in radians and Å. Both axial rise and angular increment are positive. The second strand runs in reverse index order. Squared cross-strand lengths at offset $s$ are $2R^2(1-\cos(\phi_1+s\theta))+(z_1+sh)^2$. Substitution gives 15.15, 13.25 and 17.80 Å at sequence offsets 0, +1 and −1. The within-strand step has length 5.9 Å.

Distances are invariant under the entire orthogonal group. Unequal offsets specify registry. They cannot distinguish a global reflection. The oriented template, a proper rotation fit and signed volume torques supply chirality. At a three-neighbor star the triple product $a\cdot(b\times c)$ changes sign under reflection. Its three derivatives are the cyclic cross products. The central derivative is minus their sum. The implementation uses scaled vectors and a bounded learned target. The screw ablation disables both the asymmetric template and the volume update.

### Training and force law

At separation at least twelve, let $H$ and $T$ count positive and eligible training pairs. The prior log odds are $\log((H+1/2)/(T-H+1/2))$. The positive event is a distance strictly below 8 Å. Equal-weight positive and negative logistic terms fit the residual log odds. The deployed field restores the prior. This is a prior correction. It does not certify calibration. The short head $5.8+1.9998\tanh(z/2)$ stays inside $(3.8,7.8)$ Å. The long head modulates the observation prior.

For $\rho(z)=\sqrt{z^2+0.0225}-0.15$ and $l=5.9$ Å use the smoothed Laplace energy up to an additive constant

$$
F(r)=-\log\left[\frac{P}{0.45}\exp\left(-\rho\left(\frac{r-d_1}{0.45l}\right)\right)
 +(1-P)\exp\left(-\rho\left(\frac{r-d_0}{l}\right)\right)\right].
$$

Use the log-sum-exp identity. For an eligible expansive long spring multiply the far-field coefficient by $1-\min(0.99,0.87u_iu_j+0.95\,\mathbf1_{\rm active})$. Retain the short-range steric term proportional to $(3.6/r-1)_+$ on all nonbonded pairs. Regularize the denominator at zero. The force update is a preconditioned heuristic. It need not decrease the final energy at every step.

### Conditional empirical odds

For each active edge use 22 covariates and a constant. These covariates describe proximity to an end, distance to a matching edge, terminal rungs, branch incidence, corner depth, stem membership, openness, degree, initial and prior distances, proposal score, scaled mass, sequence gap, dual separation and the three proposal classes. The exact column order is in `src/sigma/conditioning.py`. The support includes no target-dependent edge.

Fit a conditional offset on the training support. Repeated inputs have total weight one per input before edge expansion. Give every edge of record $r$ the weight $w_r=1/m_r$ for multiplicity $m_r$. Center each nonconstant column and divide by its standard deviation with a lower limit of 0.1. Let $a$ be the log ratio of weighted positive to weighted negative counts. For standardized rows $z_e$ minimize

$$
\sum_e w_{r(e)}\{\log(1+\exp(a+z_e^\top b))-y_e(a+z_e^\top b)\}+8\|b\|_2^2.
$$

The Hessian is a positive semidefinite weighted Gram matrix plus $16I$. This gives a unique minimizer. Use a numerical limited-memory quasi-Newton fit. If one class is absent, use zero correction. Fold the centering and the difference from the global log odds into the intercept. The correction has 23 saved scalars. Add the clipped correction in $[-4,4]$ to the global log odds. Mix the resulting log odds with the geometric head in proportions 0.85 and 0.15 on active edges only. The first update clock includes the fit. There is no refit during validation, ablation or test inference. The shared optimizer updates the original 749,184 network parameters.

### Elimination and hinge

Write $T=I+\lambda L_{\rm chain}$ and $U$ for the selected incidence columns scaled by $\sqrt\mu$. The chain Laplacian is positive semidefinite. Thus $T$ and $W=T+UU^\top$ are positive definite. The sheet solve includes the cooperative rungs with $(\lambda,\mu)=(1.8,4)$. Solve the tridiagonal system for $Z=T^{-1}U$. Multiplication by $W$ verifies

$$W^{-1}=T^{-1}-Z(I+U^\top Z)^{-1}Z^\top.$$

For sheet $m=0,1,2,3$ let $A_m$ contain the first $m$ disjoint contact differences. Pad with zero columns. Let $b$ be the vector change needed for each difference to attain its short length without a change of direction. Minimize
$$\tfrac12\operatorname{tr}(Y^\top WY)+\tfrac1{2\delta}\|A_m^\top Y-b\|_F^2,\qquad \delta=0.042.$$
The normal equations give $Y=W^{-1}A_m(\delta I+A_m^\top W^{-1}A_m)^{-1}b$. Extra diagonal regularization on a zero column leaves this result unchanged. The solver applies a gain of 0.62 to the extension.

For each rigid body use a common pivot, translation and rotation. With $Qv=q\times v$, the rotation is $I+2(Q+Q^2)/(1+\|q\|^2)$. This equals $(I-Q)^{-1}(I+Q)$. Skew symmetry gives orthogonality and the continuous path from $q=0$ gives determinant one. Thus any two points in one body preserve distance in exact arithmetic. Linkers can move independently. Vectorize nine updates over a tensor of size $4\times N\times3$.

Use unordered sums. The sheet energy is $0.35$ times weighted local squared strain plus $1.6$ times squared nonbonded penetration, $0.10/N$ times the sum of eligible mixture energies, and the active binding terms. Each binding term is $0.62(r-d_1)^2-3.3-0.85e$, with prior-subtracted log odds $e$ clipped to $[-2,3]$. Use numerical lengths in Å. Training uses a soft choice with temperature 0.5. Inference selects the first minimum. The synthetic veto is one geometric counterexample to forced acceptance. No universal rejection guarantee follows.

## Squared-distance certificate

For every centered $N\times3$ matrix $X$, set $z_i=\|x_i\|^2$. The squared-distance matrix is $z\mathbf 1^\top+\mathbf 1z^\top-2XX^\top$. Its rank is at most five. For the target squared-distance matrix $D$ with singular values in decreasing order, the Frobenius rank bound gives

$$
\frac{\|D-\widehat D\|_F}{\|D\|_F}
\ \ge\ \frac{(\sum_{k>5}\sigma_k(D)^2)^{1/2}}{\|D\|_F}.
$$

Apply this bound separately to each label. The observed rank uses a threshold of $10^{-9}\sigma_1$. The numerical violation tolerance is $10^{-10}$. No corresponding claim for the unsquared distance follows from this argument.

## Scope of verification

The integer determinant, interval enclosure, capacity inequality and rigid motion identity have exact arithmetic statements. The checks for floating-point parity, speed, contact detection and out-of-sample accuracy are finite measurements. All three execution paths use the same host observation map. Backend parity compares the recorded floating-point paths on the specified cases. It gives no uniform error bound over all inputs or all fitted states.

(c) 2026 Vlad-Andrei Pomirleanu
