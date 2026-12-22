# Θ-Net v2 | Operators and numerical certificates

(c) 2026 Vlad-Andrei Pomirleanu

## Scope

Let \(n\) be the number of ordered sites. A row denotes the slots at one site. A represented operator is the completion defined by the sampled columns, sampled rows and residual edges. It need not equal an arbitrary dense array consistent with those observations. The claims below specify the data domain and the arithmetic for each operation. All model fields are binary32. Signed word updates use 64 bits. Some factorizations of the observations and independent score checks use double precision. Time is in milliseconds unless a different unit is specified. The coordinate unit for R1, R1-Scratch and R2 is Å. A and D use their archived coordinate units.

## 1. Conditional shears

Fix the drive \(d\), parameters, quantization exponents, binary32 evaluation order and masks during a shear stack. The projections act on row vectors. Set

\[
 F(q)=0.45\tanh(q/2+da+b),\qquad
 G(p)=-\gamma\tanh(pW+c)W^\top,\qquad
 \gamma=\frac{1}{\max(16,\|W\|_\infty)}.
\]

The norm in this expression is the maximum absolute row sum. The implementation also caps the denominator at \(10^{30}\). In the finite working range, \(\|F\|_\infty\le0.45\) and \(\|G\|_\infty\le1\). With the drive fixed, the Jacobians are symmetric. The first is diagonal. The second is \(-\gamma W\operatorname{diag}(1-\tanh^2(pW+c))W^\top\). The real updates \(p'=p+F(q)\), \(q'=q+G(p')\) each have a unit block triangular differential \(T\). Direct multiplication gives \(T^\top JT=J\) for \(J=\left(\begin{smallmatrix}0&I\\-I&0\end{smallmatrix}\right)\). This proves symplecticity for the conditional real map. A dependence of the drive on the input requires additional derivative terms. The assertion does not extend to an entire prediction or to arbitrary rounding operations.

For the word implementation let \(R=\mathbb Z/2^{64}\mathbb Z\). Let \(E_e\) truncate on a shared grid of spacing \(2^{e-30}\) and let \(D_e\) decode to binary32. The grid exponents for position and momentum use the leading magnitude bit of the whole respective stage input, with bounds 1 and 128. Use the same exponents on all row tiles. For all word pairs whose force and drift evaluations are defined, write

\[
 P'=P+E_pF(D_q Q),\qquad Q'=Q+E_qG(D_p P').
\]

Recompute and subtract the second increment from \(Q'\). The result equals \(Q\) in \(R\). Recompute and subtract the first increment from \(P'\) to recover \(P\). This argument does not require either increment to be invertible. It also holds across the signed boundary by modular cancellation. Induction in reverse layer order proves exact recovery of the encoded state. The initial truncation can discard low bits of a binary32 input. The separate subnormal check uses a suitable grid for each exponent band. It covers both signs and \(2^{23}-1\) nonzero fraction patterns per sign.

The differentiation convention uses unit transport through the grid encoding and decoding. The reverse rule first adds \(\bar Q' G_p^\top\) to \(\bar P'\). It then adds the resulting momentum cotangent times \(F_q^\top\) to \(\bar Q'\). Each parameter cotangent uses the same reconstructed argument and incoming cotangent as the stored-state reference. The gain derivative includes the derivative of the maximum at its selected row. At ties the reference convention applies. Induction proves equality of the two rules in exact arithmetic. Neither rule claims to differentiate the integer staircase at a jump. The numerical check compares the actual parameter derivatives, drive derivative and input derivative with an independent stored-state trace.

## 2. Row decomposition and storage

For \(n\le80\), the quotient has every pair, with the diagonal masked. For \(81\le n\le512\), a row has eight global pivots, four local pivots, their two directed crosses and at most twelve active residual neighbors. Above 512, one physical pivot slot stores both directions in separate channel groups. Eight global slots, four leaf slots and four reciprocal residual slots give a physical width of 16. The transpose exchanges directions and reverses the residual edges. It is an involution on valid slots.

In the folded chart, position contains the first eight slot vectors and momentum contains the last eight. Each slot has 32 features. This identification leaves the vector space of the 16 slots unchanged. It reduces the width acted on by each full shear to eight pairs of vectors. For one of these pairs, the first two attention heads use the position mask and the second two use the momentum mask. A missing half is zeroed on entry and after transport. The row mean and modulation use the union of the masks. The 224-column projection emits 32 bounded product coordinates and 192 query, key and value coordinates. The product coordinates split into two groups of 16. The readout applies the two 32-row blocks of the metric projection to the two halves, then restores the order of the 16 physical slots. This defines the same operator for a single interval and for each choice of row tile.

Within an anchored slot, transposition exchanges the two groups of 16 channels. The reverse of a residual slot reads the partner at its reciprocal index without changing its channel order. Neither rule changes the other kind of slot. Each map is a permutation of order at most two, and its transpose is the same map. A separate numerical control checks the permutation and its derivative for four combinations of pivot counts.

Partition the vertex interval into consecutive leaves of 64 sites with a possible final partial leaf. A row tile contains whole leaves except at the last boundary. The entry projection, each stage profile, transport, site and pair heads, metric and force evaluations use the same row partition. A zero tile size requests a single interval for comparison. The production interval has 4,096 rows. The shear drift also limits each internal operation to \(\min(C,\max(1,\lfloor4096/M\rfloor))\) rows for a rank-three input with \(M\) slots and configured chunk \(C\). The reverse drift uses the same rule.

A stage computes a masked row mean, a 39-bank modulation and a 224-column projection. In the folded chart, the bank acts on a leaf mean with a pointwise correction equal to one quarter of the normalized detail. The column products in the bank reduction have fixed width 64. The head computes the node and row projections separately. A profile stores its mixed context and the operands of the triangle product. The global summaries for the two operands and two directions have \(4nP_gd\) binary32 entries for \(P_g=8,\ d=4\), or 16,777,216 bytes at \(n=32{,}768\). This count excludes local pivots, residuals, masks and the stage interface. The folded operand buffer including all physical slots uses \(16nM\) such entries. It occupies 33,554,432 bytes at the same order.

For the folded geometry the contraction is a mean over the implicit inner index. The signal is \(\tanh((AB^\top)_{ij}/n)\) and its square. This normalization treats each inner site as mass \(1/n\). For a bounded completed field, it bounds the contribution of a coherent repeated row independently of the order. The derivative before the contraction is bounded by \(1/n\). It imposes no general bound on the derivative of the fitted factors. The smaller chart uses the square root of the admitted slot count.

For one attention head, \(s_{ij}=q_i k_j^\top/\sqrt{d_h}\). Masked rows have zero output. Let \(P\) denote the row softmax on the live slots and \(Y=PV\). In reverse order use

\[
 \bar V=P^\top\bar Y,\quad
 \bar s_{ij}=P_{ij}\bar Y_i(V_j-Y_i)^\top,\quad
 \bar Q=\bar sK/\sqrt{d_h},\quad
 \bar K=\bar s^\top Q/\sqrt{d_h}.
\]

The Metal row kernel reduces within the threadgroup. The backward pass reconstructs row probabilities. It needs no device array of shape \(n\times H\times M\times M\). The modulation takes \(z=\mathrm{RMSNorm}(x)\) to the masked value \(z+0.38b+0.12b\odot z\). Its reverse uses both the norm derivative and the sum of the broadcast bank contributions. The residual contractions read contiguous groups of four channels. Reverse edge maps and ordered reductions replace floating-point scatter additions.

For any fixed support, write one row operation as \(Y_i=f_i(X_i,w)\) after its interface fields have been evaluated. The input cotangents are the concatenation of the separate row products. The weight cotangent is their sum over tiles. Anchor reuse is handled by a separate gather adjoint. For an endpoint in the residual graph the reciprocal edge gives the transpose. Thus a change of legal tile width only regroups independent rows and the sum of weight cotangents. Forward bit identity also requires the same reduction order within a row, the same leaf boundaries, the same exponents and the same arithmetic kernels. A width-dependent matrix multiplication can violate this condition. The check at order 4,160 compares tiles of 64, 2,048 and 4,096 against the full interval, including the final partial tile. It checks the seven output fields and loss as binary words. It separately bounds each parameter-gradient error. This finite check gives no bound for an arbitrary machine, input magnitude or compiler.

A second check uses a four-sheet word of order 4,097. The field list also includes the sheet energies, the sorting indices, all four coordinate sheets, clash counts, the global volume and the log ratio. The untiled reference on Metal and PyTorch CPU uses a single differentiation trace. For this word, the MLX CPU reference uses a full-width computation with separate traces at the trunk and geometry interface. For a composition \(h\circ f\), apply \(D f^\top\) to \(D h^\top v\). The cotangent at this interface is sufficient for the two traces. A separate direct comparison on MLX CPU at order 2,048 checks this factorization. The reference does not certify derivatives at a change of discrete support.

The CPU reference pads the last site and slot projections to a multiple of 64 rows. It also pads the inputs to batched attention and short drift blocks. This avoids a separate matrix-vector or short batch kernel on a partial final leaf. Let \(J\) inject the live rows by zero extension. For every row-local map \(f\), including a map with nonzero bias, \(J^\top f(JX)=f(X)\). The incoming cotangent is \(J\bar Y\), hence rows outside the support contribute zero to the parameter derivative. The mean of a partial leaf uses the actual count. The shear grid uses the original global maximum. No graph operation treats a padded row as an extra vertex. The additional qualification tests use orders 4,097 and 4,103.

For fixed widths, the local intermediate arrays in a tile have \(O(B_{\rm tile})\) entries. Two tiles can be in flight. The primal and cotangent interface arrays, parameters, geometry, sparse products and saved terminal states are separate. The full memory bound is \(O(n)+O(B_{\rm tile})\) for a fixed number of stages. In particular a bound independent of \(n\) on the *total* live memory would contradict the size of the returned coordinates. The external first-order tape on large Metal runs evaluates an interface before the next operation and releases its local derivative trace after use. This bound concerns that execution path. The reference backends may retain an ordinary trace for an independent comparison.

### Endpoint and parameter adjoints

For each registered sparse phase write \(z_{it}=x_{j(i,t)}\) on a live slot. The remote term of the reverse map is
\[
  \bar x_j^{\rm remote}=\sum_{i,t:j(i,t)=j}\bar z_{it}.
\]
The graph operator supplies the gather for a reciprocal edge and the reductions for global and leaf pivots. A site receives the sum of its direct and remote derivatives. The endpoint tape stores the input and output arrays of each metric operation. During the reverse pass, recompute the slot operations on each row interval, then collect the remote terms and apply the transpose incidence once. This keeps intermediate derivatives of the metric, spring and short-range maps local to at most two active intervals. Work at the geometric interfaces remains linear in the order. The four spring updates use the same initial point as a tether. The reverse pass adds all four cotangents at that point, including both contributions when the first two arguments are identical. Inference uses the same endpoint program without its reverse closures.

With more than sixteen additive contributions to a shared tensor, use compensated FP32 summation. For the next tile value \(v\), previous sum \(a\) and correction \(c\), calculate
\[
  b=\operatorname{fl}(v-c),\quad u=\operatorname{fl}(a+b),\quad
  c'=\operatorname{fl}(\operatorname{fl}(u-a)-b).
\]
Initialize the sum with the first value and the correction with zero. Use \(u,c'\) in the next step. This adds one buffer per shared component, independent of the number of row slices. It does not impose equality of floating-point derivatives across arbitrary reduction orders. The relative bound is measured separately per tensor, with the smaller of the two maximum absolute entries as denominator. Equal zero tensors have zero error.

## 3. Two-level cross and orthogonal detail

Work in one real channel. Put the global columns in \(C\), the transposed global rows in \(V\), and the pivot intersection in \(K\). For a cross of width \(p\), set

\[
 K^\dagger_\lambda=(K^\top K+\lambda I)^{-1}K^\top,\qquad
 \lambda=\rho(\|K\|_F^2/p+10^{-4}).
\]

A positive \(\rho\) gives a positive-definite system for every \(K\). The reference uses an augmented QR solve. The small Metal path uses the regularized Gram factorization with its own reverse rule.

For orders through 512 set \(W(K)=K^\dagger_\lambda\). This is also the solution used to fit the earlier length and moment responses. For larger orders take one residual correction of the damped normal equations. With \(Z=K^\dagger_\lambda\), use
\[
  Z_0=Z+(I-ZK)\,[K^\top(I-KZ)-\lambda Z]/\lambda .
\]
The term \((I-ZK)/\lambda\) is the inverse of \(K^\top K+\lambda I\). Thus the correction vanishes in exact arithmetic. It reduces numerical sensitivity at the transition in the following polynomial.

For width eight use degree \(d=32\) and for width four use \(d=8\). For \(j=0,\ldots,\log_2(d)-1\), set
\[
  R_j=I-KZ_j,\qquad Z_{j+1}=Z_j+Z_jR_j.
\]
Use the identity \(R_{j+1}=R_j^2\) for the last two residuals. This avoids subtraction near zero. Induction gives \(I-KZ_j=R_0^{2^j}\). Each eigenvalue of \(R_0\) is \(\lambda/(\sigma_i^2+\lambda)\), where the \(\sigma_i\) are the singular values of \(K\). Put \(z=\|I-KZ_{\log_2(d)}\|_F^2\). For a threshold \(c\) set
\[
 t=\operatorname{clip}((c-z)/(3c/4),0,1),\qquad s=t^2(3-2t).
\]
Use \(c=0.00390625\) for the global map and \(c=0.25\) for a leaf. Define \(W(K)=Z_0+s(Z_{\log_2(d)}-Z_0)\). For a deficient block, \(z\ge1\) and the damped solution is retained. For \(s>0\), every singular value satisfies
\[
 \sigma_i^2>\lambda(c^{-1/(2d)}-1).
\]
Each eigenvalue of \(I-KZ_{\log_2(d)}\) is bounded by \(\sqrt z<\sqrt c\). The correction has a continuous first derivative at both endpoints. Within the transition, differentiate the scalar weight as well as both matrix terms. This polynomial is for pivot blocks. Contact dipoles use a separate direct inverse.

Let \(U=CW(K)\) and \(G=UV^\top\). In leaf \(b\), subtract \(U_bV_{P_b}^\top\) from its observed columns and \(V_bU_{P_b}^\top\) from its observed transposed rows. Mask out global pivot rows and missing local columns. Call the resulting two arrays \(C_b,Y_b\). Use \(X_b=C_bW(K_b)\) with the peeled pivot intersection \(K_b\). This removes the sampled global contribution before the local solve.

For orders above 512 apply a bounded change of scale to the weak directions of each leaf matrix \(T\) in \(\{X_b,Y_b\}\). The map is
\[
  T\longmapsto T\left[I+4\left(I-\frac{1.6T^\top T}{\|T\|_F^2+10^{-6}}\right)^{64}\right].
\]
The eigenvalues of the inner parenthesis are in \([-0.6,1]\). The even power implies gains between one and 5. The right multiplier is invertible. It preserves the column space, every zero row and the number of columns. It commutes with orthogonal changes of the pivot basis by conjugation. There is no lower rank guarantee on deficient data. For an incomplete leaf use zero rows for the missing sites. Apply the following orthogonal adjustment to the rescaled matrices.

### Orthogonality

Schur subtraction alone does not ensure Frobenius orthogonality. Let \(M_b\) be the diagonal mask of free rows and set \(T_b=M_bU_b(V_b^\top Y_b)\). Replace \(X_b\) by

\[
 \widetilde X_b=X_b-T_b\frac{\langle X_b,T_b\rangle_F}{\|T_b\|_F^2}
\]

when \(T_b\ne0\). Retain \(X_b\) at zero. Both factors in the subtraction have support in \(M_b\). Cyclic invariance of the trace gives

\[
 \langle G_{bb},\widetilde X_b Y_b^\top\rangle_F
 =\langle T_b,\widetilde X_b\rangle_F=0.
\]

Thus \(L=\bigoplus_b \widetilde X_bY_b^\top\) is orthogonal to \(G\). Distinct local blocks are orthogonal because their supports are disjoint.

Let \(R\) restrict an array to the active residual edges, with no duplicates, and let \(a\) be the observed entries there. Put \(g=RG,\ l=RL\). One feasible solution minimizes \(\|a-\alpha g-\beta l\|^2\). The implementation removes the component of \(l\) along \(g\) and fits the two coefficients in reverse triangular order. A redundant direction can retain unit coefficient. Write
\[
 S=R^\top(a-\alpha g-\beta l),\qquad \widehat A=\alpha G+\beta L+S.
\]
Then \(R\widehat A=a\). Both remaining orthogonality identities follow from the normal equations. Scalar changes of the two left factors preserve all earlier block identities. The fitting support excludes the pivot rows and columns. Exact active interpolation refers to that support. A ridge-regularized pivot intersection can have a nonzero fit error.

### Preserve the global amplitude with a second leaf direction

A small error in the fitted global scale affects distant blocks. At large orders, use another feasible solution when the local columns can absorb this discrepancy. In each leaf form
\[
 Q_b=\Pi_b\big((R^\top g)_{bb}Y_b\big),\quad
 J=\bigoplus_b Q_bY_b^\top,\quad q=RJ ,
\]
where \(\Pi_b\) denotes the free-row projection onto the kernel of \(X\mapsto\langle T_b,X\rangle_F\) above. This uses a sparse matrix action on four channels. By self-adjointness and idempotence of \(\Pi_b\),
\[
 \langle G,J\rangle_F=0,\qquad
 c=\langle g,q\rangle=\sum_b\|Q_b\|_F^2.
\]
If \(c>0\), set \(d=a-g,\ m=\langle g,l\rangle/c,\ e=\langle g,d\rangle/c,\ v=e q,\ w=l-mq\). For any scalar \(t\), the observed leaf vector \(v+tw\) gives residual \(r=d-v-tw\) orthogonal to \(g\). It is also orthogonal to the leaf vector if
\[
 A t^2-B t-H=0,\quad
 A=\|w\|^2,\quad B=\langle w,d-2v\rangle,\quad H=\langle v,d-v\rangle.
\]
Take \(t=(B+\sqrt{B^2+4AH})/(2A)\), \(z=e-tm\). The new left factor is \(t\widetilde X_b+zQ_b\). It has four columns. The three scales are \(G,tL+zJ,R^\top r\). Expansion gives exact active interpolation, and the two identities for \(r\) complete the proof of orthogonality.

The local rule requires \(c>10^{-12}\), \(\|l\|^2>10^{-12}\), \(64c^2>\|g\|^2\|q\|^2\), \(|1-\alpha|\le1/4\) and \(1/4<\beta<4\). It also requires \(64A>\|l\|^2,\ 8B>A,\ 64(B^2+4AH)>B^2,\ 1/4<t<4\) and \(16z^2\|q\|^2\le\beta^2\|l\|^2\). A failed check retains the two-column fit. This piecewise selection has a derivative with the branch fixed away from the listed boundaries. No derivative claim applies at equality. All dot products in the selection have fixed width or one summation over the observed edges.

These identities hold for the real projections with exact rank decisions. The finite code omits a projection with squared norm at most \(10^{-24}\). Let \(l_\perp\) denote the part of \(l\) perpendicular to \(g\). Keep this direction only if
\[
  \|l_\perp\|^2>\max(10^{-24},10^{-9}\|l\|^2,2^{-32}\|g\|^2).
\]
Otherwise use \(\beta=0\) for the discarded direction. If there are no observed local components, retain the unobserved chart at unit amplitude. When \(\beta=0\) the scaled local field vanishes, and the remaining two scales satisfy the one-column normal equation. For a dependent pair this suffices for the projected operator. On a near-dependent pair the unscaled normal-equation defect is bounded by the omitted column norm times the residual norm if the first equation is exact.

In a quotient with positive divisor \(d<2^{-12}\), multiply both numerator and divisor by \(2^{32}\) before division. Multiplication by this factor only changes the exponent of an ordinary binary32 value within range. Away from the rank decisions, the differential is unchanged in real arithmetic. For \(d>10^{-24}\), the new squared divisor exceeds \(2^{64}10^{-48}\). This exceeds the minimum normal binary32 value. In particular the derivative of the division avoids a subnormal square at the lower end of this interval. A bound on the denominator alone gives no error bound on arbitrary ill-conditioned inputs. The finite witnesses measure all three normalized inner products for each operand.

### Product and rank

Write \(A=U_AV_A^\top+T_A\) and \(B=U_BV_B^\top+T_B\) after absorbing the amplitudes. Each \(T\) is a direct sum of leaf products plus a residual. The product at requested coordinates follows from

\[
 AB^\top=
 [U_A(V_A^\top V_B)+T_AV_B]U_B^\top
 +U_A(T_BV_A)^\top+T_AT_B^\top.
\]

The last term expands into a block product, two block by sparse products and a common-neighbor sum. The residual support is reciprocal. A row has at most one edge in any one foreign leaf. In a requested edge \((i,j)\) between leaves, the mixed terms therefore use \(S_{A,ij}L_{B,jj}+L_{A,ii}S_{B,ji}\). Inside a leaf, include all local neighbors. At a local pivot the residual row and column vanish. At a global pivot both local and residual terms vanish on that side. These statements give all stored directions. The unrestricted dense product in the test is computed independently. With fixed \(P_g,P_\ell,B_{\rm leaf},M\) each small matrix, edge intersection and vertex row costs bounded work. A pass has linear time and storage. The hierarchy has two levels. There is no assumption of an unbounded sequence of nested approximation spaces.

The rank of a direct sum is the sum of its block ranks. Thin QR decompositions \(X_b=Q_bR_b,\ Y_b=P_bT_b\) reduce each nonzero singular spectrum to that of \(R_bT_b^\top\). For 512 complete leaves the maximum local rank is 2,048. For a rank-eight perturbation, at most eight singular values above any fixed positive cutoff can disappear. To see this, intersect the right singular subspace above that cutoff with the kernel of the perturbation. The dimension decreases by at most eight and the norm lower bound persists. This proves the certified lower bound for the global plus local operator in the specified rank witness. It gives no lower bound for zero data, for the operator after an arbitrary additional residual, or for the product of two arbitrary operators.

A second test bounds the rank of the full triangle with active residuals. Use the same seed 625 at order 32,768 and split the eight channels into four ordered pairs \(A_c,B_c\). Restrict the rows and columns to the four local pivot sites \(I_b\) in each of 512 leaves. Neither residual has support on these rows. The compression of \(T_AT_B^\top\) to \(I=\cup_b I_b\) is the direct sum

\[
 D_b=X_{A,b}[I_b](Y_{A,b}^{\top}Y_{B,b})X_{B,b}[I_b]^\top .
\]

An orthogonal coordinate restriction cannot increase a singular value. The other two terms in the product formula have combined rank at most 16. Thus the number of singular values of the full triangle above \(t\) is at least \(\sum_b \#\{\sigma_i(D_b)>t\}-16\). The numerical check uses a separate threshold \(10^{-5}\max_b\sigma_1(D_b)\) per channel. This threshold refers to the restricted blocks. It does not depend on the norm of the global field.

The separate integer check treats each stored FP32 factor as an exact dyadic scalar. Map the sign, mantissa and signed power of two into the residue ring modulo 65,521. The image of two is a unit. Apply this map before the matrix products, reduce after each product, and sum the 24 signed terms of each determinant. The largest dot product is bounded by \(64(65{,}520)^2 < 2^{39}\). A nonzero residue proves that the real determinant is nonzero. A zero residue gives no lower bound for that block. If a channel has \(q\) nonzero determinants, the real product of the represented operators has rank at least \(4q-16\). This certificate concerns the unrestricted mathematical product. The output stores only the requested entries. The test does not imply a rank guarantee for arbitrary fitted weights or zero input.


Repeat the argument on the first input to the triangle map of the initialized Graph A model, with the native pivot selection, order 32,768 and seeds zero, one and two. A second coordinate restriction gives a numerical test with a larger subspace. In each leaf choose the first sixteen rows in index order for which every residual neighbor is in that leaf. Their number before selection must be at least sixteen. On this set \(J_b\), each restricted nonglobal block is
\[
  W_{A,b}=X_{A,b}[J_b]Y_{A,b}^\top+S_{A,b}[J_b,:]
\]
with 16 rows and 64 columns. Its columns are confined to the same leaf. The compression of \(T_AT_B^\top\) is therefore the direct sum of \(W_{A,b}W_{B,b}^\top\). Compute its 512 small singular spectra and use the same perturbation bound of sixteen. Record the four numerical counts before subtraction and the minimum lower bound after subtraction. Report the anchor and interior tests separately. Also record the singular counts of the local product before residual and global addition. This last calculation reduces the product to \(R_{X_A} R_{Y_A}^\top R_{Y_B}R_{X_B}^\top\) by thin QR factorizations. A large interior count can include ranks contributed by the residual edges.


The accuracy experiment uses orders of 2,048, seeds 13, 29 and 79, eight common anchors, four extra anchors per leaf, two within-leaf and two between-leaf edges per eligible row, and independent noise of scale 0.002. The global and local random factor scales are 0.16 and 0.68. A cyclic cross-link has amplitude scale 0.45. Both methods have the same residual support. The flat method has fewer pivot observations. Define

\[
 e=\frac{\|\widehat A\widehat B^\top-AB^\top\|_F}{\|AB^\top\|_F}.
\]

The certificate requires \(e_{\rm flat}/e_{\rm two}\ge2.5\) for **each** planted pair. This is a finite comparison. A matrix supported on a missing entry and the zero matrix have the same samples. Multiplication by a matrix with a nonzero corresponding column separates their products. Thus the observations alone cannot imply a universal relative gain.

### Equal-storage control with independent operators

The second family tests five seeds, 103, 107, 109, 113 and 127. Each leaf has a uniformly sampled set of 16 interface rows. A common eight-column Gaussian feature array has scale 0.42 on these rows and 0.12 elsewhere. The independent four-column leaf array has scale 0.68 off the interface and zero on it. Apply native normalized pivoted Cholesky to the global features, then to the leaf features on the remaining rows. Zero-pad both feature arrays to width 48 before selection. Record both sets of pivots. The first 48 available sites in each leaf form a cyclic support, after removal of all pivots.

After selection, draw independent matrices \(GJ_8G^\top\) and \(\bigoplus_b F_bJ_{4,b}F_b^\top\) for each operand. Here \(G,F_b\) denote the two feature arrays in this control. Each \(J\) is a skew matrix with unit singular values, conjugated by an independent Gaussian QR frame. Add a cyclic link to the next leaf on the 48-site support with independent amplitude of scale 0.45. Add independent Gaussian noise of scale 0.002 to every entry. The generator for the operators uses the feature seed plus 10,000. The eight global pivots are identical across the two approximations. The flat map has two sets of eight directed observations and twelve active slots. The hierarchical map has two sets of twelve observations and four active slots. Each row thus reserves 28 positions. The flat map gets the same nearest and inter-leaf edges plus eight extra local edges. The number of reserved positions is fixed even for rows with missing edges. The test is conditional on the feature model.

Two development series use seeds 1,009 through 1,072 and 2,003 through 2,130. Stress controls multiply leaf features on the interface by 0.1, 0.5 or one relative to the interior, or increase the input noise to 0.02. These controls give empirical ratios. The integer certificate applies to the two smaller registered families.

### Integer enclosure of the improvement

The real input matrices are the two stored FP32 arrays. Test two numerators for each representation. In the first, multiply the two represented matrices as real numbers, including the products of their stored factors. In the second, take the actual dense FP32 output as a fixed array. In both tests, the reference is the exact real product of the inputs. All operations in this certificate after conversion use integers.

Write \(H(a)=\lceil\sqrt{\sum_{ij} a_{ij}^2}\rceil\) for an integral array. If two arrays in common units have Frobenius errors at most \(r,s\), their product with one transpose differs from the product of the integer representatives by at most
\[
  \Delta(a,b,r,s)=rH(b)+sH(a)+rs.
\]
Expand the product of the perturbed factors and apply submultiplicativity three times. This bound also applies to the direct sum of the leaf products. Discarding all off-block entries is an orthogonal contraction in the Frobenius norm.

1. Round the input arrays to the nearest multiple of \(2^{-18}\). The radius of each array in these units is \(n/2\).
2. Round each stored factor of width \(k\) to \(2^{-22}\). Its radius is at most \(\lceil\sqrt{nk}/2\rceil\). Form the global and leaf products with signed integers. Add them before the shift. Apply a floor from \(2^{-44}\) to \(2^{-18}\) and add the active residual rounded to \(2^{-18}\). In these new units the total radius is \(3n/2+\sum\lceil\Delta/2^{26}\rceil\), with one term per factor pair. The floor contributes \(n\), and the residual contributes \(n/2\).
3. Multiply the two inputs and each pair of represented arrays in integer units of \(2^{-36}\). Apply \(\Delta\) separately to the target and the approximation. Call the resulting bounds \(d_t,d_a\).
4. Set \(s=2^{24}\). Floor the signed product difference to units of \(2^{-12}\). Write \(q\) for its integer sum of squares. An interval for the true error norm in units of \(2^{-36}\) is
\[
 [\max(0,s\lfloor\sqrt q\rfloor-b),\ s\lceil\sqrt q\rceil+b],\qquad
 b=d_t+d_a+ns.
\]
For the actual FP32 output, subtract the floored integer reference from that output rounded to \(2^{-12}\). Use \(b=d_t+3ns/2\). This test does not require an error model for the FP32 matrix multiplication. Apply the same lower bound to the reference itself with \(b=d_t+ns\) to check that the denominator is positive.
5. The common denominator cancels. Require a positive lower two-level error and compare the lower flat error with the upper two-level error by integer cross multiplication. Compute the displayed lower bound by flooring to 0.001.

The conversions multiply by powers of two. Each input must be finite. Factor integers have magnitude at most \(2^{29}\). The largest sum has at most twelve products with a bound of \(12\cdot 2^{58}<2^{62}\). The integer matrices for each large product have entries of magnitude at most \(2^{25}\). Thus any partial sum has magnitude at most \(2048\cdot2^{50}=2^{61}\). A difference fits in signed 64 bits. Each row norm has a separate bound before squaring. Add the row totals and evaluate all square roots with arbitrary precision integers. The replay repeats each witness on each processor. A separate exact test uses arbitrary precision entries in units of \(2^{-96}\) on small matrices.

## 4. Projective contact dipoles

Each nonempty plaque \(m\) contains at most nine live entries near a selected center in the upper triangle. Let \(h\) denote the log likelihood ratio and \(\beta>0\). Subtract the largest selected logit before exponentiation. The probability vector \(w_m\) is the normalization of \(\exp(\beta h)\) on that support. If \(B_m\) has columns \(e_i-e_j\), define

\[
 d_m=B_mw_m,\qquad
 \ell_m=\sum w_{ij}^{(m)}d_{1,ij},\qquad
 \mathcal B_m=\log\sum_{(i,j)\in\mathcal P_m}\exp(h_{ij}).
\]

The posterior and dipole are invariant to a common additive logit shift. The evidence changes by that shift. The dipole has zero total mass. Its outer product has rank one when its column is nonzero. A closed four-edge rectangle has the incidence relation \(b_{11}-b_{12}-b_{21}+b_{22}=0\). A solve with all edge columns can therefore have singular unshifted Gram matrix. A positive shift already regularizes that matrix, but leaves distinct edge penalties. The quotient retains one collective degree of freedom per plaque. Its lifted displacement acts on the whole column. A small barycentric length error alone cannot guarantee an individual distance below 8 Å. The coordinate test counts each reached pair explicitly.

Sheet \(s\in\{0,1,2,3\}\) enables nonempty plaques with \(m\le s\). Set the other columns to zero. Let \(D\) denote the resulting \(n\times3\) matrix and \(W\) the positive band plus positive chord update. For \(\lambda>0\),

\[
 H=D^\top W^{-1}D+\lambda I,\qquad
 z^\top Hz=\|W^{-1/2}Dz\|^2+\lambda\|z\|^2>0\quad(z\ne0).
\]

For rows \(a,b,c\) of \(H\), the inverse has columns \(b\times c,c\times a,a\times b\), all divided by \(a\cdot(b\times c)\). The scalar triple product is positive. Multiplication by \(H\) proves the inverse identity by alternating multilinearity. These are the three cofactor directions of the oriented row plane pairs. The formula requires one determinant per sheet and no inverse iteration. The implementation symmetrizes the computed Gram matrix before this solve. The shift protects the exact matrix even with repeated or empty columns. The state increment uses \(W^{-1}D H^{-1}\) and the radial demand at \(D^\top X\). The operation is translation invariant.

The collective binding term on an enabled plaque is

\[
 0.62\left(\sqrt{\|d_m^\top X\|^2+10^{-6}}-\ell_m\right)^2
 - b_{\rm bind}-b_{\rm col}\mathcal B_m .
\]

A corridor contains all indices within three positions of an endpoint of an enabled plaque. Relief modifies unsupported springs incident to that corridor on the current sheet. A different sheet cannot enable this operation. The backbone, rigid motions and excluded volume retain separate terms. The minimizing chart is selected by energy, with the first index at a tie. A derivative follows the selected chart with locally fixed eligibility, support and chart. The paired matrix ablation restores 27 columns, a regularized iterative inverse and edge binding. It tests that joint change.

For a sparse patch centered at \((a,c)\), all live weights vanish outside \(\{a-1,a,a+1\}\times\{c-1,c,c+1\}\). Intersect each set with the site interval. Gather the three source rows and reduce their integer encodings against each of the three target indices. A clipped index contributes zero at an invalid row. The largest exponent in these rows equals the largest exponent of the entire patch. Each endpoint receives the same integer sum as in a full sorted incidence reduction. The bound is \(3M\,2^{30}<2^{63}\) for \(M\le36\). Apply the transpose by reading the endpoint cotangent at each column index. The earlier support mask sets off-patch derivatives to zero. This step takes \(O(nM)\) work including output and mask formation. No comparison sort is needed.

### Orientation and seams

For each rigid fit, center both point sets. If \(X^\top Y=U\Sigma V^\top\), use \(U\operatorname{diag}(1,1,\det(UV^\top))V^\top\). This proper rotation minimizes the squared fit error by the signed trace inequality. Two global scaffold signs are tested. The coarse vote uses at least three distinct non-collinear rigid stem centroids. A negative body identifier represents a free arc and contributes no stem. When the test fails, the coarse weight vanishes. Local star volumes retain a signed statistic. This avoids an invalid coarse vote. It gives no theorem that an observation determines the target chirality.

At an admissible coaxial junction the two ends lie on a common open boundary. The gap bound applies to the two consecutive strands, with the opposite endpoints at least twelve indices apart. A gap of two permits one free site. A branched boundary of degree two is an optional additional case. Greedy end matching and the component check exclude cycles. A common screw coordinate traverses each retained chain of stems. Reversal exchanges the two strands. Rigid updates use rotations with positive determinant. The finite-span correction projects onto one translation per joined body and one independent translation per free site. If \(Z\) is the matrix of normalized membership columns, \(Z^\top Z=I\). For the nonnegative spring Laplacian \(L\) and positive ridge \(\eta\), the restricted inverse is \(Z(Z^\top LZ+\eta I)^{-1}Z^\top\). Every displacement in its image leaves each body distance fixed.

For \(n\le512\) an optional second scaffold uses stack multiplier 5. Take the terminal two rungs at each end of a proposed seam. For \(n\le85\) require primary marginal probability at least 0.20 for every rung and mean at least 0.40. Above 85 use 0.30 and 0.60. Reject any change of an occupied mate. Recompute the rotation system and reject positive genus. Accept an added seam only if the path matching still realizes every old opposite pair in its original order, followed by the new pair. Induction over candidates preserves the original matching, planarity and all old welds. Only the discrete backbone changes. The partition function, mode score and marginals still refer to the first calculation. The statistical controls use this primary ensemble. The second scaffold has no role above 512 or when coaxial matching is disabled.

For a sheet with centered field \(Y\), form \(P=ZZ^\top\), \(C=Y^\top Y/(\|Y\|_F^2+10^{-6})\) and \(B=PY\). Add the displacement
\[
 (s-1)B+\xi B(C-I/3).
\]
The covariance is separate on each sheet. Its eigenvalues lie in \([0,1]\), and the trace of the trace-adjusted term differs from zero by \(10^{-6}/(\|Y\|_F^2+10^{-6})\). The action at each body center has principal multipliers between \(s-\xi/3\) and \(s+2\xi/3\) for \(\xi\ge0\). Each site in a body receives the same displacement. Under any orthogonal change of axes \(Q\), \(C\) becomes \(Q^\top CQ\). The displacement therefore transforms by right multiplication by \(Q\). Removing the center before forming \(C\) also makes the displacement invariant under a common translation. The later restricted steps preserve the body distances by the same membership argument.

### Proper orientation and a smooth training diagnostic

For two \(n\times 3\) coordinate fields \(X,Y\), write \(X_c,Y_c\) for the centered fields and \(K=X_c^\top Y_c\). The determinant of the unrestricted least-squares orthogonal fit has the sign of \(\det K\) if \(K\) has full rank. Indeed, the orthogonal polar factor of \(K\) attains the largest trace against \(K\). The signs of its determinant and that of \(K\) coincide. A singular \(K\) admits an arbitrary sign in a null direction.

Let \(T_X(i,j,k,l)\) be the determinant of the three rows \(X_j-X_i,X_k-X_i,X_l-X_i\). Apply the Cauchy–Binet formula to the product of \([\mathbf1,X]^\top\) and \([\mathbf1,Y]\). Subtracting the first row in each minor gives its oriented tetrahedral determinant. Taking a Schur complement with respect to the entry \(n\) gives the identity
\[
  \sum_{i<j<k<l} T_X(i,j,k,l) T_Y(i,j,k,l) = n \det K.
\]
Only the \(3\times3\) matrix is required in a fit.

For the diagnostic use \(H=K/\sqrt{\|X_c\|_F^2\|Y_c\|_F^2+10^{-12}}\) and \(j(X,Y)=\det H/\sqrt{\det(H)^2+10^{-6}}\). Take \(z=(j(X_+,Y)-j(X_-,Y))/2\) for the two initial proper fits. The continuous vote before the discrete selection is divided by \(0.001+0.04a I\), where \(a\) is the far weight and \(I\) indicates the presence of a valid rigid-centroid star. If the result is \(s\), the added loss before weighting is
\[
  \sqrt{1+s^2}-zs .
\]
This loss is positive for finite \(s\), with derivative in \([-2,2]\) and second derivative \((1+s^2)^{-3/2}\). The target expression is detached. Gradients propagate through the local and valid far votes. The sign branch has no derivative. Preparation and inference have no access to \(Y\). The statistic concerns the two initial fields. The final coordinates can have different signs after relaxation. This additional loss was tested at weight 0.015 in the training folds. Its weight is zero for the timed experiment.

### Motion of the screw centers

For either initial orientation, let \(X\) be its centered field, \(P\) the body projector, \(C=PX\) and \(Q=X^\top X/(\|X\|_F^2+10^{-6})-I/3\). A site has normalized parameter \(t_i=2i/(n-1)-1\) and free indicator \(f_i\). The first six columns are \(X,XQ,XQ^2,tX,t^2X,fX\). At each of the offsets \(1,2,4,8\) let \(l,r\) be the backward and forward displacements from the site to the clipped endpoints. Write \(T=r-l\), \(B=r+l\) and \(u(d)=d/\sqrt{1+\|d\|^2}\). Append six vector fields
\[
  B,\quad T,\quad f B,\quad tT,\quad 5 u(l)\times u(r),\quad 5 u(T)\times u(X).
\]
Every column commutes with a proper rotation. The cross products are axial under a reflection. For each column \(v\), first apply \(P\) and center the result. Remove a common rotation of the centers by subtracting \(\omega\times C_i\), with
\[
 [(\operatorname{tr}(C^\top C)+0.1)I-C^\top C]\omega=\sum_i C_i\times v_i.
\]
The matrix is positive definite since its quadratic form at \(z\) equals \(0.1\lVert z\rVert^2+\sum_i\lVert C_i\times z\rVert^2\). The small ridge prevents an exact projection onto the rotation complement.

Denote the remaining design by \(F\), with three rows per site. For each sign, find the mean \(d\) of the residuals of the proper target fits to \(X\). Take each training word and each of its signs with equal weight. Let \(D\) take first differences along the backbone. Accumulate
\[
 A=\mathbb E[(F^\top F+3(DF)^\top DF)/n],\qquad h=\mathbb E[F^\top d/n].
\]
The equation for the retained columns after restriction is
\[
 [A+0.15\operatorname{diag}(A_{ii}+0.01\operatorname{tr}(A)/30)]c=h.
\]
The trace term is formed before restriction. Every positive-trace fit is strictly positive definite. The solution uses no validation coordinates. Controls are independent between the two ribbon tasks. For the selected sign add \(sF_i c/\sqrt{1+\|F_i c\|^2/36}\) to the target of the contour relaxation. The shift is bounded by \(6s\) Å and is constant on each joined body. The angular vote precedes this shift. The shift does not alter a within-body vector. This response is confined to orders at most 512.

The selected control uses the 24 chord columns after the first six. The coefficient table contains all thirty entries per task, including the six fixed zeros. The gain is 0.35 through 85 sites and 0.80 at 86 through 512 sites. Flanking attenuation has amplitude 0.50 on the active sheets.

### Training intervals and parent resampling

For a fixed length \(m\in\{42,48,54\}\) count each contiguous string in the current training pool, once per occurrence within each distinct word. For a parent longer than \(m\), keep only occurrences with count one. Let \(u\) count the sites of the occurrence with a partner in the occurrence and \(v\) the sites with an external mate. The score for the internally paired rule is the ordered tuple
\[
  (u-2v,-v,-|2i+m-n|,-i)
\]
for a window that starts at index \(i\). Keep the lexicographic maximum. This gives at most three intervals per parent and has no target input. All versions of a training word use the same intervals and the same fold. The scored windows of length 45, 48 or 52 have separate identifiers. Every fold includes an explicit comparison between the training interval identifiers and the excluded observations.

Draw the ordinary training entry with zero-based index \(k\) at step \(t\), starting with \(t=0\). For a positive period \(p\), if \(t+1\) is a multiple of \(p\) and this parent has \(h>0\) intervals, use interval \((k+\lfloor t/p\rfloor)\bmod h\) in order of increasing length. Slice the training target only at this stage. In every other case use the full entry. Period zero uses no intervals. For paired comparisons use the same initial weights, entry indices and update count in both cases. The interval study uses seed zero. A bootstrap replicate uses one parent multiplicity for all windows and both states. The three timed seeds have a separate paired evaluation.

### Conditional training controls

Within one sequence task, let \(g\) range over the distinct training words. Write \(E_g\) for the upper triangular live support with index separation at least 12. Let \(T_g\) be the union of the true close pairs for all conformations of that word. Only words with a nonempty \(E_g\cap T_g\) contribute to the conditional log likelihood. A word has unit total response, with equal mass \(y_{ge}\) at each such intersection. The feature vector \(z_{ge}\) uses the four symbols, local antiparallel offsets, ribbon topology, partner offsets and the two unlabeled geometric fits. The fitted field is a linear predictor. For positive \(\lambda\), its objective is

\[
 \Phi(w)=\sum_g\left(\log\sum_{e\in E_g}\exp(z_{ge}^\top w)
          -\sum_{e\in E_g}y_{ge}z_{ge}^\top w\right)+
          \frac{\lambda}{2}\lVert w\rVert_2^2.
\]

For each word the Hessian contribution is a feature covariance under the softmax probabilities. Thus \(\nabla^2\Phi\succeq\lambda I\), and the real-valued problem has a unique minimizer. The stored FP32 coefficient vector is a finite optimization result. The arithmetic check refits the same model on the enrolled training partition and compares the serialized values. It gives no claim of exact optimality. At inference the mean of the estimated logits on the observed support is subtracted. The geometric logit and the trunk log ratio are combined before recruitment. Selection, dipole weights and flanking masks then use no label information.

Two fits supply the final field. The first uses 315 columns and equal word weights. The second augments the design with 183 terminal and face descriptors, 149 probability and entropy descriptors and 256 oriented symbol-triplet indicators. For words \(g,k\), let \(m_{gk}\) be the largest number of matching positions under a contiguous alignment of the shorter word inside the longer. Set
\[
  K_{gk}=\exp[-12(1-m_{gk}/\max(n_g,n_k))]
\]
when \(\min(n_g,n_k)\ge0.77\max(n_g,n_k)\). Set it to zero otherwise. The diagonal is one. Normalize \((\sum_k K_{gk})^{-1}\) to unit mean across the training words. These positive weights multiply the likelihood contributions in the second fit. The ridge term is unchanged. The Hessian bound therefore still holds. Compute both coefficient vectors from scratch inside each training fold.

For each of the two length regimes, extend the first coefficient vector to 903 entries by zero padding. Form the registered weighted sum of the two vectors before storage. Only the merged field is evaluated at inference. The ridge factors, mixing coefficients and estimated screw shapes are part of the numeric controls. The reported count uses all four stored vectors of 903 entries. Even if the four intermediate 315-column fits were retained as separate controls, their additional 1,260 entries would keep the count inside the specified interval.


There are two distinct supports in this experiment. The trunk stores the represented pivot and residual pairs. The small-order geometry can read every pair through the site field. Outside the represented support, zero is the pair contribution before site decoding. The live support for recruitment excludes the central duplex rungs and the welded pairs. For short words use the intersection of this support and the represented support. For words of length 86 through 512 use the complete eligible support after the two exclusions. In each case use the same domain for calibration and for prediction. Stage 2 of the contact tables reports the recruitment domain. The spring attenuation still uses the represented support. Above 512 sites all queries use bounded row tables.

Let \(r_1,r_2\) be the two distances in the properly fitted screw frames. A bounded term for geometric accessibility is
\[
  k(i,j)=\frac{a}{1+\left(\max(0,r_*-8)/s\right)^2}.
\]
For \(n\le85\), use \(r_*=\max(r_1,r_2)\). Otherwise use \(r_*=(r_1+r_2)/2\). The constants \(a\) and \(s\) are the registered amplitude and length in Å, respectively. This term promotes pairs near the capture radius. It gives no guarantee that the selected sheet will close the dipole.


A separate bounded least-squares fit uses median distances within observed antiparallel stacks. For radius \(r\), twist \(t\), azimuthal offset \(\phi\), axial offset \(h\) and rise \(b\), the screw distance at signed offset \(k\) is

\[
  \rho(k,s)^2 = 4r^2\sin^2((kt+s\phi)/2) + (kb+sh)^2.
\]

The same-strand class \(s=0\) uses up to four steps. The other class \(s=1\) uses up to two steps in either direction. A class requires at least twelve measurements. The angle parameters are in radians. All lengths are in ångströms. The fit restricts the pitch and twist to positive values. Interpolation with the reference parameters can delay the fitted screw constraint until after the global sign calculation. A final proper body alignment preserves the specified within-cylinder geometry at the end of scaffold construction.

The calibration unit is a digest of the observed word. In each of five folds the trunk state, screw parameters, intensity coefficients and prior exclude every entry of the validation fold. The independent validation pass uses all training groups. The group assignments are stratified at 85 symbols. Short windows of lengths 42, 48, 54 and 60 provide an additional sign check. The separate geometry study uses windows of lengths 45, 48 and 52. This study favors internal pairs and penalizes external mates. These windows retain their original training fold. A repeated word of the same length anywhere in the training partition is excluded. The short-window scores have a different sample space from those of complete chains. They have no weight in the reported test means.


## 5. Ribbon partition and sparse geometry

A word uses symbols \(0,1,2,3\) and complement \(x\mapsto 3-x\). Within the stack grammar the allowed pair weights are 1.65, 3.10 and 0.88, with symmetric orientation. The initiation weight is 0.055 and the continuation multiplier is 2.8. Through order 300 use the exact finite grammar. At larger orders reserve long stems first and apply a width-96 band partition to the unoccupied intervals. This defines a restricted partition. It does not sum over all possible sets of long stems.

For each seven-symbol word, store endpoints of its reverse complement. A candidate at \(i,j\) has span at least 96 and no upper span cutoff other than the word length. Retain at most twelve endpoints per row. A frequent word uses boundary endpoints, quantiles and the neighbors of the central reflection. The sparse stack recurrence extends a retained \((i+1,j-1)\) by one. A missing continuation permits a direct check within the final width. Process maximal runs in decreasing length, then increasing left and decreasing right index. Accept a ladder only inside a single open interval. Split this interval into its exterior and interior gaps. Within a retained ladder of length \(r\), the partition is

\[
 Z=1+\sum_{s=2}^r I\,T^{s-1}\prod_{j=0}^{s-1}a_{i+j,k-j}.
\]

Here \(I\) and \(T\) denote initiation and continuation, and \(a\) is the complementary pair weight. A rung marginal sums all prefix probabilities that contain it. Work in the log domain. For canonical seven-symbol seeds each additional rung increases the prefix weight, and the length-seven weight exceeds one. A selected run therefore consumes both occupied intervals. The noncrossing invariant follows by induction over the gaps. Verify it by a stack scan and an independent count of boundary cycles in the ribbon permutation. A repeated word with many possible partners can lose a true ladder during pruning. An arbitrary span is permitted. Universal recovery at every span is not asserted.

The corridor comparison implementation uses ordered buckets, a deterministic run sort and an interval map. This gives an \(O(n\log n)\) time bound and linear storage for fixed alphabet, seed cap and band. The band dynamic program costs \(O(nW^2)\) for fixed width \(W=96\). The production path has the same candidate and tie order. It replaces each binary search by a pointer that moves only one way in its word bucket. Each endpoint can move a pointer at most once in either direction. A bounded sort within each row precedes one stable counting sort by length. Four levels of 64-bit occupancy words index the open gaps. They suffice for the supported domain through one million sites. A predecessor search moves up at most three levels and returns along the leading occupied bits. A deletion or insertion changes at most four words. Each accepted ladder consumes two disjoint intervals of its length. With the specified positive factors each fully complementary retained run is favorable. The total length of processed admissible runs is at most half the word length. Thus the production partition uses linear time on this bounded index domain and the declared grammar. The comparison path keeps its logarithmic bound. Changing the word width, the population cap or the pair weights requires a new bound.

The seam sorter also has a fixed gap range. It visits exits in ascending order, groups by gap and total rigid length, and scans the lengths in reverse order. A partial acyclic component is a path. Store the other free end for each of its two free ends. A link between those ends would close a cycle. Any other accepted link joins two paths. The two remaining free ends become a new pair in constant work. This gives linear total work on the candidate list.

### Sparse projection for orders above 512

Use 32 landmark distances to the backbone and observed rungs and seams. Let \(Q\) be the array of squared distances from landmarks to all sites and let \(Q_0\) restrict its columns to the landmarks. Form the double-centered cross

\[
 B_{ij}=-\tfrac12\left(Q_{ij}-\overline Q_{\cdot j}
                        -\overline{Q_0}_{i\cdot}+\overline{Q_0}\right).
\]

Diagonalize only the \(32\times32\) landmark block. For the leading three eigenpairs \(U,\Lambda\), extend by \(5.9B^\top U\max(\Lambda,10^{-4}I)^{-1/2}\), with the maximum taken entrywise on the diagonal. A bounded deterministic oscillatory coordinate separates equal geodesic columns. The best proper screw fits use only small covariance matrices. Six projected stress steps use a positive band \(A\) and a bounded-rank correction \(ZZ^\top\). The identity

\[
 (A+ZZ^\top)^{-1}=A^{-1}-A^{-1}Z(I+Z^\top A^{-1}Z)^{-1}Z^\top A^{-1}
\]

follows by left multiplication. It requires a band solve and a small positive-definite solve. The subsequent sheet calculation uses four copies of the vertex coordinates. It visits only stored slots, backbone neighbors, up to three dipoles and nearby cells for repulsion. The final body translations preserve all distances within a rigid component.

For a radius \(r\), use integer cells \(\lfloor x/r\rfloor\) on each axis. Pack three offset coordinates into one 60-bit key. Stable radix passes sort the points. Points closer than \(r\) have cell-coordinate differences in \(\{-1,0,1\}^3\). Visit each occupied cell once internally and merge the sorted list with its thirteen positive shifts. The guard interval prevents a carry between coordinate fields. Every unordered candidate is examined once. The test removes backbone neighbors and applies the exact squared-radius comparison. For maximum occupancy \(K\) the work is \(O(nK)\). A cell with more than 256 sites causes an explicit range error. No correctness or runtime claim applies to rejected clouds. The control radius for reported clashes is 3.6 Å. The denominator for the fraction is the number of sites. A count per all possible pairs would hide a linear number of defects.

The qualification trace samples named arrays at Python line boundaries during the forward pass. It checks shapes in the partition, preparation, trunk, metric and sheet calculations. The required intermediate shapes include \(32\times n\) for the landmark cross, \(2\times n\) for the band, \(4\times n\times 16\times 3\) for sheet displacements and \(4\times n\times 16\) for the phase. The trace cannot observe an unnamed allocation inside a compiled expression. The storage bounds for those expressions follow from the loop extents and the field dimensions. The independent peak counters measure actual device allocation in the timed passes. At 32,768 sites a single FP32 field of shape \(4\times n\times n\) would require 17,179,869,184 bytes.

The small-order sheet implementation uses the dense metric and all background springs through order 512. Between 301 and 512 the grammar already uses corridors. The change of grammar and the change of geometry are separate.

### Graph observations and the D projection

For a large graph, the native path computes local mode covariances and site codes and then runs pivoted Cholesky on normalized site features. Each step subtracts the squared new factor from the remaining diagonal and chooses a maximal free site. A second pass selects up to four additional sites within each leaf. Neighbor searches use the sparse edge lists. One breadth-first pass per landmark evaluates hop distances. Correlated spans use a bounded forward window and a stable radix ordering of the retained positive binary32 scores. General arbitrary degree and a growing pivot count are outside this bound.

The band factorization solves three filtered starting fields with the same positive operator. For the inverse map \(T=0.024K^{-1}\) use the Chebyshev polynomial \(4T^3-3T\), then center and normalize the three columns. This finite filter is a spectral initialization with no claim of exact leading eigenvectors. Small graphs instead perform two shifted subspace iterations and a proper polar alignment.

The initial observation matrix is \(Z\), the reshaped 64 by 4 site modes after scaling by \(1/2\). Use the leading ten eigenpairs \((s_i,q_i)\) of \(ZZ^\top\), ordered by increasing eigenvalue within this set. Write \(x_i=10(s_i-0.09)/n-1\), \(h=n/(n+208)\), \(c=\bar x\), \(z_i=x_i-c\) and \(r_i=2(i-1)/9-1\) for \(1\le i\le10\). The spectral row is
\[
 B_i=(1,x_i,hx_i,c,hc,h,r_i,hr_i,z_i^2,hz_i^2,x_i^2,hx_i^2).
\]
Use the training response \(v_i=\|q_i^\top X_{\rm true}\|^2/(6.25n)-1\), before centering. Stack all training rows. For \(m\) rows set \(c_*=(B^\top B+10^{-4}mI)^{-1}B^\top v\). The positive ridge gives a unique solution. Only the twelve stored coefficients enter the prediction. The column of the initial field is \(2.5\sqrt{10}\,q_i\sqrt{\max(10^{-5},(1+B_ic_*)n/10)}\). Center these columns. Their distance matrix is the observed metric \(\hat d\). Powers \(0,2/3,4/3,2\) of the row radius in the denominator of the scatter matrix give the four angular starts. For positive powers, rescale each row of the projection to its original radius before centering.

For an input length field \(d\), write \(F_i(X;d)=n^{-1}\sum_j d_{ij}(x_i-x_j)/r_{ij}\). Preparation uses \(r_{ij}=\sqrt{\max(10^{-6},\|x_i-x_j\|^2)}\) via the Gram identity. Take 192 momentum steps starting at \(M=0\). Set \(M\gets0.85M+F(X;\hat d)-X\) and \(X\gets X+M\). These steps have no dependence on the current trunk state. Each D stage scales its projected attention input by 1/8 before both the pair product and slot attention. This limits saturation at the measured training states. Take four differentiable steps \(X\gets F(X;d_0)\), using direct displacements and \(r_{ij}=\sqrt{\|x_i-x_j\|^2+10^{-6}}\).

In each sheet, the optimal scalar dilation for ordinary squared stress is the Frobenius inner product of observed and predicted distances divided by the squared predicted norm. Let \(E_j\) be the mean squared residual against \(\hat d\) after dilation, using the smoothed length in the residual. Assign sheet \(j\in\{0,1,2,3\}\) the score \(E_j+j2^{-18}\operatorname{clip}(\max_kE_k,1,10^{12})\). Minimize this score. The fixed term orders nearly coincident minima with distinct coordinate frames. Its maximum contribution is three times the tie increment. No target participates in a dilation, frame choice or inference step.


### Screened correction of the A coordinates

For \(n\le512\), let \(X\) be the centered output of the path correction and \(Z\) the centered initial spectral frame. Write \(C=X^\top X/(\|X\|_F^2+10^{-6})\) and \(P_jX=z_j z_j^\top X/(\|z_j\|^2+10^{-8})\). The six columns of the fit are \(X,XC,XC^2,\sum_j P_jX,P_1X,P_2X\). Fit their coefficients on training examples after orthogonal alignment of the reference. The three stored states determine the predictors. The ridge for this fit is 0.1. The prediction uses the fitted coefficients and the two observed fields only.

Under \(X\mapsto XQ\), with \(Q^\top Q=I\), the covariance changes to \(Q^\top CQ\). Thus every column of the fit changes by right multiplication by \(Q\). A sign change of any spectral column leaves \(P_j\) unchanged. This does not imply invariance under rotation of the spectral frame when its singular values coincide. The fixed spectral construction resolves that choice.

Let \(r_{ij}(Y)=\sqrt{\|Y_i-Y_j\|^2+0.64}\). Write \(\Delta\) for the fitted six-column response. Initialize \(Y=X+g\Delta\). The reference length before calibration is \(r^0_{ij}=r_{ij}(X)(1+\delta(1-b_{ij}))\), where \(b\) is the observed bond mask. Set \(s_{ij}=\exp[-(r_{ij}(X)/\ell)^2]+4b_{ij}\), \(m_i=\sum_js_{ij}\), and \(w_{ij}=0.87s_{ij}/(\max(m_i,m_j)+10^{-6})\). Start from the corrected field and add \(\sum_j w_{ij}(r^*_{ij}/r_{ij}(Y)-1)(Y_i-Y_j)\) each step. The symmetric pair forces preserve the center in exact arithmetic. The bound on each row sum is 0.87. The correction favors the short lengths without imposing the initial large-scale shape on all pairs.

A symmetric 29-column pair regression specifies \(r^*\). Write \(r=r_{ij}(X)\), \(t=r/5\), \(q=\tanh((r-5)/2)\), \(d=\sqrt{d_0^2+0.64}\), \(h=\tanh(0.4(d-r))\), \(p=\sqrt{d_{\rm prior}^2+0.64}\), \(z=r_{ij}(Z)\) and \(a=|i-j|\). Write \(F\) for the five binary columns for a bond, a nonbond bridge, a remote link, a local link and a loose near pair. The bridge has local score above 0.6. Both links have a score strictly between 0.2 and 0.6. The remote link has \(a>4\). The loose near pair has \(a\le4\) and a score below 0.2. The design has the following columns in order.

\[
\begin{split}
 \phi_{ij}=\big(&1,t,q,tq,h,F,\tanh(0.45(p-r)),\tanh(0.35(z-r)),P,\\
 &c-1,e-1/2,\tanh((r_{ij}(X+\Delta)-r)/2),\rho_i+\rho_j,\\
 &\exp(-0.1a),\tanh(2(t-1.6)),hF,hq,(p-r)/(p+r),\\
 &(d-r)/(d+r),t\log(n/128),Ph\big).
\end{split}
\]

Here \(P,c,e\) denote the contact probability, confidence and elasticity fields. The density term is \(\rho_i=\tanh((m_i-24)/20)\). Under joint orthogonal transformation of the coordinates, every scalar design column is unchanged. Set \(r^*=r^0+\operatorname{clip}(\gamma\phi\theta,-0.33r,0.40r)\). In particular this adjustment leaves a strictly positive reference length for nonnegative \(\delta\).

For each training example and each of three reference states, sample at most 1,400 unordered distinct pairs without replacement with probabilities proportional to \(w_{ij}+0.004\). Use generator seed 501. Let \(u=r_{ij}(X_{\rm true})\), \(v=u-r^0\) and \(b'=\exp(-(r/10)^2)(0.2+0.8\,{\bf1}_{u<15})\). Start at zero. At each of seven steps use \(B=\operatorname{diag}(b'/(1+((v-\phi\theta)/4.5)^2))\). Solve

\[
 (\phi^\top B\phi+0.00025(\textstyle\sum b')I)\theta=\phi^\top Bv .
\]

The ridge makes this system positive definite when the sum of base weights is positive. Only training data enter this solve. The release includes the three additional state files in `controls/lengths/`. Selection of their response strength used validation scores.

For dense A examples the training residual on a bond uses identical softening for the predicted and true chord. For \(a>0\), \(f(s)=\sqrt{s^2+a^2}\) is strictly increasing on nonnegative arguments. The minimum of the absolute difference is therefore at the true length. The coordinate gradient of \(f(\|x\|)\) has norm at most one. Its Hessian has norm at most \(1/a\), including at the origin. These bounds concern the training term. All reported distance and agreement scores use ordinary lengths.

### Covariance response and bond steps for R2

Use the observed graph to determine vertex type \(a_i\) and incident degree \(d_i\). For each unordered bond form the sorted pair of codes \(8a_i+d_i\) and \(8a_j+d_j\). The third coordinate of the class is an integer from zero to seven. It is the clipped nearest integer to twice the lesser of the two order estimates. The estimate from \(i\) to \(j\) is four times the supplied count fraction for type \(a_j\) divided by the number of incident sites of that type. The denominator is at least one on a bond.

Take the median observed length in each class with at least twelve training bonds. Store the 25 medians in Å after rounding to FP32. For any other class keep the initial prior. Let \(c_{ij}\) be the resulting field. With centered provisional coordinates \(X\) and \(C=X^\top X/(\|X\|_F^2+10^{-6})\), start at \(Y=(1-\eta)X+\tau XC\). This map is orthogonally equivariant. Its principal scale factors lie in \([1-\eta,1-\eta+\tau]\) for nonnegative \(\tau\), since \(C\) is positive semidefinite with trace below one. Set \(\ell_{ij}=(1-\rho)d_{0,ij}+\rho c_{ij}\) and perform the registered number of simultaneous steps

\[
 Y_i \gets Y_i+\frac{0.82}{\min(4,\max(1,d_i))}
 \sum_{j\sim i}\left(\frac{\ell_{ij}}{\sqrt{\|Y_i-Y_j\|^2+10^{-6}}}-1\right)(Y_i-Y_j).
\]

Center the result. The degree scaling can change the centroid during an iteration. The last centering has no effect on a pair distance. The finite iteration supplies no exact constraint on all bond lengths. The training score and the validation score both use direct distances.


### Response in the tangent space of the bond constraints

Let \(x\) be a centered training prediction and \(B\) its symmetric bond mask. For each unordered bond, the corresponding row of \(R\) maps a perturbation \(u\) to \((x_i-x_j)^\top(u_i-u_j)/\max(\|x_i-x_j\|,0.01)\). The construction uses the screened projection
\[
  \Pi_\epsilon = I-R^\top(RR^\top+\epsilon I)^{-1}R,\qquad \epsilon=0.015 .
\]
On a right singular direction of \(R\) with singular value \(\sigma\), this operator multiplies by \(\epsilon/(\epsilon+\sigma^2)\). It preserves first-order motions in the kernel. A finite \(\epsilon\) makes it a contraction, without exact idempotence on nonzero singular directions.

Use the 16 vector fields \(F(x)\) in `src/theta/covalent.py`. They include \(x,xC,xC^2\), mean bond displacements, indicators of the first vertex class, projected means within that class, and the stress from the predicted pair metric. Subtract the centroid of each column. Each field transforms by right multiplication under a rotation. The column supports depend only on observed classes, bonds and distances. For each of three training states and all 2,000 training graphs, set \(G=\Pi_\epsilon F(x)\). The target \(y\) is centered. Start at \(w=0\). For five iterations, align \(yQ\) to \(x+Gw\) by a proper orthogonal matrix. Let \(u=(\|x+Gw-yQ\|_F^2/n+0.05)^{-1/2}\). In each iteration solve
\[
  \left(\sum_g \frac{u_g}{n_g}G_g^\top G_g + 0.1\,mI\right) w_{\rm next}
    =\sum_g \frac{u_g}{n_g}G_g^\top\operatorname{vec}(y_gQ_g-x_g).
\]
Here \(m=6000\) counts the graph and state pairs and \(G_g\) has \(3n_g\) rows. The fit is an approximation to the response after bond relaxation. The regularized normal equations have a unique solution at each iteration.

Inference uses the 16 stored coefficients on the original fields. There is no alignment to a target. Add \(0.7F(x)w\), then perform fourteen simultaneous bond steps. For a nonbond pair use \(p_{ij}=\max(1.36/r_{ij}-1,0)\), with \(r_{ij}=\sqrt{\|Y_i-Y_j\|^2+10^{-6}}\). Add \(0.38p_{ij}/\max(1,\sum_k p_{ik})\) to the force coefficient before the vertex degree scaling. The center is removed after relaxation. This bound limits the row contribution. It does not impose a hard separation.


## 6. Independent controls

### Optimization and selection

Let \(u\) be the accumulated duration of synchronized updates divided by the clock budget, before update \(t\ge1\). Preparation, validation and serialization have separate clocks. The rate is
\[
 \eta_t=p\min(1,t/100)\left[0.05+0.475(1+\cos(\pi u))\right]F(u).
\]
Use \(p=10^{-3}\) except on D, where \(p=0.0002\). For A and D, \(F(u)=b+(1-b)/(1+(u/a)^3)\). The pairs \((a,b)\) are \((0.016,0.0015)\) and \((0.06,0.015)\), respectively. Thus the transition times are 9.6 s and 18 s. On the other three tasks \(F=1\). Divide the gradient by \(\max(1,\lVert g\rVert_2+10^{-6})\) in the normal finite range. Adam uses rates 0.9 and 0.999 with bias correction and \(10^{-8}\) added after the square root. On A multiply the old parameters by \(1-0.04\eta_t\) before subtracting the adaptive update. The tether is 0.22. The averaging coefficient on the previous mean is \(\min(0.998,t/(t+9))\).

Use the first optimum among the recorded validation means. Write \(r\) for RMSD, \(g\) for agreement, \(f\) for the reflected fraction and \(b_e\) for the bond error. Maximize \(g-0.034r\) on A and \(g-0.0025r-0.018f\) on R1 and Scratch. Minimize \(r+4b_e\) on R2 and the relative distance error on D. The choice is fixed for all queries of each retained state. Byte replay applies to this state. A time budget does not force the same number of updates in a new fit.

### Capacity interval

The finite control constructs a 16 by 16 positive matrix with common denominator 4,000,000. For indices outside the row interval take the feature value zero. Within the interval let \(a_c(i,k)=1000\) when the comparisons \(i<c\) and \(k<4\) agree, and 1 otherwise. The numerator of entry \(i,j\) is the sum of \(a_8(i+t,k)a_{12}(j-t,k)\) over \(0\le k<8\) and \(-2\le t\le2\). The integer unit \(10^{30}\) is divisible by the matrix denominator. Start the column multipliers at one. Use four alternating row and column normalizations to mass \(1/2\), with a denominator shift of \(10^{-8}\). For a positive denominator interval invert its endpoints in reverse order. Round the new lower endpoint down and the upper endpoint up. Addition and multiplication of these nonnegative intervals preserve inclusion.

After symmetrization the lower bound on row six exceeds 0.5198. Thus four iterations can violate the proposed cap. Let \(S\) be the symmetric nonnegative matrix and \(a_i=\min(1,0.5/(\sum_j S_{ij}+10^{-8}))\). Each row of \(\operatorname{diag}(a)S\operatorname{diag}(a)\) sums to at most \(a_i\sum_j S_{ij}\le0.5\). The integer record also bounds all 16 corrected sums. The two diagonal factors preserve symmetry.

### Rank floor for D

For a coordinate matrix \(X\) in dimension \(r\) let \(s_i=\|X_i\|^2\). The entrywise squared distance matrix satisfies
\[
 \Delta(X)=s\mathbf 1^\top+\mathbf 1s^\top-2XX^\top .
\]
Its rank is at most \(r+2\). For any output in dimension three the relative Frobenius error on squared distances is bounded below by
\[
 \left(\sum_{k>5}\sigma_k^2\bigg/\sum_k\sigma_k^2\right)^{1/2}
\]
where the singular values of the target squared distances are in descending order. Indeed, projection onto a subspace of dimension at most five captures at most the sum of the five largest squared singular values. Orthogonal projection is the closest point in that subspace. This proves the bound for every output, including outputs that depend on the target. Validation and final scores use independently reconstructed singular values and distances. The ordinary distance error has a separate threshold.

### Contact populations and uncertainty

An eligible pair has \(j-i\ge12\). The strict radius is 8 Å. For \(n\ge12\) the upper triangular population is \(H=(n-11)(n-12)/2\). For smaller orders take zero. If \(P\) pairs are true and \(Q\) are called, uniform sampling without replacement has expected hits \(PQ/H\), or zero in the empty population. The null F1 in a pooled table is twice the summed expected hits divided by the summed truth and call counts. For a fixed seed the independent group null law is the convolution of the exact hypergeometric probability arrays. It is a conditional reference with the observed call counts held fixed.

For an input repeated with different targets, compare its single prediction with the union of truth sets in the grouped calculation. The entry calculation retains all rows. The five stages are proposal support, represented live support, recruited plaques, imposed plaque pairs reached within the radius, and all final coordinate calls. The last stage includes additional contacts. Report seam intersections and inactive recruited pairs separately. A surviving hit is an intersection, not an attribution of cause.

The paired cluster bootstrap samples independent input identifiers with replacement within a task. All entries, seeds and methods of one identifier share its multiplicity. For each of 5,000 draws recompute pooled counts and ratios and the entry-weighted geometry means. Report the 0.025 and 0.975 empirical quantiles and the number of finite draws. A paired difference subtracts the comparator in the same draw. This estimates uncertainty across sampled input groups conditional on these fits. It does not account for a new training population. Validation checkpoint selection uses only validation scores. The sealed evaluation does not change any threshold or parameter.

