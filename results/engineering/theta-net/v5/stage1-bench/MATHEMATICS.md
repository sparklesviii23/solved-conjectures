# Mathematics of the matched operator comparison

(c) 2026 Vlad-Andrei Pomirleanu

The experiment measures prediction at fixed update counts. The approximation class, the arithmetic used to evaluate a member of that class, and the error on a particular set of targets are separate questions. Throughout, \(n\) denotes the number of sites and \(d=64\) denotes the number of scalar features per site. The input and the reference are distinct objects.

## 1. Input map and geometry

For N1, let \(c_i\) index consecutive chains and let \(s_i\) be the sequence position relative to the first visible site in its chain. The coordinate supplied to all models is

\[
 X_i=(3.8s_i,\ 14(c_i\bmod 16),\ 14\lfloor c_i/16\rfloor).
\]

The only inputs used to construct this array are chain membership and sequence position. The 25-way monomer code includes an unknown class. Sine and cosine features use eight length scales. A seeded replacement mask changes the symbols used in a window of four positions on either side. It leaves the original one-hot channel intact. The pair features use chain equality, relative separation, monomer codes and a deterministic oscillatory corruption. They have no distance information from the observed structure. A representative atom enters the label calculation only.

For N2, N3a and N3b, \(X\) is the supplied point set. N3a uses the perturbed positions. All models receive the same observation. The common representation includes element indicators, short-range radial functions and the values on the nearest neighbors. N2 also includes charge and the screening field. The 16 nearest neighbors are ordered by distance and then by index within the returned candidate set. At order 16 the last position has zero direction and radius 1,000. The remaining 15 positions are the other sites. The sparse operator uses only the first two, four or eight of the valid positions.

For a point task, write \(e_{ik}=(X_{j_k}-X_i)/\max(\|X_{j_k}-X_i\|,10^{-4})\). The vectors form a local feature basis. The scalar models predict a vector by a single linear projection of the vector-valued features \(h_{ic}e_{ik}\). PaiNN has its own vector channels and projects them directly. A scalar potential has an affine readout. These definitions are part of the learned output head. No coordinates or forces are adjusted after that head.

## 2. Two-level Schur operator

### 2.1 A conditional low-rank factor

Let \(f_i\) denote a row of the common scalar input and let \(u_i=f_i/\|f_i\|_2\). The kernel sampled during construction is

\[
 K_{ij}=\tfrac12\left[\left(\tfrac12+\tfrac12u_i^\mathsf T u_j\right)^2+
 \exp(-\|X_i-X_j\|_2^2/128)\right]+0.015\,\mathbf{1}_{i=j}.
\]

The polynomial term is a Gram matrix of degree-two features of the augmented unit vector. The Gaussian term is positive semidefinite. The diagonal term is strictly positive. This justifies pivoted Cholesky in exact arithmetic. Only selected columns and diagonals are evaluated.

Start with \(r_i=K_{ii}\). At a pivot \(p\) of maximal residual diagonal, break ties by original index and compute

\[
 z_i=\frac{K_{ip}-\sum_{\ell<j}Z_{i\ell}Z_{p\ell}}{\sqrt{r_p}},
 \qquad r_i\leftarrow\max(0,r_i-z_i^2).
\]

Set the pivot residual to zero. A residual below \(10^{-7}\) disables that column. The update on the remaining indices is precisely the diagonal of the Schur complement after eliminating the chosen pivot. Repeat for \(g\) global pivots to obtain \(G\). Within each leaf \(D\), apply the same update to the principal block of \(K-GG^\mathsf T\), retaining at most \(b\) further columns \(L_D\). These columns are computed on the residual after all global steps. They need no correction for previous leaves, since their supports are disjoint.

Morton order uses 10 bits per coordinate after affine rescaling to the axis-aligned bounding box, with a stable sort. The random-order variants permute sites with a seed derived from the observation name. Leaves contain at most 64 consecutive sites. Sorting changes leaf membership. The order of the output stays equal to the original input order. The global pivots use the original index for selection in every variant.

