(c) 2026 Vlad-Andrei Pomirleanu
# Mathematics of SchurOp v2

## Scope and input

N2 maps sites with position $x_i$, element $z_i$, charge $q_i$ and observed scalar screening $\kappa_i$ to one potential and a three-component polar force. The target generator in the reference experiment summed over all ordered pairs with distinct indices in binary64. The retained array is binary32. All comparisons use that single retained array. No summation of the reference kernel occurs in this workspace.

The scalar input has 64 entries. Twelve mark elements, four carry the scaled element number, charge, shifted screening and a constant, 16 encode neighbor radii, 16 encode neighbor charges and 16 carry sine and cosine responses to the first eight radii. The input map is $(fH)W_{\rm in}$ with an orthogonal $64$-channel Walsh matrix $H$. This is a fixed change of coordinates inside a learned linear map. It allows gradients to reach every input row when some element indicators are zero. At initialization, column zero of $W_{\rm in}$ is the Walsh image of the charge coordinate. The first five source columns initially select this channel. All these coefficients can change during training.

The state is $h\in\mathbb R^{N\times64}$ and $v\in\mathbb R^{N\times3\times8}$. The initial vector state is zero. No target, target-derived geometry, reference force, reference potential or reference energy enters the forward map.

## Coordinate frame and spatial order

First subtract a site before summing the centered coordinates. This avoids summing a large common translation. Choose the largest remaining squared norm and normalize its residual direction at each of three Gram–Schmidt steps. Break near ties by scalar screening, element and charge. Write $B$ for the matrix of orthonormal columns and use row coordinates

$$
y_i=(x_i-\bar x)B,\qquad \xi_i=y_i/32 .
$$

The implementation rounds $y$ to eight decimal places before spatial sorting. It maps a common bounding cube to 21 bits per axis and interleaves those bits in a 63-bit Morton key. The nearest-neighbor search uses bounding boxes of occupied octree cells and exact candidate distances in this frame. It skips the query site. At $N=16$ the sixteenth entry has zero filter weight. The order and its inverse are explicit. A random partition applies a fixed permutation to the same canonical order, with the original canonical rank retained for global pivot ties.

For an orthogonal $R$ and row translation $t$, substitute $x'=xR^T+t$. With the same pivot ties, the residual directions transform by $B'=RB$. Thus $y'=y$. If the cloud has deficient rank, the remaining axes span only zero components in exact arithmetic. Ties among sites with identical invariant labels on exactly symmetric clouds can make a frame nonunique. The symmetry and permutation certificates cover the recorded observations. They do not prove a tie rule for every degenerate configuration. The comparison transports $q,z,\kappa$ with the sites. Resampling the coordinate-dependent screening law changes the input field and is reserved for the energy test.

## Two levels of pivoted Cholesky

At each of the five lengths $\lambda=1.5,4.5,13.5,40,120$ in angstroms use

$$
K_{ij}=\exp(-\|y_i-y_j\|/\lambda)
        (0.96+0.04\,{\bf1}_{z_i=z_j})+10^{-5}{\bf1}_{i=j}.
$$

The three-dimensional exponential radial kernel has nonnegative Fourier transform proportional to $\lambda^3/(1+\lambda^2\|\omega\|^2)^2$. The element factor is a sum of two positive semidefinite Gram matrices. Their entrywise product with the radial matrix is positive semidefinite. The diagonal shift gives positive definiteness.

Choose a common pivot index by maximizing the sum of residual diagonal entries over the five scales. For every scale, given columns $U_{:1},\ldots,U_{:p-1}$, the next column at pivot $j$ is

$$
U_{ip}=\frac{K_{ij}-\sum_{a<p}U_{ia}U_{ja}}{\sqrt{K_{jj}-\sum_{a<p}U_{ja}^2}} .
$$

Set $r_i\leftarrow\max(0,r_i-U_{ip}^2)$ and set the pivot residual to zero. This recurrence uses binary64 columns in preparation and exports binary32 couplings. It is the triangular solve $U_g=K_{:g}L_g^{-T}$ where $L_gL_g^T=K_{gg}$. Only pivot columns are evaluated. A partial leaf has at most as many independent pivots as sites. Inactive columns are zero.

Within each contiguous leaf of up to 64 sites, apply the same recurrence to the diagonal block of $S=K-U_gU_g^T$. Each local column is supported on that leaf. The approximation is

$$
\widehat K=U_gU_g^T+\operatorname{blockdiag}_b(U_bU_b^T).
$$

For the unweighted factors, the drop in normalized trace residual is exactly $\sum_b\|U_b\|_F^2/\operatorname{tr}K$. It is positive whenever at least one local pivot has positive residual. This is a trace identity. Off-block entries of $S$ remain, so the final residual need not be positive semidefinite and the trace is not a nuclear-norm bound. The learned operator below can change the pivot weights and need not be positive semidefinite.

