(c) 2026 Vlad-Andrei Pomirleanu

# Mathematics of Θ-Net v4

## 1. Observation and reference spaces

Let \(G=(V,E_c,E_r)\) be a graph of \(n\) measured sites. A restraint has endpoints \(i,j\), length \(d_{ij}\geq0\) and mass \(w_{ij}\geq0\). The observation \(O\) includes descriptors and permitted ranges. The reference \(Y\) is stored separately. The reconstruction has the form

\[
 X_\theta(O)=\mathcal P_O\left(X_0(O)+2s_O\tanh\left(\tfrac12 F_\theta(O,X_0(O))\right)\right).
\]

Here \(X_0\) is a geometric initializer, \(s_O\) is a physical length and \(\mathcal P_O\) enforces the task restraints and orientation rule. On R1, the correction is transported into each candidate by orthogonal alignment of the corresponding initializers. The reconstruction entry accepts no reference coordinates. For the scrambling certificate the acquisition map is held fixed. This matters when an instrument model obtains a noisy range from a physical reference.

The common site vector has 32 real components. Eight describe the physical system. Two groups of eight describe local and nonlocal restraints. These summaries include degree, range, dispersion and signed displacement residuals. The last eight describe the current section and chain size. Each column is centered, divided by \(\sqrt{\operatorname{var}+\smash{10^{-4}}}\), clipped to \([-6,6]\) and transformed by the inverse hyperbolic sine. The final coordinate also has a fixed offset of one half. Scalar-vector comparisons replace all frame-specific components by invariant radial data.

## 2. Reciprocal comparisons and fluctuation lattice

The four reciprocal ports first accept local edges, then observed long edges, then unused local edges. Two spare ports may form a contour comparison. A final incompatible pair of ports can replace an existing edge by two reciprocal comparisons. Each operation preserves symmetry and excludes loops and duplicate neighbors. This last operation contributes no distance restraint. The comparison graph and the measurement graph have different roles.

Each site has eight groups of 32 fluctuations. They are the site descriptor, its neighbor-mean difference and six centered descriptor differences at dyadic contour offsets \(1,2,4,8,16,32\). Endpoints use clipped indices. Reshape these into \(M_i\in\mathbb R^{64\times4}\). Write \(H\) for the Sylvester matrix of order 64, \(U=H/8\) and \(Z_i=UM_i\). Then

\[
 H^\top H=64I,\qquad U=U^\top,\qquad U^2=I .
\]

Let \(s_i=2^{\lceil\log_2\max(\|Z_i\|_\infty/127,2^{-22})\rceil}\) and \(Q_i=\operatorname{round}(Z_i/s_i)\). The storage is 256 signed bytes and one binary16 power of two. For a represented vector, the coordinate rounding error is at most \(s_i/2\) in the transformed frame. The prequantization transform is orthogonal. Quantization introduces approximation.

The 16 entries of \(Q_i^\top Q_j\) are integer dot products. The magnitude of every partial sum is bounded by \(64\cdot127^2=1,032,256<2^{31}\). Arm dot instructions and the portable four-byte contraction therefore use the same integer sum. The local certificate compares the complete quantized arrays and the rescaled contraction against independent array arithmetic. The SM75 assertion awaits a device run.

The residual frame includes the common-neighbor count and products of the two incident similarities on each wedge. An intersection of two sorted four-element rows suffices. No global pair table appears in this operator.

## 3. Conditional pivots and signed extension

Augment \(e_i\) by a constant and normalize the resulting vector to obtain \(u_i\). Use the positive kernel

\[
 K_{ij}=\left(\tfrac12+\tfrac12 u_i^\top u_j\right)^2+10^{-4}\mathbf1_{i=j}.
\]

The polynomial term is a Gram kernel of a diagonal tensor product. The jitter makes the matrix strictly positive. Conditional on the previous columns of \(L\), the pivot probability is proportional to the residual diagonal \(b_i=K_{ii}-\sum_{j<r}L_{ij}^2\) on the current group. A fixed counter selects a point in the cumulative residual mass. A selected pivot \(p\) produces

\[
 L_{ir}=\frac{K_{ip}-\sum_{j<r}L_{ij}L_{pj}}{\sqrt{b_p}},\qquad
 b_i\leftarrow\max(0,b_i-L_{ir}^2).
\]