| Budget | Global pivots | Pivots per leaf | Directed neighbors |
|---|---:|---:|---:|
| SchurOp-8 | 4 | 2 | 2 |
| SchurOp-16 | 8 | 4 | 4 |
| SchurOp-32 | 16 | 8 | 8 |
| Global-16 | 12 | 0 | 4 |

Global-16 transfers the local budget to the global factor. This is a fixed-budget comparison. Duplicate roles can point at the same vertex. The budget counts positions. The number of distinct vertices and the rank of the whole graph can differ. In particular, the distributed leaf factor can have more than \(b\) columns in total.

### 2.2 Directed sparse entries and restricted triangle products

Define the block-low-rank part and its correction by

\[
 B=GG^\mathsf T+\operatorname{blockdiag}_D(L_D L_D^\mathsf T),\quad
 R_{ij}=\mathbf1_{j\in\mathcal N_i}(K_{ij}-B_{ij}),\quad A=B+R.
\]

Thus \(A_{ij}=K_{ij}\) on every stored neighbor entry up to floating-point rounding. Nearest-neighbor relations are directed. The restricted product uses \(T=AA^\mathsf T\), even when \(A\) is asymmetric. For a requested slot \(p\),

\[
 T_{ip}=(A_{i:}G)G_{p:}^{\mathsf T}
       +(A_{i,D(p)}L_{D(p)})L_{p:}^{\mathsf T}
       +\sum_{t\in\mathcal N_p}A_{it}R_{pt}.
\]

The first term follows by distributing \(A_{i:}\) over the global columns in row \(p\). The second follows from the support of the local columns. The last term supplies the sparse entries of row \(p\). In the second term with \(D(i)\ne D(p)\), use \(G_{i:}G_{D(p)}^\mathsf TL_{D(p)}\) and add the contributions of neighbors of \(i\) that lie in \(D(p)\). This cross-leaf contribution is needed even when no sparse edge runs between the two query endpoints.

Global and leaf Gram matrices have fixed dimensions. The number of sparse entries is bounded by \(kn\). Products at the requested slots are evaluated from the factors and small Gram matrices. Each of the two feature fields has the form

\[
 H_i(M)=\frac{\sum_{p\in P_i}\omega_{ip}M_{ip}f_p}
 {0.001+\sum_{p\in P_i}\omega_{ip}|M_{ip}|},\qquad M\in\{A,T\}.
\]

Here \(P_i\) is a list of global, leaf and neighbor positions. Each weight is the inverse of the configured size of its group. Empty positions contribute zero. A disabled local pivot in a partial leaf does not change the divisor. A pair query also receives \(B_{ij}\) through the internal pair feature.

With fixed budgets, the construction after ordering and neighbor search has linear work and storage in \(n\). Sorting and finding neighbors have separate costs. No spatial pair matrix is allocated. Two different axes may both have numerical extent 64, for example the row and feature axes of a 64-site activation. A graph pair array has two **site** axes. The implementation checks the factor plan and native allocation bounds and tests rejection of a second spatial axis. The independent product witness constructs two rows per requested product. The N1 scorer holds a packed triangular vector outside the model. Reporting every pair and checking all triples have different complexity from a point prediction.

This is a fixed two-level hierarchical block-low-rank plus sparse construction. The geometry and the slots do not learn across updates. The learned maps act on the two fields and the common site features. Neither low rank of a target operator nor a universal error bound follows from the factorization.

## 3. Learned maps and numerical arithmetic

### 3.1 Coupling equations

Put \(a=H(A)\) and \(t=H(T)\). All matrices \(W_j\) in the coupling core are \(64\times64\). Define the block map

\[
 D_{j,m}(x)=\tanh\left(\frac{1}{\sqrt m}
       \sum_{\ell=0}^{m-1}\tanh(xW_{j+\ell})W_{j+m+\ell}\right).
\]

The native implementation encodes an increment \(x\) by \(C(x)=\operatorname{round}(2^{24}x)\), adds unsigned 32-bit words and decodes each signed result at spacing \(2^{-24}\). Let \(Q\) denote encoding followed by decoding. Initialization is

\[
 q=Q(\tanh(f W_0+a W_1)),\quad p=Q(\tanh(f W_2+t W_3)).
\]

For \(j=0,2,4\), update \(p\) first, then \(q\), as