| Variant | Global | Per leaf | Leaf order | Arithmetic |
|---|---:|---:|---|---|
| SchurOp-v2-16 | 12 | 4 | Morton | FP32 |
| SchurOp-v2-32 | 24 | 8 | Morton | FP32 |
| SchurOp-v2-BF16 | 12 | 4 | Morton | BF16 hidden products, FP32 reductions |
| SchurOp-v2-Det16 | 12 | 4 | Morton | FP32 with integer reductions |
| Global-v2-16 | 16 | 0 | Morton | FP32 |
| Random-v2-16 | 12 | 4 | Seeded permutation | FP32 |

## All-site moments and their transformation

At every layer a learned scalar projection supplies one charge per scale. The three later layers also project the incoming polar state to one vector per scale. For a single scale omit layer and scale labels and set

$$
Z_j=(a_j,\ \xi_j a_j,\ \|\xi_j\|^2 a_j,\ b_j),\qquad M=U^TZ .
$$

Here $a_j$ is a scalar and $b_j$ has three components. The first layer omits the identically zero $b$ block. The global product sums over every site. A local product sums over the whole leaf. The separate mass coordinate is $\operatorname{sign}(m)\log(1+|m|)$ for $m=U^T{\bf1}$. No charge or moment is divided by $m$. Doubling a source doubles its linear moments before nonlinear mixing. This relation does not imply linearity of the entire network in its observed charges.

Use the global Gram matrix $G=U_g^TU_g/\max(1,\|U_g^TU_g\|_F)$ and learned coefficients $c_0,c_1,c_2$ per scale. The dual action on every moment is $(c_0I+c_1G)M$. The monopole also receives the restricted contraction $c_2G(GM_0)$. Local factors already incorporate the conditional inverse through the triangular solve. Local dual moments use the identity. Concatenate the mass coordinate, scatter both levels, add and apply one learned $5\times5$ scale matrix to every component.

Write $T_0,T_1,T_2,T_v$ for the resulting fields. The scalar and polar terms are

$$
s_0=T_0,\qquad s_2=\|\xi_i\|^2T_0-2\xi_i\cdot T_1+T_2,\qquad
E=\xi_iT_0-T_1,\qquad V=T_v .
$$

Under a common change of basis $T_0$ and $T_2$ have scalar type. $T_1$ and $T_v$ have polar type because all pivot and channel maps act identically on the spatial components. Orthogonal maps preserve dot products. The scalar quantities therefore stay fixed and the vectors rotate or reflect with the frame. The final polar readout returns to the original axes with $B^T$ and the inverse permutation.

## Near field, channel updates and readout

Each layer gathers projected features from the 16 nearest neighbors. With $r=\|y_i-y_j\|$, $\rho=\max(r,0.06)$, the 16 filter inputs comprise

$$
e^{-\alpha r}/\rho,\quad e^{-\alpha r}/\rho^2
\quad(\alpha=0,0.04,0.12,0.35),\qquad
\sin(k\pi\min(r,12)/12)/\rho\quad(k=1,\ldots,8).
$$

Zero distances have zero filter weight. Learned linear combinations multiply neighbor scalar features. A second bank multiplies directed neighbor features, the polar unit vector $(y_i-y_j)/r$ and a center scalar gate. A third bank transports projected neighbor vectors after the first layer. There are no axial cross products. Node features and both spatial interactions are recomputed from the current state at every layer.

To control large magnitudes, scalar inputs use $a/\sqrt{1+(a/c)^2}$ and vector inputs use $v/\sqrt{1+\|v\|^2/c^2}$. These pointwise maps follow the extensive contractions. They can saturate when extrapolating in size. The vector bank joins the current state, the dipole, the transported vector and the near direction. Two eight-channel projections provide norms and dot products. A third gives the polar increment. The first layer omits identically zero groups.

The 103 invariants consist of 64 state channels, ten scalar moments, eight near sums, five mass channels, eight norms and eight dot products. An affine RMS normalization precedes a $103\to1032\to72$ SiLU block. Four explicit groups of 258 hidden channels fix the contraction order across row widths. A linear skip from the 18 scalar interactions augments the 64 scalar increments. The eight vector gates use the remaining eight outputs and a $64\to24\to8$ SiLU block. A scalar gate times a polar increment preserves orthogonal equivariance. The final head is entirely linear with one scalar intercept,

$$
\widehat u=h^{(4)}w_u+b_u,\qquad
\widehat F=(v^{(4)}w_F)B^T .
$$

The input map contributes 4,096 scalars. The scalar weight, scalar bias and vector weight contribute 73. The first layer contributes 186,214 and the following layers contribute 186,758 each. The 544 additional coefficients in each later layer are $8\times13$ vector-source, $16\times8$ radial and $13\times24$ vector-mixing weights. The sum is **750,657** for every variant. There are no registered control scalars, additive physical solution, correction solver or size-dependent dense branch.

## Tiling and differentiation