The Schur complement of a positive pivot remains positive semidefinite. In exact arithmetic its trace cannot increase. The implementation records all three normalized traces. Eight global columns condition four additional columns on each canonical 4,096-site tile. These twelve condition four additional columns on each 64-site leaf. Exhausted spans receive zero columns. The canonical partitions remain fixed when the execution width changes.

For signed extension set \(r_{ij}=1-u_i^\top u_j\) and \(\Delta_{ij}=r_{ij}+0.85r_{ij}^2\), with a zero diagonal. At the selected pivots form \(B=-J\Delta J/2\), where \(J=I-\mathbf1\mathbf1^\top/k\). Write \(B=V\Lambda V^\top\). Apply the same pivot centering to each row of the rectangular cross, obtaining \(b_i^\top\). The feature in channel \(j\) is

\[
 b_i^\top V_{:j}\,\frac{\operatorname{sign}(\lambda_j)}{\sqrt{|\lambda_j|+0.025}} .
\]

Modes below \(10^{-5}\) in magnitude are suppressed. The largest-magnitude component fixes each eigenvector sign. Components are bounded by three. Negative directions are retained and their absolute trace is recorded. The stabilized, clipped map is a signed Nyström approximation. The local-pivot removal recomputes the signed extension using just the global pivots. The signed-jump removal zeros the full signed cross and retains the positive factors.

## 4. Per-site operator

The observed rows \(X,M\in\mathbb R^{n\times64}\) contain normalized measurements, conditional coefficients, spectral fluctuations, signed extension and reciprocal summaries. Routing depends on quantized observed descriptors. Every group of eight sites selects one coefficient matrix per layer. Its gates are independent of trainable weights and execution width. A separate 12-bit code selects one small displacement vector at each site.

The coefficient layout is shared at every order.

| Part | Shape or count | Scalars |
| --- | --- | ---: |
| Input maps | Four 64 × 64 matrices | 16,384 |
| Six alternating shears | Six families of sixteen 64 × 64 matrices | 393,216 |
| Four residual layers | Four families of twenty 64 × 64 matrices | 327,680 |
| Coordinate projection | 64 × 3 | 192 |
| Local displacement codes | 4,096 × 3 | 12,288 |
| Total | 180 matrices and two output blocks | 749,760 |

The trunk has 409,600 scalars, or 54.63%. The geometric head and local dictionary have 340,160, or 45.37%. The dictionary alone has 1.64%. Shared training statistics, calibration constants and numerical literals are counted separately.

Let \(G(t)=2^{-24}\operatorname{round}(2^{24}t)\). For one routed group the two initial fields are

\[
 q=G(\tanh(XW_0+MW_1)),\quad p=G(\tanh(XW_2+MW_3)).
\]

Even steps add \(G(\tfrac14\tanh(qW_k+M/8))\) to \(p\). Odd steps add \(G(-\tfrac14\tanh(pW_k+M/8))\) to \(q\). Begin the head at \(h=(q+p)/2\) and repeat \(h\leftarrow h+\tfrac38\tanh(hW_k+X/8)\) four times. The final normalized correction is \(hV+D_c/8\).

The two fields use signed interpretations of words in \(\mathbb Z/2^{32}\mathbb Z\). For any fixed conditioning field, adding and then subtracting the identical encoded increment restores the previous word exactly. An inverse sweep visits the six shears in reverse order. Each field begins with magnitude at most one, then receives three increments bounded by one quarter. Its magnitude stays below two, far inside the signed range of 128. Unsigned arithmetic implements the modular operations. This is a reversible additive coupling. Arbitrary dense matrices need not generate Hamiltonian gradients, so modular reversibility alone establishes no continuous symplectic theorem.

A 4,096 × 64 plane occupies 1 MiB. Sixteen planes form each of two 16 MiB arenas. The planes include the two inputs, reversible fields, scratch space, head fields, adjoints, routes, labels and output buffers. Two command streams alternate their residency in one serial queue. The CPU retires the older tile before reuse. No hidden-state tape grows with order. The host retains linear-size measured inputs and coordinates.

## 5. Contraction and tangent conventions

For real arithmetic \(XW=(XU)(UW)\). Each SIMD lane holds two consecutive values. A local butterfly and five XOR exchanges implement the six stages. Rotated operands are scaled by 32 and split as

