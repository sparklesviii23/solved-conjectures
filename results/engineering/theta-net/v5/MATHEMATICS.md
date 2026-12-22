(c) 2026 Vlad-Andrei Pomirleanu
# Mathematical specification of the SchurOp v3 calculation

The operator maps positions, elements, charges and sampled screening values to a potential and a polar vector at each site. This document distinguishes the real-arithmetic identities, their implementation in floating point, and the tests on particular inputs.

## 1. Observations and the reference convention

Let $x_i\in\mathbb R^3$, $z_i$ be the element index, $q_i$ the observed charge, and $k_i$ the sampled inverse screening length. Distances are in ångströms. The discrete layout contains site indices, partition membership and a point of expansion for each small inverse. Force values, target coordinates, reference fields and analytic slopes are excluded from the input. The model never calls the screening generator.

The reference convention is

$$
r_s=\sqrt{0.16+\|x_i-x_j\|^2},\qquad h_{ij}=\tfrac12(k_i+k_j),\qquad
u_i^*=\sum_{j\ne i} q_j e^{-h_{ij}r_s}/r_s,\qquad
E^*=\tfrac12\sum_i q_i u_i^*.
$$

For a pointwise screening law, differentiation gives

$$
F_i^*=q_i\sum_{j\ne i}q_j e^{-h_{ij}r_s}
\left[\frac{(h_{ij}+1/r_s)(x_i-x_j)}{r_s^2}+\tfrac12\nabla k_i\right].
$$

The final term has no factor of $1/r_s$. Only the central radial term must vanish at coalescence. This distinction matters for the dense cloud. The archived N2 reference was summed in binary64 and stored in binary32. This study reads the stored array. Only the two new development geometries use fresh binary64 sums.

## 2. Differential geometry on the neighbor list

The layout selects the nearest 16 other sites. At size 16 the last position is a masked self entry and the other 15 positions have unit weight. Otherwise let $d_{im}=x_m-x_i$, $r=\sqrt{\|d_{im}\|^2+10^{-12}}$, and let $R$ be the last selected distance. Write

$$
t=\operatorname{clip}\left((r/R-0.7)/0.3,0,1\right),\qquad
C_{im}=\tfrac12(1+\cos\pi t).
$$

$C$ vanishes outside the list. Both endpoint derivatives vanish, and the derivative of the moving cutoff radius is retained. The value of the last edge and its first derivative vanish at the boundary. An exchange of two distances can still change the derivative of $R$ on other tapered edges. A smooth scalar taper alone cannot prove global differentiability of a sorted graph.

For every $\epsilon\in\{0.25,0.40,0.80,1.60\}$ use $s_\epsilon=\sqrt{\epsilon^2+\|d\|^2}$ and rates $\alpha\in\{0,0.05,0.10,0.25,h_{im}\}$. The 20 softened channels are $C e^{-\alpha s_\epsilon}/s_\epsilon$. Four more channels use $C\exp(-\|d\|^2/\sigma^2)$ with $\sigma=1,2,4,8$. The small additive constant is used in the cutoff radius calculation. The softened channels use the unmodified squared displacement. For fixed nonnegative rate,

$$
0<e^{-\alpha s_\epsilon}/s_\epsilon\leq 1/\epsilon,\qquad
\nabla_d(e^{-\alpha s_\epsilon}/s_\epsilon)
=-e^{-\alpha s_\epsilon}(\alpha+1/s_\epsilon)d/s_\epsilon^2.
$$

The radial gradient is $O(\|d\|)$, with no inverse power of the unsoftened separation. A unit cutoff near zero preserves this limit. Other neighbors, local screening variation and derivatives of the learned weights can still exert forces.

**Screening slope.** With $\omega_{im}=(0.25+\|d_{im}\|^2)^{-1}$ on actual neighbors, form

$$
A_i=10^{-4} I+\sum_m\omega_{im}d_{im}d_{im}^{\mathsf T},\qquad
b_i=\sum_m \omega_{im}(k_m-k_i)d_{im},\qquad
D_i=\operatorname{adj}(A_i)b_i/\det A_i.
$$

