# Θ-Net mathematical specification

(c) 2026 Vlad-Andrei Pomirleanu

## Scope and conventions

Let $n$ denote the number of ordered sites. Let $J=I-\mathbf1\mathbf1^\top/n$. A coordinate matrix has one site per row. A distance is Euclidean. A squared distance is an entry of $D^{\circ2}$. The symbols $<$ and $\leq$ apply to unrounded values. R1, R1-Scratch and R2 use ångströms. A uses its archive length unit. D uses relative errors without units. Indices start at zero.

All identities in the proofs use real arithmetic. Each computational bound has its own FP32 check. The model uses a common two-stage reversible pair map with 64 channels. Each coupling adds a function of one half to the other half. The inverse subtracts that function with the same arguments in reverse stage order. This argument proves algebraic invertibility. It gives no bitwise cancellation guarantee. The test for repeatability compares bytes on one arithmetic path. The test for portability compares tensors on different arithmetic paths.

## Two scales of a decorated surface

### A proper screw at a flush seam

For an ordered pair stack, use the two strand points of `theta.priors.screw`. The axial rise is $p$ and the twist is $\omega$. Let $T=(R_z(\omega),p e_z)$ in $\mathrm{SE}(3)$. The rotation fixes the axis. The translation generator commutes with the rotation generator. Thus $T^k=(R_z(k\omega),k p e_z)$. A step on a strand of radius $r$ has length

$$s=\sqrt{4r^2\sin^2(\omega/2)+p^2}.$$

This identity follows by subtraction of two points on the same circle and addition of the orthogonal axial component. Each terminal stack uses a compatible order of both strands. A change of traversal reverses the order of the rungs and exchanges the two strands. This change is a proper half-turn about a horizontal axis through the stack midpoint. It preserves all internal distances. A seam appends the next stack with the same increment. Hence its opposite junction also has step length $s$.

The implementation searches exterior and branched faces. It requires a direct step, a separation of at least 12 sites on the opposite side, and two available termini. It requires at least two rungs for $n\leq75$ and three for larger $n$. An accepted link joins two components. This restriction prevents an incompatible cycle of frame assignments. Local fits use a sign-corrected orthogonal Procrustes factor. Its determinant is positive. Each joined component moves as one rigid body until the last two relaxation sweeps. The last sweeps allow bounded relative motion. The initial step formula is exact. The final seam is compliant.

### A soft face metric

Keep the cooperative skeleton fixed. In each open face, remove all occupied vertices. On the cyclically ordered remainder, let $F(l,r)$ be the largest total affinity of a noncrossing matching. A pair can join distinct admissible arcs. Either the first site stays free, or it separates the interval into two smaller intervals. These two alternatives give

$$F(l,r)=\max\{F(l+1,r),\ \max_k [w_{lk}+F(l+1,k-1)+F(k+1,r)]\}.$$

An empty interval has value zero. Induction on the number of sites proves optimality under the fixed skeleton. This optimization does not imply equality with a free matching that can remove a cooperative rung.

Map boundary order to the real line with a monotone tangent chart. Use the metric $(dx^2+dy^2)/y^2$ for $y>0$. For conformal factor $e^{2u}$ with $u=-\log y$, curvature is $-e^{-2u}\Delta u=-1$. Write $a,b$ for the endpoints of a chord. Assign horocycle diameters $h_a,h_b$. A fractional linear isometry sends the endpoints to zero and infinity. Integration of $dy/y$ between the transformed horocycles gives the signed decorated length

$$\ell_{ab}=\log\frac{(b-a)^2}{h_a h_b}.$$

The choice $h_a=h_b=|a-b|e^{-w_{\rm lam}/2}$ gives $\ell_{ab}=w_{\rm lam}$. Each residual endpoint has at most one owner. Insert the shortcut with weight $\ell_{ab}/5.9$ in the path metric. Every old path remains available, so no shortest path increases. A shortcut shorter than the old distance strictly decreases the corresponding entry. Use that metric in the prior. Fit cylinders only on the cooperative components.

For a simple geodesic polygon with interior angles $\theta_k$, Gauss–Bonnet gives area $(m-2)\pi-\sum_k\theta_k$. The formula concerns the intrinsic metric. It does not imply a particular buckle, contact or improvement in an extrinsic Euclidean fit. The contraction and distortion checks use measured distances.

## Constrained transport and a finite integer certificate