\[
 a_h=\operatorname{half}(32a),\qquad
 a_l=\operatorname{half}(32a-\operatorname{float}(a_h)).
\]

Three binary16 matrix products accumulate in FP32. The result is \((A_hB_h+A_hB_l+A_lB_h)/1024\). The low-low product, residual rounding and finite accumulation distinguish this calculation from the exact real identity. The measured norm discrepancies qualify the sampled states. There is no uniform relative bound for near-zero outputs of arbitrary inputs.

The tangent calculation uses the identity differential for grid rounding and the original FP32 matrix in reverse multiplication. It differentiates the smooth surrogate at the represented state. It does not claim that a discrete rounding map has an ordinary identity derivative. The independent MLX CPU and PyTorch CPU calculations use the same tangent convention. Each relative error is a Frobenius norm of the difference divided by the reference norm with a \(10^{-30}\) floor.

## 6. A constructive rank lower bound

Let \(u_i,h_i\) denote the inputs and outputs of the last residual layer. Recover \(t_i=(h_i-u_i)/(3/8)\). For a site routed to block \(b\), the contribution of the block entry \(W^{(b)}_{jk}\) to output coordinate \(\alpha\) is

\[
 J^{(b)}_{(i,\alpha),(j,k)}=\tfrac38 u_{ij}(1-t_{ik}^2)V_{k\alpha}.
\]

For all other blocks the derivative of that entry is zero. Permutation by routed group gives a block-diagonal submatrix. Its rank is the sum of the individual ranks. The certificate forms each local Gram matrix in binary64, diagonalizes it and counts eigenvalues above \(10^{-12}\lambda_{\max}\). The equivalent singular-value threshold is \(10^{-6}\sigma_{\max}\). This test uses 32,768 measured training vertices. It covers up to 81,920 independent columns. The displacement codes and earlier layers are unnecessary for this lower bound.

Separately, a full supervised update records the Euclidean gradient norms of all 182 blocks. Positive norms establish active dependence for that input and loss. They do not prove that the entire 749,760-column Jacobian is injective.

## 7. Hierarchical stress

For a sparse measurement set, the unnormalized stress is

\[
 S(X)=\sum_e w_e(\|x_{i_e}-x_{j_e}\|-d_e)^2 .
\]

At a coarse level, a restriction \(g\) assigns each fine site to its group center \(y_{g(i)}\). For all edges between a pair of groups form \(W=\sum w\), \(U=\sum wd\), \(V=\sum wd^2\). The common center separation \(r\) has contribution

\[
 Wr^2-2Ur+V=W(r-U/W)^2+V-U^2/W .
\]

Within a group the contribution is \(V\). The complete moment reduction therefore preserves the restricted stress, including its constant. Any residual discrepancy on the same restricted coordinates is a numerical error. The multigrid iteration relaxes the restricted centers and prolongs their translations before further fine steps.

The coordinate approximation has a distinct error. Set \(\epsilon_i=\|x_i-y_{g(i)}\|\) and \(b_e=\epsilon_{i_e}+\epsilon_{j_e}\). The reverse triangle inequality gives

\[
 |S(X)-S(Y\circ g)|\leq\sum_e w_e b_e(2|\|x_i-x_j\|-d_e|+b_e).
\]

The witnesses compare the compressed formula with direct evaluation on all measured pairs in the induced submatrix. They also report the measured field change and its bound for widths 2, 4, 8 and 16. A large bound is possible when a group spans a substantial physical distance.

## 8. Handedness and proper alignment

The main covalent statistic is the signed determinant of consecutive backbone differences divided by the product of their lengths. It changes sign under simultaneous inversion of all coordinates. Confidence weights emphasize helical segments and template stereocenters. A cross-rung term is permitted only if both participating pair probabilities exceed 0.85. It has coefficient 0.19. A chain with a single inferred stem still contributes every covalent quadruple.

The four R1 hypotheses have different subsets of proposed distance closures. Each hypothesis is compared in both orientations. Contact errors and nonbonded overlap penalties are even in orientation at the initial comparison. The algorithm subsequently carries out an independent local fit for each of the eight candidates. Every fit recomputes strain, contact error, steric crowding and signed volumes.

### Oriented covalent segments

Consecutive quadruples can identify a local mirror while a distorted chain remains globally reversed. The longer-range statistic follows from the Cauchy–Binet expansion. For two centered coordinate arrays,

