# Θ-Net v3 | Mathematical specification and proof obligations

(c) 2026 Vlad-Andrei Pomirleanu

## Scope and notation

A section has \(N\) vertices. A leaf consists of 64 consecutive vertices, with an optional shorter final leaf. A tile is a union of consecutive leaves. Its maximum width is \(B=4096\). The finite benchmark chart accepts at most 512 sites. Its support is dense up to 80 sites. Above 80 it uses paired pivots and a residual graph. The large-order chart uses a graph-conditioned section with exactly 16 logical slots. Both charts map the same registered parameter arrays to coordinates. Their local operators, objectives and inputs differ.

The integer identities below hold for the specified domains. The floating-point statements are error bounds or finite tests. Timing, energy ranking on unseen chains and fitted accuracy require measurements. The archive separates these three kinds of evidence.

## I. Vertex germs and a dyadic lattice

### Endpoint pullback

At vertex \(i\), store a germ \(\psi_i\) with three coordinates, a parent, eight distance labels, four sorted residual neighbours, four reverse indices, packed edge classes, a run index, a dyadic scale and two site bytes. The compile-time check in [germ.h](src/theta3/germ.h) fixes its size at 64 bytes. Two bits per slot encode four edge classes. The contour and endpoint tests supply additional incidence predicates.

For a logical slot \(s\) let \(j=c(i,s)\). The first eight columns use the global pivot array. The next four use the first four valid leaf offsets. A missing offset yields a null edge. The final four use the stored residual neighbours. For a global pivot \(p_s\) use the stored distance \(d_{is}\). For every other valid endpoint the path proxy is

\[
 D_{ij}=\min\{|i-j|,\min_{0\leq k<8}(d_{ik}+d_{jk})\}.
\]

The base path on a generated graph allows unit and width-\(w\) jumps. With \(|i-j|=aw+r\), a shortest route costs either \(a+r\) or \(a+1+w-r\) when the extra jump is feasible. A turn at a finite boundary can exclude the second route. The generator checks the two orders of the turn. All generated distance labels fit in 16 bits. Ribbon geometry has its own contour and chord predicates.

Each field has the form
\[
 e_{is}=\Phi(\psi_i,\psi_j,\tau_{is}).
\]
Here \(\tau\) holds the slot index, the chart and its boundary convention. The relative coordinate, signed gap, parent difference, link class, prior, local stiffness and four injection entries need no other vertex state. A null or diagonal edge has zero input and injection. The prior and local scalar use the same guarded branch in both implementations. There is a second expression of the scalar formulas in [reference.h](src/theta3/reference.h).

For the difference coordinates, the ordinary graph coboundary is \((\delta^0 f)_{ij}=f_j-f_i\). It telescopes around an oriented triangle. The full nonlinear endpoint map contains symmetric distances and a constant channel. A nonzero symmetric distance cannot itself be an alternating real coboundary. The exact claim about all channels is **recoverability from endpoint data**. This distinction also prevents an invalid inference of \(\delta^1\delta^0=0\) for the learned nonlinear transport.

**Certificate.** For the two finite orders, a CPU comparison uses a byte comparison of each complete scalar result. The Metal comparison sets a nonfinite sentinel on any change of the 30 field words. The host rejects a sentinel. These comparisons use the same intrinsic arithmetic on each device. The device does not need to agree bit for bit with a different library's transcendental functions. One audit slab has at most 4,096 rows.

### Orthogonal rotation and coding

Let \(H_1=(1)\) and \(H_{2m}=\left(\begin{smallmatrix}H_m&H_m\\H_m&-H_m\end{smallmatrix}\right)\). By induction, \(H_m^T=H_m\) and \(H_m^2=mI\). Put \(U=H_{64}/8\). For four input columns \(M_i\), write \(A_i=UM_i\). In the reduced chart retain the first 16 Walsh components. This is the coisometry obtained by summing the four 16-entry quarters, multiplying by \(1/2\), and applying \(H_{16}/4\). It loses the orthogonal complement.