The GPU constructs six entries and six cofactors of the symmetric matrix. For all nonzero $v$, $v^{\mathsf T}A_i v\ge 10^{-4}\|v\|^2$. Under an orthogonal matrix $R$, the changes are $A_i\mapsto RA_iR^{\mathsf T}$ and $b_i\mapsto Rb_i$. Hence $D_i\mapsto RD_i$ for rotations and reflections. A common translation cancels. This estimate has bias from curvature and the ridge. In a nearly planar neighborhood the normal derivative may be poorly determined. The constant regularizer proves invertibility over the reals, but does not uniformly bound floating-point cancellation in the cofactors.

## 3. Discrete partition and smooth conditional kernels

Only the permutation uses intrinsic axes. The code starts with centered points, chooses the largest remaining squared norm and projects out its direction three times. It interleaves three 21-bit indices in Morton order. Scalar attributes resolve geometric ties when possible. This frame is outside differentiation. Live directions and forces stay in the original axes. For numerical stability the live coordinates are relative to one site in the sorted list. Translation of an already rounded array can lose information. The motion test applies its transform in binary64 before the conversion to local binary32.

| Variant | Global | Primary | Shifted | Leaf | Total slots |
|---|---:|---:|---:|---:|---:|
| v3-16, BF16, Det16, DirectForce | 6 | 3 | 3 | 4 | 16 |
| v3-32 | 12 | 6 | 6 | 8 | 32 |
| TwoLevelNoMeso | 12 | 0 | 0 | 4 | 16 |

The two mid-level partitions have width 1,024 and origins separated by 512 Morton positions. Leaves have width 64. Incomplete blocks mask absent pivots. A slot count is a capacity. A small or depleted block may have fewer active sites. The shifted partition reduces cuts between nearby Morton indices. It cannot cover every geometrically close pair in three dimensions. In the two-level control the global projection supplies both sets of coarse output coefficients. It introduces no middle partition.

For each $\lambda=2,5,12.5,25,50$ use the kernel

$$
K_{ij}=(0.96+0.04\,\mathbf1_{z_i=z_j})
\exp[-(\sqrt{0.16+\|x_i-x_j\|^2}-0.4)/\lambda]+0.01\,\mathbf1_{i=j}.
$$

Within a block $I$ let $A$ be the ancestor pivots. Their set is empty globally. The two middle partitions each condition on the global set. A leaf conditions on the union of the global and containing primary pivots when the primary partition exists. Each greedy Cholesky choice maximizes the sum over the five residual diagonals among unused rows. Only the chosen indices and small binary64 inverse matrices persist. With $P$ the new pivots,

$$
L=K_{AA}^{-1}K_{AP},\qquad U=K_{IP}-K_{IA}L,\qquad
H=K_{PP}-K_{PA}L,\qquad V=U H^{-1}.
$$

For empty $A$ the subtractions vanish. The projected kernel is $S=VU^{\mathsf T}$. A masked column vanishes, and its diagonal gets a unit pivot for the solve. The two middle kernels enter as a half-weighted sum. The two overlapping partitions do not form an orthogonal direct sum.

**Inverse derivatives.** Let $W_0$ be the inverse at the reference geometry, held constant in differentiation, and set $W_{j+1}=2W_j-W_j H W_j$. Then $I-HW_{j+1}=(I-HW_j)^2$. After two steps $H^{-1}-W_2=H^{-1}(I-HW_0)^4$. For an exact starting inverse and locally smooth invertible $H$, this remainder is fourth order in the coordinate perturbation. Values and the first two derivatives agree at the base point. The same argument applies first to the ancestor solve and then to the conditional solve. In Metal the starting inverse is rounded to binary32, the two steps run on live small matrices, and the result is symmetrized. The derivative certificate compares these numerical operations with explicit inverse derivatives.

## 4. Intensive features and the origin of moments