\[
 p\leftarrow p+Q(D_{4+28j,14}(q)/4),\qquad
 q\leftarrow q+Q(-D_{4+28(j+1),14}(p)/4).
\]

The terminal map, with \(h=(p+q)/2\), is

\[
 z=(h+\tfrac38 D_{172,m}(h))W_{J-1}.
\]

The pair tasks use \((J,m)=(181,4)\). The point tasks use \((183,5)\). Six additive updates change each side three times. Since the hyperbolic tangent has magnitude at most one, the mathematical range of either decoded side is at most \(1+3/4\). Even charging half a grid unit at each of four roundings gives a magnitude below two, well within the signed range of 128. For identical input words and weights, recomputation gives the same increment. Subtraction in reverse order recovers the original words. The matrix products still have floating-point approximation error.

The backward pass uses the derivative of the underlying smooth map and the identity derivative for the rounding step. This is a straight-through gradient. The derivative of a rounding staircase is zero almost everywhere. Exact inversion of the stored state therefore does not imply an exact derivative of a discrete function.

Two shared Metal buffers alternate between tiles. Each has 44 planes of \(4096\times64\) four-byte words. Together these occupy 92,274,688 bytes. Matrix weights, slices, gradients and integer partial sums require separate storage. Full observation fields, projected factor rows and the model output still scale with \(n\). The buffer size alone is never the reported memory cost.

### 3.2 Two-slice multiplication and reductions

For the normalized Sylvester matrix \(H=H_{64}/8\), symmetry and orthogonality give \(H^2=I\) and \(XW=(XH)(HW)\). A six-stage butterfly implements the transform. For \(a=32XH\) and \(b=32HW\) form

\[
 a_0=\operatorname{fl}_{16}(a),\qquad a_1=\operatorname{fl}_{16}(a-a_0),
\]

and do the same for \(b\). The forward product is the sum of three FP16 matrix products accumulated in FP32, scaled by \(2^{-10}\),

\[
 2^{-10}(a_0b_0+a_0b_1+a_1b_0).
\]

The omitted low-low product, residual rounding, butterflies and accumulation order all contribute error. The reverse contractions use the unsliced FP32 coefficients. The fast variant keeps the high-high product only and uses floating-point reductions. The two floating-point reference variants train the same map with ordinary autograd, without a reversible tape or state grid.

In deterministic mode each complete group of 32 rows, including a final zero-padded tail if necessary, contributes a partial matrix \(P_j\). With power-of-two loss scale \(2^{14}\), each entry is accumulated as

\[
 G=2^{-44}\sum_j \operatorname{round}\!\left(2^{30}2^{14}P_j\right).
\]

The sum uses signed 64-bit integers. Provided the sums stay in range and the partial products are held fixed, the rounding contribution per entry is bounded by the number of partials times \(2^{-45}\). This bound excludes floating-point product errors and final conversion. Both the endpoint scatter and the readout reductions use the same grid. The tested tile widths are multiples of 32. They preserve the group boundaries, including on prime graph orders. Arbitrary regrouping of the floating-point partial products is outside this claim.

### 3.3 Linear readouts and parameter accounting

For pair tasks, form a symmetric 64-channel term \(m_{ij}=(z_i+z_j)/2+0.35z_i\odot z_j\). Concatenate this with 32 model-specific channels and the 16 raw pair features. The second term is the symmetrized pair state for Dense-TriMul and Pairmixer, vector-channel inner products for PaiNN, and squared differences in the first 32 hidden channels for the other models. The Schur variants scale these differences by \(0.5+B_{ij}\). The final affine transformation returns 65 N1 logits or 64 N3b coefficients. The score for N1 contact ranking is the last logit.

| Task | Core matrices | Readout coefficients | Total learned scalars |
|---|---:|---:|---:|
| N1 | 181 | 7,345 | 748,721 |
| N2 | 183 | 1,089 | 750,657 |
| N3a | 183 | 1,024 | 750,592 |
| N3b | 181 | 7,232 | 748,608 |

The middle columns describe the Schur variants. All competitors on the same task use exactly the total in the last column. Residual site transitions and affine terms use the budget remaining after each competitor's core and readout. The proportions devoted to pair updates, local messages and site transitions differ. Equal counts do not equalize the computational work or impose equal inductive biases.