Choose a positive power of two \(s_i\) representable in binary16. Round \(A_i/s_i\) to nearest with ties to even. Enlarge the scale if necessary so that all codes are in \([-127,127]\). On finite floating inputs the implementation uses an upward dyadic bound for \(\max|A_i|/127\). The generated samples use exact signed integers and compare the rounded integer peak. In that case the input unit is \(2^{-8}\) and the rotated unit before the final shift is \(2^{-11}\). The site counter determines every sample without a shared random state.

For a stored pair of four-column lattices,
\[
 J_{ij}=(s_i s_j) Q_i^T Q_j,\qquad
 |(Q_i^T Q_j)_{ab}|\leq64\cdot127^2=1{,}032{,}256<2^{20}.
\]
Thus any order of exact signed products and 32-bit additions gives the same integer. Conversion to FP32 is exact for this range. Multiplication by the common dyadic scale is exact when the exponent is representable. Metal uses integer vector products, the CPU uses the signed dot intrinsic, and SM75 uses four signed bytes per dot instruction.

The code does not exactly preserve a general real Gram matrix. For \(E_i=s_iQ_i-A_i\), the entry error is at most \(s_i/2\). The Frobenius error of the Gram matrix is bounded by
\[
 \lVert A_i\rVert_F\lVert E_j\rVert_F+
 \lVert A_j\rVert_F\lVert E_i\rVert_F+
 \lVert E_i\rVert_F\lVert E_j\rVert_F .
\]
The reduced chart also discards a projection residual. Cross-device integer identity refers to identical stored codes. The Turing verifier must run on that device to establish its empirical result.

The scale is inside the 64-byte germ. Charging it once gives 320 bytes per site with 64 modes, or 128 bytes with 16 modes. The fluctuation portion alone occupies 258 or 66 bytes respectively.

## II. Boundary elimination and the terminal pullback

### A closed support algebra

Write the fiber as 16 slots of 32 real components, paired into eight packed rows. The transpose exchanges two 16-component halves on each of the 12 anchor slots. On a residual slot it reads the reciprocal slot at the other endpoint. The reciprocal map is an involution by construction. A missing slot carries zero. Consequently \(T^2=I\) on the supported field and \(T^*=T\) for the counting inner product.

For an integer character \(c_h(i,j)\) with range \([-3,3]\), the triangle coordinate for a global pivot \(p_s\) is
\[
 \sum_{k=0}^{7}c_h(i,p_k)c_h(p_k,p_s).
\]
The second factor occupies a replicated 8 by 8 by 16 FP32 cross, exactly 4,096 bytes. The leaf version sums over at most four offsets in the current leaf. A residual contraction sums over the common neighbours of two sorted lists of length at most four. Each product has magnitude at most 9. The global sum has magnitude at most 72. Each residual sum has magnitude at most 36, so a signed byte is sufficient. Four residual slots times eight coordinates require 32 bytes per vertex. These identities apply to the prescribed character algebra. An arbitrary dense triangle with unrestricted third sites need not factor this way.

### Two-pass identity

1. On the first visit, evaluate the four residual slots and write their stage-zero terminals and wedge summaries. The generated pivot cross is shared by all tiles.
2. On the second visit, regenerate each anchor from its endpoints. Transpose the regenerated halves. Read the reciprocal residuals from the halo. Evaluate the second stage, the head and the coordinate loss.
3. For a supervised section, differentiate the heads before reusing the arena. Undo the terminal shears in reverse order. Transpose their cotangents by the same permutation. Regenerate the input panel for the owning endpoints. Accumulate the cotangent for the shared conditional coefficients.
4. Apply the derivative of the graph-conditioned coefficient map once to the summed cotangent. Update all registered parameters with Adam.