Let $A,B$ be nonnegative matrices with eight or more factor columns. Let $u\geq0$. Set $K=AB^\top$. Zero the factors at sites of zero capacity. Start with $c=\mathbf1_{u>0}$. Apply four consecutive updates

$$r=u/(Kc+\epsilon),\qquad c=u/(K^\top r+\epsilon),\qquad \epsilon=10^{-8}.$$

Division acts on entries. The raw plan is $S=(Z+Z^\top)/2$ for $Z=\mathrm{diag}(r)K\mathrm{diag}(c)$. The primary plan is $S'=TST$, where $T=\mathrm{diag}(t)$ and $t_i=\min(1,u_i/(\sum_jS_{ij}+\epsilon))$. For each site,

$$\sum_j S'_{ij}=t_i\sum_j S_{ij}t_j\le t_i\sum_j S_{ij}\le u_i.$$

This proves symmetry, nonnegativity and the row bound for all finite nonnegative inputs. It does not impose equality of the marginals. Matrix multiplication can associate as $Kc=A(B^\top c)$. The same identity gives both marginals of $Z$. Multiplication of both factor matrices by $T$ implements the same cap as the explicit dense construction.

### Counterexample to the raw four-step bound

Take 16 sites with $u_i=1/2$. Let $a(i,k,b)$ equal zero outside the sites. Inside, it equals 1000 when $[i<b]=[k<4]$ and one otherwise. Use the exact kernel

$$K_{ij}=\frac{1}{4\,000\,000}\sum_{d=-2}^2\sum_{k=0}^7 a(i+d,k,8)\,a(j-d,k,12).$$

Use integer scale $s=10^{30}$. The entries of $sK$ are integers. Enclose each positive factor in $[l,h]/s$. For each row form denominator endpoints $D_l=s^2/10^8+\sum_j(sK_{ij})l_j$ and $D_h$ with $h_j$. The new endpoints are $\lfloor s^3/(2D_h)\rfloor$ and $\lceil s^3/(2D_l)\rceil$. Use the transpose on each second half-step. Reciprocal monotonicity and nonnegative multiplication prove inclusion by induction.

Sum the two products for each symmetric entry with denominator $2s^3$. For the capacity ratio, add $\epsilon$ in that denominator, apply the same inverse rounding rule and intersect from above with one. Bound $t_i S_{ij}t_j$ with endpoint products and denominator $2s^5$. The full integer table is under `capacity_interval` in `results/qualification.json`. The raw mass in row 6 is 0.5198436544888833 to the displayed precision. It exceeds 0.5. The maximum corrected mass is 0.4842043515946236 to the displayed precision. This maximum need not occur at row 6. The integer comparison uses no floating-point tolerance.

## Antiparallel transport, topology and fluctuations

Use the order A, C, G, U and the symmetric matrix

$$W=\begin{pmatrix}0&0&.40&1\\0&0&1.66&0\\.40&1.66&0&.63\\1&0&.63&0\end{pmatrix}.$$

Let $x_i$ be a one-hot row and $a_i$ its cooperative open probability. Concatenate the current row and a scaled preceding row on the left. On the right, use the affinity image of the current row and a scaled following row. Both scales are 0.66. Add the positive offset 0.018 and multiply by the local open mass. Apply the capped transport. Balance the columns by reciprocal scaling. This operation preserves $LR^\top$.

The first eight modes have columns $(L_i+R_i)/2$ and $(L_i-R_i)/2$. In each remaining mode the first two columns agree. Therefore for $C_{ij}=M_i^\top M_j$,

$$C_{ij,00}-C_{ij,11}=(L_iR_j^\top+R_iL_j^\top)/2.$$

Expansion cancels the two same-side products. The resulting affinity has a signed bilinear representation. The other columns encode phase contrasts, an escort law proportional to squared marginal probabilities, soft face occupancy, and dual cuts. Each of eight offsets in $(-5,-3,-1,0,1,2,4,6)$ supplies seven modes. A zero-lag self-affinity vanishes on the four symbols. A centered occupancy contrast replaces that null channel. Dual path phase uses $\sqrt n$ and the path projection uses $\sqrt{1+|\mathcal S_0|}$. The cut-distance prior divides by $1+|\mathcal S_0|$. These normalizations remove dimensional units. They do not prove equality of finite-length distributions. The measured rank is the matrix rank after the mode index becomes the column index. A repeated or degenerate sequence can have lower rank.