For each pivot and scale let $m_p=1+\sum_{j\in I}K_{jp}$, using the positive cross before conditioning. Set $y_i=x_i/32$. The moment field is the result of applying one action

$$
\mathcal A=V\,\operatorname{diag}(m^{-1})\,U^{\mathsf T}
$$

to $1$, the three components of $y$, and $\|y\|^2$. Denote the outputs by $M_0,M_1,M_2$. The inputs to the nonlinear part are $M_0$, the vector $v_i=y_iM_{0i}-M_{1i}$ and the scalar $s_i=\|y_i\|^2 M_{0i}-2y_i^\mathsf T M_{1i}+M_{2i}$. For a change $y\mapsto y-a$, the raw moments transform as

$$
M_0'=M_0,\qquad M_1'=M_1-aM_0,\qquad
M_2'=M_2-2a^\mathsf T M_1+\|a\|^2M_0.
$$

Substitution cancels every term containing $a$ in $v$ and $s$. Adding a separate squared-dual term to the monopole breaks this proof. The origin check evaluates uncentered raw moments at both origins in binary64 on every tier and scale, then compares the actual Metal features and fields under a two-part origin change. It does not subtract a centroid for this test.

The scalar bank contains a constant, rescaled screening, element index, 24 neighbor means and 10 projected scalars. The polar bank contains four weighted neighbor means and five relative dipoles. These geometric banks are reused through the four layers. The three levels contribute with factors $0.1,0.1,0.1$, splitting the middle factor equally. No raw pivot mass or size channel enters the nonlinear state. Partition normalization controls accumulation with population. Neither it nor a fixed length unit proves identical feature distributions for arbitrarily different densities and radii.

## 5. Four intensive layers and parameter count

A $37\times64$ projection initializes the scalar state. At a layer, concatenate the nine polar channels with the previous eight updated channels when available. Mix the last index to 24 and split into three groups of eight vectors, $a,b,e$. Append eight lengths $\sqrt{10^{-6}+a^\mathsf T a}$ and eight dot products $a^\mathsf T b$ to the 64 scalars. Normalize the resulting 80 entries by their root mean square with additive squared scale $10^{-5}$, apply a learned gain and shift, expand, apply SiLU, then reduce to 72 entries. A quarter of the first 64 entries is added to the scalar state. The remaining eight sigmoid gates multiply $e$ and the resulting vectors are accumulated. The final eight vector lengths also enter the last eight scalar entries.

The final invariant feature $h$ is scaled to $y=h/\sqrt{1+\operatorname{mean}(h^2)}$. The 47 logits are $yW_{\rm read}/8+b$. The 26 additional parameters modulate the last 26 logits for conservative variants. DirectForce uses them as vector gates instead. The eight localized logits are reflected across the hyperplane perpendicular to the constant vector, $l\mapsto l-2\operatorname{mean}(l)\mathbf1$. All 47 coefficients use bounded hyperbolic tangents. The per-channel maxima are $2.5/\sqrt{R^2+1.5}$ for the eight localization radii, $(0.008,0.003,0.001,0.0005,0.00025)/8$ at each projected tier and $0.012$ for each local neighbor channel. Tanh acts on a coefficient before summing charges. There is no final potential bias or saturation of the charge sum.

| Trainable part | Scalars |
|---|---:|
| Initial and final projections, 47 logit offsets, 26 auxiliary coefficients | 5,449 |
| Four vector mixes, $24(9+3\cdot17)$ | 1,440 |
| Four learned gains and shifts | 640 |
| Expansions and reductions, $152(3\cdot1224+1217)$ | 743,128 |
| Total | **750,657** |

The initial eight logit offsets are $-\operatorname{atanh}(0.375)$, the 15 projected offsets are $0.008$, and the 24 neighbor offsets start at zero. The initial weights therefore favor smooth positive interactions. The length scales, normalization, damping, coefficient bounds and initial offsets are design choices. No analytic reference potential or force is added. Setting all parameters to zero gives zero output for every variant. A nonzero-gradient count on one input establishes activity there, not identifiability of the parameterization.