To prove equality, partition the first-stage rows into anchors and residuals. Every regenerated anchor has the same operands in the same arithmetic order as its materialized value. Every residual read has the unique reciprocal source. This gives equality of the complete transposed input to stage one. The second stage and the head are row functions of those inputs and the same leaf context. The conclusion follows by substitution. The claim concerns the full-width 32-bit halo. In the 16-mode inference chart the halo uses signed 16-bit words and one exponent per packed row. Rounding at spacing \(2^{-13}\) adds at most \(2^{-14}\) per component before the next stage.

The finite slab oracle materializes each first-stage slab in a temporary unlinked stream. It keeps at most one bounded slab in memory. Its derivative reconstructs the forward slopes independently of the inverse. The tests compare the three tile widths with this oracle at 4,160 and 8,255 sites. The latter ends with a leaf of 63 sites. A separate 256-site CPU calculation differentiates a direct, unrolled expression. These checks cover one full section and the complete parameter pullback. They do not prove equality between the large-order chart and the different finite benchmark solver.

### Signed modular shears

For a fixed conditioning field define \(S_f(q,p)=(q,p+f(q))\) and \(R_g(q,p)=(q-g(p),p)\) in \(\mathbb Z/2^{32}\mathbb Z\). Their inverses change the sign of the addition. This is a permutation for *any* deterministic integer increments. For differentiable real lifts with symmetric increment Jacobians the shears also preserve the canonical two-form. Rounding makes the actual map a discrete permutation. Its training derivative is the specified straight-through derivative of the real lift.

The grid spacing is \(2^{e-24}\). At unit scale, the signed range is \([-128,128-2^{-24}]\). The native section begins within one unit. Each kick has magnitude at most 0.45 and each drift at most 0.68. Before a half exchange, four outward-rounded steps obey the following separate envelopes.
\[
 |p|\leq 2^{24}+4(\lceil .45\,2^{24}\rceil+2),\quad
 |q|\leq 2^{24}+4(\lceil .68\,2^{24}\rceil+2).
\]
An exchange can change which envelope applies to a half. Using the larger increment for either half at every step gives a common bound of 62,411,252 words, leaving 2,085,072,395 positive words. The separate finite chart uses a tied-transpose drift divided by at least the maximum absolute row sum of its matrix on the supported parameter range. Its component magnitude is at most one in real arithmetic. Even the looser five-unit envelope fits in the signed grid. The bit-level inverse test also checks the actual finite integer states.

Recovering the state is exact in the matched grid. The cotangent uses \(1-\tanh^2\) at the recovered arguments, with the discrete rounding decisions fixed. The same convention applies to the materialized comparison. A new arbitrary precision, input range or matrix gain requires a new bound.

### Residency account

| Per-site term | Full training | Reduced forward |
| --- | ---: | ---: |
| Germ and codes | 320 B | 128 B |
| Reciprocal terminals | 512 B | 258 B |
| Wedge summaries | 32 B | 32 B |
| Coordinates | 12 B | 12 B |
| Leaf context, complete leaves | 4 B | 4 B |
| Target and per-site loss | 16 B | 0 B |
| Total before fixed buffers and padding | 896 B | 434 B |

Two reusable 4,096-row arenas require \(2\cdot4096\cdot1024\cdot4=33{,}554{,}432\) bytes. Each is 16 MiB. The ledger also charges the compact chart, aligned resources, shared coefficients, cross, readout workspaces, Core ML backings and runtime arrays. The zero-allocation counter covers the native Metal buffer reservation function during an application. Framework objects, temporary command encoders and host bookkeeping are outside this counter. The separate resident and device measurements cover their observed memory cost.

An order \(N\) has \(N^2\) ordered index pairs and \(N^3\) ordered triples when indices can coincide. These cardinalities describe the implicit domain. The algorithm evaluates the selected contractions. Its work is linear in \(N\) at fixed tile, degree, width and mode count, apart from the ribbon convolution and corridor construction.

## III. Orthogonal factorization and sliced matrix products