For every pair of distinct elements with contour separation at least 12, assign a terminal interface, another stem interface, a stem with an arc, or two arcs. Two sites in the same rigid stem are excluded. Both face relations are admissible. A live short constraint also requires a storage slot and absence of a preassigned seam or a long duplex rung.

With zero padding, form $H_{uv}=\sum_{s=-1}^{1} a_{u+s}a_{v-s}W(x_{u+s},x_{v-s})$ on the admissible antiparallel spans. The residual field permits crossings of planar arcs. It does not compute a minimal genus or certify a pseudoknot. Use a distinct valence reservation for a supported duplex run. Its selected center has long target 15.15 Å. Only the shifted field contributes the handle term to short-contact log odds. Let $\mathcal G=\{-1,-2\}\times\{-4,-5,-6\}$. Shift $H$ by each pair in $\mathcal G$, normalize the weighted sum and average with its transpose. This 5′ choice retains handedness. A reverse-axis translation would give a different operator.

The 64-channel trunk supplies the variable log odds directly. A training prevalence term supplies a scalar intercept. Sector, seam, motif, projected handle strength and normalized cut distance supply fixed structural additions. End indices do not appear in the prior. No second regression replaces the trunk. Remove the prevalence intercept for the balanced likelihood ratio used for recruitment. The physical occupancy retains the intercept.

## Orientation of the two proper charts

Before fitting the template, compute the minimum residual of each stack against $X$ and $-X$. For centered template $P$ and target $Y$, write $P^\top Y=U\Sigma V^\top$. In increasing correction cost, choose $R=U\operatorname{diag}(1,1,\det(UV^\top))V^\top$ for descending singular values. The trace bound on the signed last singular direction gives the proper least-squares minimum. Use the sign of smaller total residual as the first chart. Fit both charts with proper rotations.

A local star has signed volume $(x_j-x_i)\cdot((x_k-x_i)\times(x_l-x_i))$. It is invariant under proper rigid motion. It changes sign under reflection. Average each stem or free arc into a centroid and repeat the construction on four distinct elements. The second vote uses the difference of squared deviations from the two predicted signed-volume fields. At each valid site, evaluate $(b-p)^2-(a-p)^2=(b-a)(b+a-2p)$ before the mean. This order avoids the subtraction of nearly equal global costs. The vote also uses a local correlation on the unprojected scaffold. The fit margin sets the initial order. Its extra weight in the second vote is zero. Select the lower-cost chart with a deterministic tie. The discrete sign has zero derivative in the fitting graph. Local right-handedness alone cannot determine a unique global arrangement. The reflection diagnostic counts a negative determinant in the unrestricted alignment to the reference.

## Ising plaquettes and rigid motion

Let $h$ denote the prior-centered log odds and set $v=\max(h,0)$ on live upper-triangular entries. Set $v=0$ elsewhere. Rank active entries by

$$\tilde h_{ij}=h_{ij}+J_\parallel\sum_{d=\pm1}(v_{i+d,j+d}+v_{i+d,j-d})+J_\square\sum_{|d|+|e|=1} v_{i+d,j+e}.$$

At each of three stages, use the first maximum among the eligible entries with $h>\tau$. Keep the entries above the same threshold in its radius-one square. Suppress further centers at Chebyshev distance less than six. A patch has at most nine edges. Since each endpoint has at most three partners in its patch, local degree is at most three. Different patches can share endpoints. A planted two by two patch has four edges on four sites. A matching on the same support has at most two edges, even if a third selection is available. The numerical fixture checks all four realized distances.

Freeze the order, masks and winning sheet for differentiation. Each sheet $m$ contains the first $m$ patches. Let $A$ contain the corresponding signed incidence columns, with zeros in unused positions. Let $Q$ be the screened positive definite stiffness on the backbone and the fixed couplings. For a requested displacement $b$ and compliance $\eta>0$, minimize

$$\tfrac12\langle Z,QZ\rangle_F+\tfrac1{2\eta}\|A^\top Z-b\|_F^2.$$

The normal equations give $Z=Q^{-1}A(\eta I+A^\top Q^{-1}A)^{-1}b$. Substitution verifies the identity and strict convexity gives uniqueness. The Schur matrix is positive definite even if incidence columns are dependent. Its order is at most 27. The implementation uses a fixed Newton–Schulz approximation. For $G=\eta I+A^\top Q^{-1}A$ and $U_0=I/\|G\|_\infty$, the error $I-GU_k$ squares at each step. The spectral radius is below one for this symmetric positive definite $G$. For $U_{k+1}=U_k(2I-GU_k)$, diagonalize $G$ and use $\eta\leq\lambda_j(G)\leq\|G\|_\infty$. This gives the explicit bound