\[
 \det(X^\top Y)=\sum_{i<j<l}\det X_{ijl}\,\det Y_{ijl}.
\]

The sign is the proper-alignment diagnostic when the cross matrix has full rank. The unknown reference is unavailable during reconstruction. A finite-dimensional estimate of its orientation is obtained from the training group averages.

Let \(P_k\) contain nonconstant orthonormal cosine rows 1 through \(k\) at the measured chain length. Each row \(p\) sums to zero, hence

\[
 \sum_i p_i x_i=\sum_{i=1}^{n-1}\left(\sum_{j=i}^{n-1}p_j\right)(x_i-x_{i-1}) .
\]

Only covalent differences enter. Let \(A=P_kX\) and \(d(A)\) be the vector of its ordered \(3\times3\) minors. In full rank, \(\|d(A)\|^2=\det(A^\top A)\). A thin QR factorization with the orientation of its triangular factor gives \(d(A)/\|d(A)\|\). An improper rotation negates this vector. An unresolved frame receives a zero vote.

At orders 10 and 18, each distinct training chain supplies one average of these normalized minors over its measurements. Six length centers \(54,64,76,90,106,126\) use weights proportional to \(\exp[-(\log(n_0/n)/0.15)^2]\). Linear interpolation in log length, with constant extension beyond the center range and normalization, gives a prior \(b_k\). The coefficient cost is \(6(\binom{10}{3}+\binom{18}{3})=5,616\). The census charges these controls to every family. No held-out chain contributes to the estimate.

The modal vote is a weighted mean of two bounded contractions. The weights are 0.35 and 0.65. The hyperbolic tangents divide the normalized contractions by 0.08 and 0.05. In the energy, the local covalent vote has coefficient one, the modal vote has coefficient 0.72 and the high-confidence cross-rung vote has coefficient 0.19. The combined sign term has scale 0.36. The minimized energy chooses both a sheet and orientation.

The relaxation also differentiates the smooth quantity

\[
 f_k(X)=\frac{\langle b_k,d(A)\rangle}{\sqrt{\det(A^\top A+10^{-4} I)}} .
\]

Write \(T\) for the alternating three-form with ordered entries \(b_k\), \(G=A^\top A+10^{-4}I\) and \(A=[a,b,c]\). The numerator is \(T(a,b,c)\). Its derivative with respect to the first column is \(T(\cdot,b,c)\), with cyclic permutations for the others. Divide those three derivatives by \(\sqrt{\det G}\), then subtract \(f_k A G^{-1}\). The transpose of the covalent difference transform maps this derivative back to the sites. The qualification measures the directional error against a centered finite difference on a measured trace.

Eighteen bounded steps alternate the modal gradient with local proper frame fits, determinant gradients and restraint relaxation. Removing chirality disables both signed terms and the cross-rung vote, permits unrestricted local frame fits and removes the determinant corrections.

For reporting, center both point sets and factor \(X^\top Y=U\Sigma V^\top\). The proper minimizer is \(U\operatorname{diag}(1,1,\det(UV^\top))V^\top\). The reflection flag records whether the unrestricted fit had a negative determinant. Local stereochemistry cannot determine this global flag for a distorted fold. Only a separate comparison against the retained reference can measure it.

## 9. Metrics and uncertainty

The surface calculation streams all \(n(n-1)/2\) unordered distances in upper-triangular strips. Each lane uses compensated summation before the SIMD reduction. Row sums accumulate in binary64 on the host. Normal cosine uses oriented area-weighted normals after proper alignment.

Loop evaluation uses 10 kb physical pixels with separations of 25 through 110 pixels. Within each chromosome and exact separation stratum, the closest 0.1% of candidate pairs are called with integer rounding and at least one call. If a stratum contains \(P\) positives, \(C\) calls and \(E\) eligible pairs, its uniform expectation is \(CP/E\). Excess is observed hits minus the sum of these expectations. R1 uses the same finite-population expectation over eligible pairs of each unique observed input.

The M3 histogram uses the finite reference bounding volume with one representative bond length added to each extent. The same volume normalizes reference and estimate. The radial integral is the sum of absolute shell differences times 0.1 Å. Long-span strain uses a reproducible sample of at most 1,600,000 ordered pairs, restricted to reference distances of at least 15 Å. Results average independent optimization seeds. No independence is assumed between nested crops or repeated structures.