The normalized Sylvester matrix obeys \(U^2=I\). Hence for a 64-wide section,
\[
 XW=(XU)(UW).
\]
The six binary butterflies use one exchange between the two registers of each lane and five XOR exchanges between the 32 lanes. The butterfly needs no shared array. Shared staging for matrix inputs is a separate step. In the folded calculation the two weight panels are rotated and split once per section application.

In the finite chart a bank first maps eight independent blocks of width eight. A perfect shuffle exchanges the block and within-block indices. A second block diagonal mixes them. The 24 bank outputs are combined by a site-dependent gate. Ignoring the small gating and rotation terms, a former pair of dense 64 by 2,496 maps used \(2\cdot64\cdot2496=319{,}488\) scalar products per site and stage. The two block diagonals use \(2\cdot24\cdot8^3=24{,}576\). This is a factor of 13 in these products. This ratio says nothing by itself about whole-step speed.

Across two stages the change releases 589,824 matrix entries. Two 71 by 4,096 dictionaries use 581,632 entries. The gauge matrix has 4,096 entries. The remaining node, edge, shear, attention and head weights bring the trainable count to 748,160. The [complete count](protocol/parameters.json) also charges numeric calibration fields, configuration switches, timing cadence, optimizer controls and the fixed lift.

For a scaled rotated operand \(A\), form \(A_h=\mathrm{fl}_{16}(A)\) and \(A_l=\mathrm{fl}_{16}(A-A_h)\). Form the corresponding pair for \(B\). The three products use half inputs and FP32 accumulation,
\[
 C_3=A_hB_h+A_hB_l+A_lB_h.
\]
Write \(E_A=A-A_h-A_l\) and \(E_B=B-B_h-B_l\). Before product rounding,
\[
 AB-C_3=A_lB_l+E_AB+(A_h+A_l)E_B.
\]
This gives a norm bound by the triangle inequality and submultiplicativity. The omitted low-low product, slice residuals and FP32 reduction error remain. An orthogonal change of coordinates cannot give a uniform relative error bound near a cancelling product.

The finite kernel rescales each operand by a power of two using its peak. When the exponent clamp is inactive the largest scaled magnitude is at most 1,024. The row sum of absolute values of \(U\) is 8. Therefore the rotated peak is at most 8,192, below the binary16 finite limit of 65,504. The stream uses a fixed power-of-two factor of 32 on bounded inputs and conditional panels. The tested range includes isolated spikes through \(2^{19}\), amplified columns and small amplitudes. The independent matrix reference uses double precision. The matrix error uses the relative Frobenius norm. An auxiliary BF16 Gram contraction evaluates squared distances. Its output is a diagnostic.

**Parity.** At each of the initial and fitted states, 14 observations have six ordered pairs of local implementations. Thus there are 168 comparisons. For every output and gradient array the error is the largest absolute difference divided by the largest absolute reference entry. A zero reference requires identical zeros. Integer fields require equality. Two executions of each capture also have to agree byte for byte. The fitted checkpoint comes from one interleaved sequence of 160 updates on training observations. Reusing the checkpoint avoids an extra fit when checking a change of arithmetic.

## IV. Orientation, recruitment and long spans

### Odd local volume

For consecutive paired rungs \((u,v),(u+1,v-1)\) define
\[
 V_{uv}=\det[x_{u+1}-x_u,\; x_v-x_u,\; x_{v-1}-x_v].
\]
The full scalar triple product is used, without a division by six. Translation cancels. Multiplying all points by an orthogonal matrix \(R\) multiplies the determinant by \(\det R\). Consequently proper rotations preserve its sign and a mirror changes it. Two stems also supply a centroid displacement and the two screw axes. Their triple product has the same transformation law. Four landmarks give a torsion term when no stem is present.