At most 4,096 rows occupy a work tile. The first pass of a layer forms its global moment and the compact source fields needed by other rows. The second pass reads the common dual moment, gathers the 16 neighbor records, forms the local Schur product and writes the next compact boundary. The last tile and the last leaf use zero padding. Rows beyond the true size have zero couplings, have no incoming contribution to real rows, and are excluded from the loss. For systems of at most 2,048 sites the fitted path uses a single differentiable slab. Unsliced witnesses are bounded by 4,160 sites.

For the reverse sweep, let $d_b$ denote an output cotangent for tile $b$ and let $A$ denote the global dual map. The formulas for $Z$ and for the pivot parameters $\theta$ include

$$
\bar D=\sum_b U_{g,b}^{T}d_b,\qquad
\bar M=A^T\bar D,\qquad
\bar Z_b=U_{g,b}\bar M,\qquad
\bar\theta=\langle\bar D,(\partial_\theta A)M\rangle .
$$

Here $d_b$ is measured at the scatter output, after the chain rule through the local scalar and polar mixing. The first reverse pass also differentiates the local path and sends cotangents to the source site of each directed edge. A stable traversal sums them in target then neighbor-slot order. The second reverse pass differentiates the recomputed source projections with both the global and neighbor cotangents. This is necessary even for a site that was never selected as a pivot.

For fixed widths, five scales and fixed pivot counts, column generation costs $O(N M(P_g+P_\ell)^2)$ and the gather and scatter products cost $O(N M(P_g+P_\ell)C)$ for $C$ moment components. The single-site network is linear in site count at fixed channel widths. Compact state costs $4N(64+3\cdot8)$ bytes per boundary. Persisted couplings cost $4M(P_g+P_\ell)$ bytes per padded row. The neighbor expansion and hidden block scale with tile width. No dense site-pair matrix is needed. The octree has fixed key depth. Exact nearest-neighbor work also depends on the number of cells visited. Extremely concentrated points can increase that work. A uniform worst-case linear bound for arbitrary geometric inputs is not inferred from the scaling curves.

## Arithmetic and fixed-grid reduction

The BF16 model rounds the input and weight operands of the two wide hidden products to BF16, then returns their results to FP32. Its reverse products use those rounded operands in FP32. Master weights, global reductions, loss and optimizer state use FP32.

Det16 converts every global moment product to an integer on the unit grid $\delta=2^{-30}$. Its rounded gather is

$$
M_{pc}=\delta\sum_i\operatorname{round}(U_{ip} Z_{ic}/\delta).
$$

The products are formed in FP32. The integer sum is exact in signed 64-bit arithmetic within range. This implies independence from the grouping of the integer addition. Rounding can introduce up to $N\delta/2$ absolute error relative to a sum of the same real-valued terms, before conversion back to FP32. It does not imply equality to real arithmetic. The reverse rule differentiates the underlying product, with the straight-through derivative for the rounding step.

For tiled gradients, each complete leaf supplies one parameter contribution. A fixed loss scale $2^{14}$ precedes the reverse sweep. The accumulator rounds these scaled contributions on the same 30-bit grid, adds integer partials and removes the scale once at the end. Integer range checks bound the sums with absolute magnitudes. Within a single slab there is no cross-tile parameter sum. A fixed batched matrix layout prevents changes in the contraction axis when the last leaf is the only one in a tile. The independent CPU reference uses its own PyTorch formulas and ordinary differentiation of the unrounded product. Device agreement is assessed in relative L2 over the prediction and all concatenated parameter gradients.

## Scoring and conservation

The training objective is

$$
\mathcal L=\frac{\|\widehat u-u\|_2^2}{N}
 +\frac{12\|\widehat F-F\|_F^2}{3N}.
$$

Validation averages this quantity over six crops at 17 checkpoints including initialization. The first strict minimum is selected. Test potential and force errors divide the Euclidean or Frobenius norm of the residual by the corresponding reference norm. Force MAE averages absolute component errors. Force RMSD takes the square root of the mean squared vector length of the error. Cosine averages the per-site normalized dot products, with a product-norm floor of $10^{-16}$.

For the conservation diagnostic, set $E(x)=q^T\widehat u(x)/2$. Each of three deterministic directions has a unit vector at each site. With $\epsilon=1/128$, evaluate both $x_\pm=x\pm\epsilon d$ in stored coordinate precision. Hold charges fixed and resample screening at both points. Accumulate the three components

$$
a=(E(x_+)-E(x_-))/(2\epsilon),\qquad
b=\langle\widehat F(x),x_+-x_-\rangle/(2\epsilon).
$$

Report $\|a+b\|_2/(\|a\|_2+\|b\|_2+10^{-15})$. Smaller values indicate greater consistency for these probes. A direct vector readout need not be an energy gradient. Neighbor changes, changes of pivot and leaf membership and finite displacement can also affect the residual. This diagnostic is separate from rigid-coordinate equivariance.