$$\|G^{-1}-U_{10}\|_2\leq \eta^{-1}\left(1-\eta/\|G\|_\infty\right)^{1024}.$$

The inequality assumes an exact symmetric Gram matrix. Symmetrization removes the skew part of the computed inverse. The bound can be weak for a poorly conditioned patch. The certificate for the planted patch measures the actual output.

Use direct displacement sums $\sum_j w_{ij}(x_i-x_j)$ with regularized norms. Compact repulsion acts only below the clearance distance on unsupported, nonseam pairs. The factor $z_+^2/(z_++0.08)$ has a continuous first derivative at zero. A torque produces a Cayley vector $q$. For $C v=q\times v$ apply

$$R v=v+\frac{2}{1+q^\top q}(C+C^2)v.$$

Since $C^\top=-C$ and $C^3=-\|q\|^2 C$, this equals $(I-C)^{-1}(I+C)v$. The transform is orthogonal. Continuity from zero gives determinant one. A common rotation and translation preserve internal distances on each rigid component. The minimum over the four sheet energies includes bond strain, steric overlap, a two-range mixture and binding. Exact ties favor the first sheet. Smoothness holds inside a fixed set of choices away from threshold and degeneracy surfaces. No global optimum of the discrete problem is asserted.

## Dual metric flow for A

### Centered operator and spectral frame

The elastic scaffold uses the first three covariance directions with positive powers. Use three training coefficients for the log radius. Extend the pair correction to $D_0$ and set $B=-JD_0^{\circ2}J/2$. For a centered Euclidean coordinate matrix $X$, expansion of $\|x_i-x_j\|^2$ gives $B=XX^\top$. General predicted metrics can give negative eigenvalues. In that case the positive and negative spectral parts define a signed Gram representation. Only a three-column positive approximation enters the Euclidean state.

Start with $Q_0=JX_{\rm initial}$. For two steps use a thin Householder factor of $BQ_k+\rho Q_k$, with $\rho=0.16\|Q_0\|_F^2$. A scalar shift preserves eigenspaces and changes finite-step weights. After each QR step, use $Q\gets Q+\tfrac12Q(I-Q^\top Q)$. If $Q^\top Q=I+E$, the new Gram defect is $-3E^2/4+E^3/4$. This identity explains the removal of the first-order defect in FP32.

For each column $q$ use the unshifted quotient $q^\top Bq$. For $t=\|Q_0\|_F^2$ use the smooth positive value $(s+\sqrt{s^2+(0.01t)^2})/2+10^{-4}t$. Multiply the column by its square root, center the result and restore the scaffold norm. These are two subspace steps. They do not give a certified best rank-three approximation for an arbitrary indefinite matrix.

Choose a sign of the third spectral column so that the cross product matrix has positive determinant. Let $C$ denote this adjusted cross product matrix. For nonsingular $C$, a positive initial rescaling preserves its polar factor. Write $M=U\operatorname{diag}(s_i)V^\top$. Each scaled inverse-transpose step sends $M$ to $(gM+M^{-\top}/g)/2$. It preserves $U,V$ and sends each $s_i$ to $(gs_i+1/(gs_i))/2\geq1$. Here $g=(\|M^{-\top}\|_F/\|M\|_F)^{1/2}$. Let $l$ and $u$ be the smallest and largest singular values. Then $1/u\leq g\leq1/l$. Each output singular value is at most $(u/l+l/u)/2$. Thus the condition number decreases to one, and the next step sends any common value to one. The limit $UV^\top$ has positive determinant. This argument assumes that determinant clipping and small denominator offsets are inactive. The code applies five steps. Only a finite approximation is available near a degenerate frame. The convex combination in this frame is $(1-\alpha)Q_0R+\alpha X_{\rm spec}$. Return to the original frame and restore the mean. This gives $X_{\rm initial}+\alpha(X_{\rm spec}R^\top-Q_0)$ for an exact rotation. The implementation uses this last expression to preserve the initial component. Use the signed-volume orientation and torque. Tether the four screened displacement sweeps to the resulting learned frame. With $u=(d_0^2+1)/(r^2+1)$ for the physical distance $r$, the bounded force ratio is $(u-1)/(0.82u+1.18)$. Two local spring sweeps finish the calculation. Positive norm offsets bound the derivatives near coincident points. Discrete pivot choices have zero derivative.