## 10. Recorded numerical witnesses

These measurements refer to the [enrolled qualification](results/phase1/qualification.json). They precede all test decoding.

### Conditional trace

The table gives the residual trace divided by the original trace after conditioning on global pivots, canonical tiles and leaves. Trace is a property of the positive kernel in Section 3. It need not track physical distance error.

| Development input | Sites | Global | Tile | Leaf | Changed coordinate words after reference inversion and permutation |
| --- | ---: | ---: | ---: | ---: | ---: |
| M1-Polymer | 8,015 | 0.61988 | 0.51738 | 0.32427 | 0 |
| M1-AllAtom | 58,870 | 0.53983 | 0.39048 | 0.24047 | 0 |
| M2 | 46,710 | 0.39984 | 0.21054 | 0.08044 | 0 |
| M3 | 4,096 | 0.41975 | 0.32725 | 0.16220 | 0 |
| M4 | 1,048,576 | 0.53333 | 0.44715 | 0.35834 | 0 |
| R1 | 76 | 0.50747 | 0.38727 | 0.28330 | 0 |
| R2 | 18 | 0.20241 | 0.06373 | 0.00873 | 0 |

For M2 the change applies to the 65 three-dimensional probe positions in the development reference trace. For all other inputs it applies to the complete retained reference array. The observation and acquisition seed are held fixed in every case. The recovered frame, normalized network prediction and final coordinates match separately.

### Direct stress evaluation

The numerical column reports the maximum discrepancy between the restricted direct stress and its moment formula across group sizes 2, 4, 8 and 16. The denominator is the greater of one and the absolute direct value. The last three columns use groups of four. They give the fine stress, absolute change due to restriction and bound of Section 7, in weighted squared task units.

| Graph | Sites | Edges | Numerical | Fine | Field change | Bound |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| M1-Polymer | 4,096 | 57,087 | 8.131e-10 | 64,538 | 877,730 | 3,666,400 |
| M1-AllAtom | 4,096 | 48,830 | 4.518e-9 | 8,611.7 | 204,800 | 1,025,700 |
| M2 | 4,096 | 4,095 | 2.066e-16 | 6,725,300 | 78,391,000 | 296,570,000 |
| M3 | 4,096 | 28,373 | 1.143e-8 | 5.0139 | 31,191 | 98,371 |
| M4 | 4,096 | 16,442 | 3.332e-9 | 3,138.1 | 4,079,200 | 16,105,000 |
| R1 | 76 | 2,860 | 4.758e-9 | 1,303.7 | 32,461 | 95,469 |
| R2 | 18 | 153 | 1.195e-8 | 0.86312 | 43.275 | 258.55 |

The field change can exceed the fine stress by several orders of magnitude. An index group can contain physically distant sites, especially for a permuted surface. The restriction certificate tests a numerical identity and an upper bound. It gives no evidence that one can replace fine refinement by a coarse evaluation. The M2 submatrix includes consecutive contour links in this interval. It does not sample the full span distribution of the chromosome.

### Differential and memory

The 20 terminal blocks each have numerical rank 4,096. Their ratios of minimum to maximum singular value lie between \(3.0862\cdot10^{-5}\) and \(1.9979\cdot10^{-4}\). All 749,760 scalar gradients were nonzero for the separate initialized million-site witness. The supervised update required 0.53053 s after preparing the input and label. It used 42,532,864 active device bytes. Including graph preparation and allocation increased the time to 3.49432 s. The fitted measurements in the main report are separate observations.

The 2,016 arithmetic comparisons comprise 672 checks per backend. The largest relative discrepancy across these checks was \(1.5272\cdot10^{-6}\) rounded upward. Repeated predictions, inverse words and predictions at the three execution widths had zero bit changes. The independent all-pair distance calculation on 2,048 vertices gave 0.207670503 in binary64 and 0.207670520 in the streamed summation.

The covalent witness uses a measured chain of 76 sites. It contains 73 consecutive quadruples and three high-confidence cross votes. The directional error in the broad-scale gradient was \(1.9531\cdot10^{-10}\). Simultaneous inversion negated the signed quantity exactly in the test. A proper rotation and translation changed it by approximately \(5.55\cdot10^{-16}\). These checks concern the transformation law. The fraction of correct orientation decisions on unseen chains is empirical.