## 4. Alternative operators

**Dense-TriMul.** The initial 32-channel pair state combines left and right projections of site features with projected raw pair features. Two gated blocks compute channel-wise outgoing and incoming contractions,

\[
 O_{ijc}=n^{-1/2}\sum_k U_{ikc}V_{jkc},\quad
 I_{ijc}=n^{-1/2}\sum_k S_{kic}T_{kjc}.
\]

Each block uses eight channels per product, a learned output map, a sigmoid gate and a residual two-layer SwiGLU transition. Pair bias enters four-head attention back to the sites. For large graphs, the code slices the row contractions and differentiates the products on the full inner dimension. The pair states remain materialized. Two such blocks also define the N3b reference with fixed initialization seed 91027.

**Pairmixer.** The two blocks replace contractions with projections of row means, column means and the transpose. Its pair work and storage are quadratic. The incoming transpose terms in the reverse sweep are accumulated into the opposite row.

**Point-FNO-3D.** Rescale positions along each axis to a box of side \(2\pi\), using a minimum physical extent of two per axis. The frequency grid is \(\{1,\ldots,12\}\times\{-6,\ldots,5\}^2\). For each of three layers, project the hidden rows to eight channels, evaluate their nonuniform Fourier coefficients, apply a learned complex \(8\times8\) matrix per frequency and lift the real part back to each site. With \(m=1728\), the spectral term before the output projection is

\[
 \operatorname{Re}\frac{1}{\sqrt{mn}}\sum_k
 e^{\mathrm i k^\mathsf T X_i}
 \left(\sum_j e^{-\mathrm i k^\mathsf T X_j}h_jW_{\rm in}\right)W_k.
\]

A radial softmax over the 16-neighbor list supplies a local bypass. The coefficient sum includes all sites. A row slice only changes the order of summation. The axis-aligned frequency box gives no guarantee of rotation equivariance.

**PaiNN.** Four scalar-vector message layers use 112 scalar channels and 112 vector channels. The 16 radial filter terms take the form \(\sin(\ell\pi d)(1+\cos(\pi d))/(2\max(r,0.06))\), with \(d=\min(1,r/18)\). Messages combine scalar channels, neighboring vector channels and unit directions. Norms and inner products enter scalar gates. Under a common proper rotation, vectors and directions rotate, scalar gates remain unchanged, and the final vector projection rotates. This argument assumes an unchanged neighbor list and consistent scalar inputs. The largest-order pass retains all four message dependencies of each output tile. Only the center sites contribute to its loss.

**GeoLinAttn.** Four layers use four heads of 32 channels. The positive feature map is \(\phi(x)=1+\operatorname{ELU}(x)\). Each head computes a global normalized contraction with \(\sum_i\phi(k_i)^\mathsf T v_i\) and \(\sum_i\phi(k_i)\), plus local softmax attention over the 16 nearest neighbors. The denominator includes \(10^{-4}\). A learned projection combines the two outputs. The streamed reverse pass includes the derivative of both global sums and the transpose of the local gathers. Partitioning the graph into disconnected examples would change both quantities.

## 5. Targets, losses and measurements

### 5.1 N1 distance distributions and contacts

For a pair of observed representatives, let \(d\) denote their Euclidean distance in ångströms. The class number is \(\operatorname{clip}(\lfloor3.2(d-2)\rfloor,0,63)\). Distances outside the finite interval enter an edge class. Define \(y=\mathbf1_{d<8}\), \(m=\mathbf1_{c_i\ne c_j\ \mathrm{or}\ |s_i-s_j|\ge12}\). Write \(p\) for the softmax over the 64 distance logits and \(l\) for the independent contact logit. The training loss for \(Q\) queries is

\[
 -\frac{1}{Q}\sum_a\log p_{a,b_a}
 +0.7\frac{\sum_a m_a(1+9y_a)(\log(1+\exp l_a)-y_al_a)}
 {\max(1,\sum_a m_a)}.
\]