### Sparse action above 512 sites

Write $C$ for the predicted squared distances to eight anchors and $W$ for their symmetric pivot block. Set $H=CW_\lambda^\dagger$ with a symmetrized regularized inverse. More precisely, set $p=8$, $\lambda=0.0004(\|W\|_F^2/p+10^{-9})$ and solve

$$\min_Z\left\|\begin{pmatrix} W\\ \sqrt{\lambda}I\end{pmatrix} Z-\begin{pmatrix} I\\ 0\end{pmatrix}\right\|_F^2.$$

The augmented matrix has independent columns, even when $W$ is singular. The minimizer satisfies $(W^\top W+\lambda I)Z=W^\top$. The code applies Householder reflectors to the augmented system. For symmetric $W$, a pivot eigenvalue $t$ gives multiplier $t/(t^2+\lambda)$. Its absolute value is at most $1/(2\sqrt\lambda)$ by $(|t|-\sqrt\lambda)^2\geq0$. The signed multiplier is smooth for fixed $\lambda>0$. Symmetrize $Z$ after the solve.

At each retained neighbor slot, store $E_{ij}=D_{0,ij}^2-(HC^\top)_{ij}$. Set other residuals to zero. Then

$$B_{\rm rep}v=-\tfrac12J\{H(C^\top Jv)+EJv\}.$$

Distributivity proves exact multiplication by the represented operator. A fixed pivot count and fixed neighbor count give linear storage and work per three-column action. For an exact rank-five symmetric matrix with a rank-revealing principal skeleton and an undamped generalized inverse, the Schur complement vanishes. The skeleton then reconstructs the original matrix. Regularization changes this equality. The planted test checks a small positive ridge against the explicit dense product. The production ridge and a finite support can approximate an arbitrary dense matrix only. The asymptotic work claim applies to this action. It does not cover the dense chain partition or a general dense input archive.

## Falsification and public geometry

For D, take the ten largest covariance eigenpairs of the observed mode field. Use $h=n/(n+208)$ and the scale $\sqrt{\max((1-h)(s-0.09)+hn/10,10^{-5})}$ per eigenvalue. Four angular powers give four three-column starts. Twelve complete stress updates use the direct displacement form. Each dilation minimizes $\|aD-Y\|_F^2$ at $a=\langle D,Y\rangle_F/\|D\|_F^2$ for a nonzero distance matrix $D$. Pick the smallest residual to the observation. The target does not enter the update.

For any $n$ points in three dimensions the squared-distance matrix equals $b\mathbf1^\top+\mathbf1 b^\top-2XX^\top$ with $b_i=\|x_i\|^2$. Its rank is at most five. Let $\sigma_j$ be the singular values of a nonzero target squared-distance matrix $Y$ in descending order. For any rank-five approximation $F$, projection onto its column space can remove at most $\sum_{j=1}^5\sigma_j^2$ of the squared Frobenius norm. This follows by diagonalizing $YY^\top$ and maximizing the weighted trace over diagonal weights in $[0,1]$ that sum to at most five. Therefore

$$\frac{\|Y-F\|_F}{\|Y\|_F}\ \geq\ \frac{(\sum_{j>5}\sigma_j^2)^{1/2}}{\|Y\|_F}.$$

The verifier checks every target independently in double precision. This is a lower bound for relative squared-distance error. It gives no identical bound for the unsquared distance score. The latter uses separate empirical controls.

R2 uses the observed connectivity, local lengths, angular metric, signed-volume stars and covalent relaxation. Proper alignment forbids a reflection. For an unrestricted orthogonal fit, the reflection fraction counts the sign of the optimal orthogonal determinant. Near a singular cross covariance the determinant sign can be unstable even if the RMSD changes little. A signed fit is a diagnostic of a prediction against a reference, never a choice between predictions at evaluation time.

## Scores, sampling units and uncertainty

On A and the public geometry tasks, agreement is the mean fraction of errors below 0.5, 1, 2 and 4 for distinct pairs whose target distance is less than 15. Use the same length units as the target. For a contact use unordered pairs with $j-i\geq12$ and distance strictly below 8 Å. Compute each trial score before averaging over seeds. Pool integer counts before forming the contact ratios.