The local sum is compared with the sign of a reference two-rung screw. The value 218 Å³ sets the normalization scale. The magnitude depends on the geometry. Degenerate or oppositely signed rungs can cancel. The vote routine keeps valid local triples even if fewer than three rigid stems are available. The final choice also uses learned local and coarse costs. Synthetic mirror recovery is a test of the orientation statistic with planted stems. It cannot certify the reflection fraction of a predicted, possibly incorrect support.

### A finite population of contacts

Take upper-triangular pairs with contour separation at least 12. The geometry mask and current support determine the live set. On that set use
\[
 z_{ij}=\frac{h_{ij}-\operatorname{median}(h)}
                  {\operatorname{median}|h-\operatorname{median}(h)|+10^{-5}}.
\]
The implementation clips the normalized field to \([-12,12]\), adds a calibrated bounded feature score, and multiplies by
\[
 \bar\tau_{ij}=\frac{1}{|P|}\sum_{p\in P}
 \sigma\left(\frac{d_{ip}+d_{pj}-d_{ij}}{.22(d_{ij}+5.9)}\right).
\]
For a triangle with sides \(a,b,c\), \(16A^2=(a+b+c)(-a+b+c)(a-b+c)(a+b-c)\). The last factor is twice a semiperimeter slack. The sigmoid uses that factor for one choice of side. It is a soft feasibility weight. Checking all three inequalities or a full distance-matrix determinant is stronger.

Neighbour agreement contributes to the score of a three-by-three patch. At each of three iterations take the highest available score. Exclude a two-site band about each selected endpoint in either orientation. Two surviving centres then differ by at least three indices at their endpoints. Their radius-one patches are disjoint. The procedure takes up to three patches even when every score is negative. An empty residual set cannot supply a new patch.

For each family, group the training words by observed symbols. Stratify by length at 85 sites. Split the groups over five folds. A weighted regularized logistic fit estimates the field on the other four folds. A conditional log score selects the strength. The 97th percentile of positive radial work plus a four-spring allowance sets a binding reward. Refit the field on the training groups. The [calibration record](protocol/contacts.json) contains the fold sizes, positive counts and coefficients.

On sheet \(s\) the first \(s\) enabled patches supply the columns of \(C_s\). In the projected closure the response has the form
\[
 L_s=K^{-1} C_s(C_s^TK^{-1}C_s+\rho I)^{-1}.
\]
Here \(K\) is a positive contour stiffness with ridge and \(\rho>0\). The final update uses the difference between the current lever and its target radial length. The four-sheet energy combines local strain, exclusion, the far field and the enabled dipole terms. A calibrated reward favours plausible closures. A high strain or clash cost can still make sheet zero optimal. Geometry alone cannot ensure that a true contact beats sheet zero on an unknown label.

### Hankel contraction

For symbols \(x_u\) encoded by four unit columns and scalar amplitudes \(a_u\), put \(f_k(u)=a_u x_{uk}\). The generating polynomial \(F_k(t)=\sum_{u=0}^{N-1}f_k(u)t^u\) gives
\[
 [t^s]\,F(t)^TW F(t)=
 \sum_{u+v=s}(a_ux_u)^TW(a_vx_v).
\]
A zero-padded real transform of length at least \(2N-1\) recovers the linear convolution. There is no complex conjugation in the spectral product. The zero and Nyquist entries use separate real products. The native implementation uses double precision and the vDSP packed-real normalization. The identity is exact in polynomial arithmetic. The numerical test compares the transformed sums with a direct calculation.

The convolution costs \(O(N\log N)\) time and \(O(N)\) storage. Anti-diagonal density is not a unique decomposition into paired spans. The subsequent corridor search uses the density, the observed letters and a finite band. The planted check compares the reported involution with the two hidden boundary stacks. It counts 18 plus 15 prescribed pairs. The four-sheet fold includes cell-based exclusion, energy evaluation and selection.

## V. Curvature readout, gauge and hardware schedule