Test NLL is the first term alone, averaged over all \(i<j\). Contact ranking uses eligible pairs only. For each distinct decreasing score threshold let \(P_s\) and \(R_s\) be precision and recall. The primary area is the step integral \(\sum_s P_s(R_s-R_{s-1})\) with initial recall zero. A trapezoidal area is recorded separately. Top-\(L\) and top-\(\lfloor L/5\rfloor\) order tied logits by the initial lexicographic enumeration. Here \(L=n\). With zero positives the area is recorded as zero.

For every pair the expected distance uses bin centers \(2+(b+1/2)20/64\). A violation is one unordered triple in which a predicted distance exceeds the sum of the other two. The denominator is \(\binom n3\). A zero result is certified immediately when the largest distance is no greater than twice the minimum. Otherwise the code enumerates triangular blocks and counts each distinct triple once. An almost constant output can have zero violations while assigning poor probabilities to the true classes. The inequality check does not establish a three-dimensional embedding.

### 5.2 N2 screened fields

The coordinates and atomic numbers come from the specified assemblies and solids. The charges are controlled, synthetic scalar inputs. For each observation, a fixed random sequence gives \(\epsilon_i\sim U[-0.57,0.57]\). Set

\[
 q_i^*=0.36\cos(1.35Z_i)+\epsilon_i,\qquad
 q_i=q_i^*-\frac1n\sum_j q_j^*.
\]

The benchmark does not use measured partial charges or estimate an electronic state. Coordinates for the largest timing case come from a surface scan scaled to extent 600, and all its sites have input atomic number 14. It is a computational test.

Define a spatially varying screening coefficient and a softened radius

\[
 \kappa(x,y,z)=0.08+0.025\sin(x/11+y/17)+0.012\cos(y/7-z/9),
 \qquad r_{ij}=\sqrt{\|X_i-X_j\|^2+0.16}.
\]

The coefficient is bounded between 0.043 and 0.117. Write \(k_{ij}=(\kappa_i+\kappa_j)/2\) and \(G_{ij}=\exp(-k_{ij}r_{ij})/r_{ij}\) for \(i\ne j\), with \(G_{ii}=0\). The target is the exact sum for this prescribed variable-screening kernel. For variable coefficients, replacing a constant by an endpoint average does not in general give the Green function of a boundary-value problem. No claim about the inverse of an arbitrary inhomogeneous differential operator follows.

The potentials, energy and forces are

\[
 u_i=\sum_{j\ne i}G_{ij}q_j,\qquad U=\tfrac12\sum_i q_i u_i,
\]
\[
 F_i=q_i\sum_{j\ne i}q_j\exp(-k_{ij}r_{ij})
 \left[\frac{k_{ij}+1/r_{ij}}{r_{ij}^2}(X_i-X_j)
              +\tfrac12\nabla\kappa(X_i)\right].
\]

Both endpoints enter the symmetric energy, so the factor \(1/2\) in \(U\) cancels in the derivative. The field derivative retains \(1/2\) from \(k_{ij}\). A centered perturbation of the exact energy checks the sign and the field term. A nonuniform external field can exert a net force.

During target generation, row workers visit sources in ascending blocks of 512, omit self contributions and sum in binary64. Each record stores the binary64 target digest and its binary32 training array. No approximate neighbor cutoff enters this reference. The objective is the mean squared potential error plus 12 times the mean squared force component error.

The potential score is \(\|\hat u-u\|_2/\|u\|_2\). Force MAE averages absolute component errors. Force cosine is the mean of site-wise normalized dot products, with a product-norm floor of \(10^{-16}\). For each of three independent directions the per-site vectors have unit norm. Holding the charges fixed, rebuild the input at \(X\pm D/128\), including the field, neighborhood and pivots. Let \(d\) be the three centered secant derivatives of \(\hat U=q^\mathsf T\hat u/2\), and \(w\) the corresponding force projections, using the realized binary32 coordinate increments. The reported residual is

\[
 \rho=\frac{\|d+w\|_2}{\|d\|_2+\|w\|_2+10^{-15}}.
\]

A small residual does not prove energy conservation. Three directions cover only a small subspace, a change in a neighbor or pivot can perturb a secant, and a nearly zero field can give a small numerator.

### 5.3 N3a displacement