There are $U=(n-11)(n-12)/2$ admissible pairs for $n\geq12$ and zero otherwise. Let $P$ of them be true and $q$ of them be called. Under uniform sampling without replacement the hit law is

$$\Pr(H=k)=\frac{\binom Pk\binom{U-P}{q-k}}{\binom Uq},\qquad \mathbb{E}H=qP/U.$$

Every true pair has inclusion probability $q/U$. This proves the mean by linearity, even when the real contacts share vertices. Set the expectation to zero for an empty universe. For fixed counts the micro F1 score is $2\sum H/\sum(P+q)$. Its control uses the same denominator. An empty denominator has no numerical score. A right tail uses convolution of independent input laws for one seed. Repeated predictions on one sequence do not create independent evidence.

The entry analysis scores each realization. The grouped analysis takes the union of true pairs for one observable digest and scores one prediction. A resample draws distinct-input indices with replacement. It retains all their seeds and coordinate realizations together. Use the same indices for paired differences. Percentile intervals omit undefined ratios and report the number of usable draws. These intervals describe variation over the sampled inputs. They do not address every source of model-selection uncertainty.

The contact audit uses positive proposals, live slots, recruited patches, imposed edges that reach the threshold, and the final geometric calls. It reports imposed edges separately. The final set need not be a subset of the reached edges. A weld or background relaxation can close an edge independently of the patches.

## Numerical controls and reproducibility

Each floating-point tensor comparison uses $\|a-b\|_\infty/\|a\|_\infty$ in both directions. Use exact equality for integers. A zero denominator passes only for exact equality. Each parameter tensor has its own normalization. Require finite values and a nonzero fitted derivative for each registered tensor in the parity panel. Capture three independently evaluated states for a fixed input and compare the signatures of the dtype, shape and all data bytes. The paired CPU and Metal comparison has no tolerance exception for a small gradient.

### Common-grid readout

In a finite, nonzero block of live binary32 values, set $e=1+\lfloor\log_2\max|x|\rfloor$ and $\Delta=2^{e-30}$. Use $e=0$ for an all-zero block. Set invalid bit patterns to zero before computing the exponent. The signed integer $a=\operatorname{trunc}(x/\Delta)$ satisfies $|a|<2^{30}$ and $|x-a\Delta|<\Delta$. For any number $m<2^{33}$ of live terms, every partial sum has magnitude less than $2^{63}$. Integer addition is therefore exact and independent of the order. The readout divides the magnitude of the sum by $m$. It rounds the quotient to the nearest integer and resolves ties toward an even integer. Restore the sign, multiply by $\Delta$ and round to binary32. Before the final binary32 rounding, the absolute mean error is less than $3\Delta/2$. The empty row gives zero. This argument gives an absolute bound. It gives no relative bound under near cancellation. The backward pass uses the adjoint of the real masked mean. It does not differentiate the integer truncation.

A nonzero subnormal has the form $\pm m2^{-149}$ with $1\leq m<2^{23}$. In the band $2^j\leq m<2^{j+1}$, the exponent is $j-148$ and the encoded magnitude is $m2^{29-j}$. This is an exact integer less than $2^{30}$. Two identical live copies give an exact integer average. Decoding gives the original bit pattern, including its sign. The single-term sum has the same property. The test scans all 23 bands, all $2(2^{23}-1)$ signed values, a masked infinity and two edge reversals. The certificate concerns the stated bands. A mixed block with a large normal term can truncate a subnormal.

### Input isolation and timing

Scrambling holds the observable record fixed, replaces only the target coordinates and checks the preparation and forward signatures. This is a finite perturbation check. The loader also separates the permitted partitions before deserialization. A checksum alone cannot prove absence of leakage.

For a series of positive measurements $y_i$ at graph orders $n_i$, put $a_i=\log n_i$ and $b_i=\log y_i$. The fitted exponent is $\sum_i(a_i-\bar a)(b_i-\bar b)/\sum_i(a_i-\bar a)^2$. Use only reported orders in the registered interval. This regression measures the local machine and workload. It gives no proof of an asymptotic complexity bound.

## Certificate replay

Run `.cache/env/bin/python -B verify_release.py --replay` from the release root. The command checks the source inventory, the interval endpoints, all captured tensor comparisons, entry scores, grouped counts and the identification of every selected state. It restores each prediction in a separate process per state. It also checks the fixed-state validation variants. The checks apply to the supplied archives and local arithmetic versions. The log and figure checks have separate content digests.