## 6. The symmetric charge operator

### Directed support and overlap subtraction

Write $P_{ij}=1$ for an actual list entry, and zero otherwise. Include $P$ in the definition of $C$. The symmetrized edge weight is $C^s_{ij}=(C_{ij}+C_{ji})/2$. For a symmetric kernel $S$ confined to one partition define

$$
T^{\rm far}_{ij}=(1-\mathbf1_{i=j}-C^s_{ij})S_{ij}.
$$

The code computes $V(U^{\mathsf T}q)$ and subtracts the diagonal and two directed edge actions at half weight. For edges in different blocks $S_{ij}=0$. This is an exact removal of the symmetric tapered fraction in real arithmetic. Subtracting a single directed taper only would generally make the result asymmetric. An unreciprocated entry removes half of its directed fraction. The complementary part can remain in the far operator even when one list contains the pair. For the 16-site slab there is no uncovered far support.

The 24 short-range channels symmetrize the directed softened features by the same gather and transpose operation. The 15 ordinary projected channels are the five global, five averaged middle and five leaf actions. A directed impulse test separately measures error against the two arithmetic orientations and against an exactly symmetric matrix.

### Localized constant mode

**Scope of the additional basis.** The eight localized channels implement a continuous family of spatial dressings on one global Schur mode. This extends a finite set of scalar, site-only dressings. It changes the effective rank and the work per site. The pivot capacities in Section 3 count pivot slots only. They do not bound the rank of the dressed operator. The channel decomposition in the development record measures how much the predictions depend on this choice.

At $\lambda=50$, let $P$ denote the global pivots, $W$ the live inverse and $v=W\mathbf 1$. The rank-one dual $vv^{\mathsf T}$ gives the field $b_i=K_{iP}v$ and kernel $b_i b_j$. For $R\in\{1,1.75,3,5,8.5,14,24,40\}$ define

$$
d_{iR}=\frac{\exp[-(k_i-0.08)R/6]}{\sqrt{0.0009+b_i^2}},
\qquad f_{iR}(t)=\left(1-4\|x_i-t\|^2/R^2\right)_+ .
$$

The normalized integral of $f_{iR} f_{jR}$ over a common center $t$ is a scalar function of $\rho=\|x_i-x_j\|/R$,

$$
B(\rho)=(1-\rho)_+^4\left(1+4\rho+3\rho^2+\tfrac34\rho^3\right).
$$

To see this, scale to unit balls with centers at $\pm\rho$ along the first axis. At axial coordinate $u$ on the positive half of the lens the squared disk radius is $A=1-(u+\rho)^2$. Radial integration of the product gives $\pi(A^3/3+2u\rho A^2)$. Integrate from $0$ to $1-\rho$, double, then divide by the squared norm $32\pi/105$ of one unit ball profile. The resulting polynomial has degree seven. The qualification code checks the integral at nine distinct rational arguments with exact fractions. Beyond the support both functions are zero.

The effective action away from the diagonal is

$$
T_{ij,R}=b_i d_{iR}\, B(\rho)\,d_{jR}b_j.
$$

For these eight channels the near part uses $C^s_{ij}T_{ij,R}$ and the far part uses $(1-C^s_{ij})T_{ij,R}$ for $i\ne j$. The two parts have identical coefficients, so the implementation cancels their shared taper analytically. It skips $i=j$ and visits only supported pairs. The ordinary projected channels retain their explicit self and taper subtractions. This construction uses the derivative of the global inverse, the cross, the normalization and the screening factor. An independent dense reference is never evaluated by the model.

For $0<\rho<1$ the derivative of $B$ with respect to the displacement is
$$
-\frac{7}{4R^2}(1-\rho)^3(8+9\rho+3\rho^2)(x_i-x_j).
$$
It goes to zero at either endpoint. The Metal code implements the integral, its spatial pullback, its directional derivative and the second derivative needed by the small direct comparison. The CPU test differentiates a separately written polynomial and uses row blocks of at most 48 sites.