Let \(X^0\) be the reference geometry. Draw five unit directions \(a_\ell\), independent phases \(\phi_\ell\), normal three-vectors \(b_\ell\) and isotropic standard normal \(\xi_i\). Input positions are

\[
 \widetilde X_i=X_i^0+0.35\xi_i+
 \frac{0.12}{\sqrt5}\sum_{\ell=1}^{5}
 \sin((X_i^0-\bar X^0)^\mathsf Ta_\ell/9+\phi_\ell)b_\ell .
\]

The target is \(X_i^0-\widetilde X_i\), and the loss is the mean squared component error divided by \(0.35^2\). RMSD takes the square root of the mean squared three-vector error. It uses no alignment. The uncorrected column gives the error for a zero displacement prediction. QM9 uses pooled atoms over the complete frozen test partition. Each silicon crop is scored separately. The silicon training, validation and test regions occupy disjoint intervals of the normalized first coordinate, respectively below 0.32, between 0.43 and 0.55, and above 0.66. These are different regions of the same sample.

### 5.4 N3b teacher output

For each real input graph, the fixed Dense-TriMul reference returns a symmetric 64-vector \(t_{ij}\) for each unordered pair. The training banks contain 16,384 distinct uniformly sampled pairs per graph. Validation uses 4,096. Test scoring enumerates every unordered pair for both graph orders. With \(M=\binom n2\),

\[
 E=\sqrt{\frac{\sum_{i<j}\|\hat t_{ij}-t_{ij}\|_2^2}
                   {\sum_{i<j}\|t_{ij}\|_2^2}},\qquad
 {\rm RMSE}=\sqrt{\frac{1}{64M}\sum_{i<j}\|\hat t_{ij}-t_{ij}\|_2^2}.
\]

These are exact finite-set evaluation formulas. The error reached by a finite training schedule is an upper bound on the best attainable error for that class on the same evaluation inputs. Optimization, the finite training bank, transfer between graphs and representation all affect the result. This experiment supplies no lower bound on the achievable approximation error and no worst-case operator norm.

## 6. Matching and interpretation

Each task uses seeds 13, 29 and 53. One graph defines a minibatch. Pair tasks draw at most 4,096 distinct queries per update. The graph selection, pair indices and learning rates enter one running digest. An independent pass reconstructs that digest from the split and schedule. All architectures on one task use the same loss, number of updates and validation rule.

AdamW uses \(\beta_1=0.9\), \(\beta_2=0.99\), denominator offset \(10^{-8}\), decoupled weight decay 0.01 and global gradient norm clipping at one. With \(T\) updates, the rate rises linearly to \(2.8\times10^{-4}\) at update 100. For \(j>100\) the multiplier is \(0.05+0.475(1+\cos(\pi(j-100)/(T-100)))\). Evaluate at zero and every 250 steps. Take the earliest minimum of the unweighted mean validation loss over graphs. Every optimizer still completes its full schedule.

A comparison between separately selected states measures the combined effect of training dynamics and representation. The N4 arithmetic comparison instead reads the same selected SchurOp-16 coefficients into four numerical paths. Timed updates start from fresh optimizer moments, synchronize all state arrays and discard the result. Each coordinate set has a common preparation time and a model-specific construction time. The prepared update cost excludes both times. End-to-end comparisons must add them when the geometry changes every step.

In a numerical comparison with reference vector \(v\), a part per million is \(10^6\|\hat v-v\|_2/\max(10^{-30},\|v\|_2)\). Coefficient arrays are concatenated in sorted key order. At a nearly stationary point, a small loss gradient can make this ratio large. A fixed linear projection of the output tests the vector-Jacobian product without a changing loss derivative. Both checks are retained.

The resource policy charges peak resident host pages as well as active and cached device allocations. Shared memory can be counted twice. The pair heap test separately requests a private heap of 7,999,995,904 bytes. With rows rounded up to a multiple of eight, it requests three full 32-channel tables for Dense-TriMul or two for Pairmixer, plus eight 128-row scratch slabs. A step budget uses eight tables. A rejected size is censored at the declared allocation limit. It is not a measured runtime or a claim that every possible implementation would fail there.