Let \(\theta\) be the current weights, \(E\) the exponential average, and \(v\) the uncorrected second Adam moment. With stabilized population standardization set
\[
 t=\log(v+10^{-16}),\quad z=(t-\bar t)/\sqrt{\operatorname{mean}((t-\bar t)^2)+10^{-12}},
 \qquad \lambda=-.20+1.20\sigma(z).
\]
First compute \(\theta+\lambda(E-\theta)\). For arrays of order at least two, restore each last-axis norm to the corresponding norm of \(E\) using a squared-norm stabilizer of \(10^{-25}\). The second moment is a diagonal curvature proxy. No Hessian eigensystem is evaluated. There is no readout on an ordinary benchmark update between checkpoints. Each actual readout takes time and is measured.

For row activations the product of adjacent factors is \(AB\). Let \(C\) be a positive diagonal matrix of powers of two. The transformation \(A\mapsto AC^{-1}, B\mapsto CB\) preserves the product. If an individual parameter changes by a factor \(s\), transport its first moment by \(1/s\), its second moment by \(1/s^2\), and its average by \(s\). This follows by the chain rule. The power is clipped to the interval from -2 to 2. The period is 100 updates. Floating-point invariance assumes no exponent-range failure. The identity gives no claim that future Adam steps follow the same path.

The synchronous Apple path uses Metal for the two transport visits and the tensor contractions. The CPU makes the germ stream, the global Schur section and a signed Schoenberg spectrum. It also builds the per-leaf Morton and contour histograms. During the tile sweep the CPU samples at most 128 sites per tile. A BNNS activation precedes a BLAS Gram product. A deterministic counter samples each next pivot in proportion to the nonnegative residual diagonal. A rank-eight Schur factor and a centered eight-point LAPACK spectrum provide auxiliary residual and negative-spectrum checks.

The optional Core ML path computes a fixed orthogonal 16-channel pointwise lift. It uses two input buffers and two output backings. While Metal runs on tile \(t\), the CPU and Core ML can read the next germ block. The encoder waits for the required next output. The implementation measures actual intersections of host intervals with completed GPU command intervals. Core ML device preference, dispatch overlap and physical matrix-unit occupancy are different observations. Accelerate chooses its own microkernels.

The SM75 suite shares the integer inputs, transport formulas, conditional panel shapes and objective. The fixed Schur frame makes the generated graph reproducible between machines. The native Turing path must check the generated germs, integer contractions, both checkpoint states, repeat equality and live memory. A successful CPU transport check alone cannot certify Turing hardware.

## Additional certificates and scoring

The signed subnormal domain has \(2(2^{23}-1)=16{,}777{,}214\) nonzero patterns. The sweep checks their bit patterns through the registered finite readout. The normalization witness uses directed integer endpoints with unit \(10^{30}\). It exhibits a finite untightened row interval above one half and checks all 16 capped upper endpoints against one half. See [the integer construction](tests/interval.py) for the recurrence.

For D, the squared Euclidean distance matrix of points \(X\in\mathbb R^{N\times3}\) is
\[
 d^2(X)=r\mathbf 1^T+\mathbf 1r^T-2XX^T,\qquad r_i=\lVert x_i\rVert^2.
\]
Its rank is at most five. For target singular values \(\sigma_k\) in descending order the relative squared-distance error is bounded below by
\(\sqrt{\sum_{k>5}\sigma_k^2/\sum_k\sigma_k^2}\). The test allows \(10^{-10}\) absolute numerical slack. The headline distance error uses the unsquared matrix.

For each cluster of identical R1 inputs, form the union of the positive pairs. If \(q\) calls are made among \(L\) eligible pairs with \(P\) positives, the expected uniform hit count is \(qP/L\). Aggregate \(2\sum h/(\sum q+\sum P)\) for micro-F1. Resample whole input clusters with all three predictions attached. Report the 2.5th and 97.5th percentiles over 10,000 replicates, with both raw and excess F1. The seed spread and this paired sampling interval answer different questions.