### Learned endpoint coefficients

Let $a_{ic}$ be the bounded learned coefficient and $T_c$ one of the 47 symmetric zero-diagonal matrices above. The implementation uses

$$
\widehat u_i=\tfrac12\sum_c \{a_{ic}(T_c q)_i+[T_c(a_c\odot q)]_i\}.
$$

Thus every pair has the endpoint factor $(a_{ic}+a_{jc})/2$. This arithmetic form admits a signed pair of positive dressings. For $M>\sup_i |a_{ic}|$, take $\gamma_i^\pm=1\pm a_{ic}/M$. Then $(M/4)(\gamma_i^+\gamma_j^+-\gamma_i^-\gamma_j^-)=(a_{ic}+a_{jc})/2$. The signs belong to two small dual matrices. The resulting action need not be positive semidefinite. For a nonnegative spatial factor $f\le1$ one may likewise write $f_i f_j$ as half the sum of the two products $(2\pm f_i)(2\pm f_j)$ minus four. Combine these terms before integration so the integrand vanishes outside the support. No cancellation of separately infinite integrals is used.

For fixed layout, coordinates, elements and screening, the coefficients are independent of charge. The map is linear in $q$, and its matrix is symmetric. In particular $u(0)=0$ and $u(2q)=2u(q)$. The proof freezes discrete tie choices. It does not impose a charge-independent ordering on coincident, otherwise indistinguishable points. Numerical tests exercise impulses, linear superposition, reciprocity and the zero parameter state.

## 7. Energy, force and mixed derivatives

Let $Y=(x,k)$ and $E=\frac12 q^\mathsf T\widehat u$. The reference scalar convention and this expression coincide. It follows from symmetry that

$$
E=\tfrac12\sum_{ic}q_i a_{ic}(T_c q)_i.
$$

This saves a second differentiated action. The direct check instead pulls the entire predicted potential back against $q/2$. For the five conservative variants both forms give

$$
g=\nabla_Y E,\qquad
\widehat F_i=-g_{x_i}-g_{k_i}D_i .
$$

This is the negative first derivative for the local tangent model $dk_i=D_i^\mathsf T dx_i$. It is exact for that choice of tangent in smooth real arithmetic. It is not a proof of a globally conservative vector field for a resampled, unknown screening law. In particular $D_i$ can differ from the analytic derivative of the sampled field. A change of partition, pivot order or neighbors can change the differentiated function. Rounding in reduced precision introduces further deviations. DirectForce uses a different readout, $q_i$ times a gated sum of 24 charge-weighted directed polar channels and two learned polar channels. It has no energy derivative constraint. The extra 26 parameters are assigned to those gates, so this control changes the location of those parameters as well as the force rule.

**Mixed derivative.** The loss is the mean squared potential error plus 12 times the mean squared error over all force components. Its output cotangents are $\bar u=2(\widehat u-u^*)/N$ and $\bar F=8(\widehat F-F^*)/N$. With $\dot Y=(-\bar F,-\bar F\cdot D)$, hold the loss cotangents fixed. For network parameters $w$ independent of $D$,

$$
\nabla_w\mathcal L=\partial_w\left[
\bar u^\mathsf T\widehat u+\tfrac12 q^\mathsf T\operatorname{JVP}_Y(\widehat u,\dot Y)
\right].
$$

For site descriptors $s$ including polar channels, write $t_c=T_c q$ and let a dot denote differentiation along $\dot Y$. The scalar to differentiate reduces to

$$
\sum_{ic}\big(a_{ic} A_{ic}+\dot a_{ic} H_{ic}\big),\qquad
H_{ic}=\tfrac12 q_i t_{ic},\qquad
A_{ic}=\tfrac12\{\bar u_i t_{ic}+q_i[(T_c\bar u)_i+\dot t_{ic}]\}.
$$

Symmetry moves $T_c$ from $a_c q$ to $\bar u$. The source derivative $\dot t$ includes coordinates of both ends of each edge, every pivot coordinate, the two inverse refinements and the moving taper. Differentiate the local network in direction $\dot s$, then reverse the resulting scalar with respect to the parameters. There is no need to store every hidden-layer activation for all sites. The independent small-slab comparison uses direct differentiation of the loss through the full potential pullback.

## 8. Tiling, numerical conventions and limits

Training crops use a compiled slab of at most 2,048 rows. The direct reference for checks extends to 4,160. Larger jobs use an outer width of 4,096. Global moments are gathered in one sweep and scattered in a second. Each block carries the indices of its ancestors and its own binary64 inverse data. The adjoint adds the incoming edge terms in stable order and reduces the pivot-coordinate contributions across blocks. A separate directional sweep supplies the loss coefficients for local parameter differentiation. Intermediate derivatives are evaluated on panels of at most 2,048 rows. A partition solve retains the entire 1,024-row block as a mathematical unit even when the requested outer tile is narrower.

The host holds linear-size arrays of descriptors, charge responses, neighborhood indices, cutoffs and local slopes. The largest common banks have 64 and 47 entries per row. A state may also hold a second copy of each for directional derivatives. Live pivot cross matrices and derivatives are confined to panels. There is no full site-by-site table in the six models. The legacy dense score check uses its original implementation and its original storage policy.

For larger orders a spatial index bins points into 40 Å cubes and tests neighboring cubes for support. Inside a bin the code evaluates distances and rejects entries outside the current support. Up to 4,096 rows it scans candidates without bin subdivision. With fixed ranks, fixed widths and bounded density, application after layout has linear-size storage and work proportional to the site count plus the number of candidate pairs. Layout construction includes sorting and tree queries. If all points fall within one cube, the locality work can grow quadratically. The absence of a quadratic allocation does not exclude quadratic work. Denser geometry is thus a separate performance regime.

- **FP32** uses binary32 feature and matrix operations. Some host reductions use binary64 accumulators. The latter are rounded before returning to Metal.
- **BF16** uses bfloat16 operands and results for the two wide hidden products in each layer. It keeps master weights, feature arithmetic, loss and derivative products in binary32. The derivative rule uses the rounded forward operands and full-precision tangents and adjoints. As usual for a reduced-precision training rule, the derivative of rounding itself is replaced by the identity. The comparison with direct differentiation uses this same rule.
- **Det16** uses a $2^{-30}$ grid and signed 64-bit addition for products in the pivot gathers. Localized-channel sums use fixed lane order with a $2^{12}$ scale before the same grid reduction. The hidden projection uses eight fixed groups, padding the last hidden width with seven zeros. Several transpose reductions have a fixed order independent of the requested width. The parameter reduction uses a $2^{18}$ loss scale on the grid, with an accumulator bound. The output byte test concerns potential and force. Parameter gradients are tested by relative error. Neither a different compiler nor a different processor is covered by the byte guarantee.

The CPU implementation shares only the discrete layout, data and parameter values. It forms its own cross matrices, uses direct binary64 linear solves, evaluates the localized polynomial in row blocks, and differentiates the potential through the force expression. Its custom spatial backward implements the charge derivatives needed for the mixed weight derivative. It is not a full coordinate Hessian oracle. The qualification compares all 750,657 gradient components by the relative Euclidean norm of their concatenation. The measured bounds are in [RESULTS.md](RESULTS.md).

## 9. Location of the numerical checks

[Regularity and impulses](results/phase1/algebra.json) include the inverse, rational integrals, analytic screening solve and zero-parameter witnesses. [Motion tests](results/phase1/symmetry.json) cover every new family. [Physical tests](results/phase1/physical.json) include the paired absolute origins and component decomposition. [Mixed derivatives](results/phase1/numerics.json) and [width and CPU checks](results/phase1/deterministic.json) use separate methods of differentiation.
