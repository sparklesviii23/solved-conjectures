# Explicit transport at visibility \(3/4\)

The minimum-norm transport correction matches the three prescribed equalities on every frame admitting a positive determinant partition. The PSD constraint rules out several baseline choices. On a rational reducible frame, the pure polar and assigned clock baselines give a normalized Rayleigh quotient of \(-46713/1056725\). On a rational full-spark frame, every choice of a common polar–isotropic mixing coefficient gives a normalized Rayleigh quotient below \(-7/100\). Both frames have explicit feasible transports at \(3/4\) after changing the mixture. On the archived two-pair frame, even independent mixing coefficients for all 84 triples give a Rayleigh quotient below \(-1/500\). The unrestricted fixed-marginal SDP on that exact frame has a feasible table with normalized PSD slack greater than \(3/100\). [Exact replay and certificate data](verify_explicit.py)

## Transport and the freedom left after correcting marginals

Use normalized variables \(X_{iT}=F_{iT}/m_T\) on the support \(m_T>0\) and set \(F_{iT}=0\) elsewhere. For a trace-one triple baseline \(Q\) summing to \(I\) on each triple, define
\[
\begin{aligned}
L&=I_9-M/3,\qquad M_{ij}=\sum_{T\ni i,j}m_T,\\
A(X)_i&=\sum_{T\ni i}m_T X_{iT},\qquad R_i=\tfrac34 P_i+\tfrac1{12}I_3,\\
\Delta_i&=A(Q)_i-R_i,\qquad LY=\Delta,\\
X_{iT}&=Q_{iT}-Y_i+\tfrac13\sum_{\ell\in T}Y_\ell.
\end{aligned}
\]
The correction has zero trace on each slot and zero sum on each triple. The equation for \(Y\) gives the required label marginals.

The supported co-occurrence graph is connected. Fix one positive partition and consider two of its bases \(B,C\). For \(b\in B\), expand \(b=\sum_{c\in C} a_c c\) and take its \(b\)-coordinate in basis \(B\). Then \(1=\sum_{c\in C}a_c[c]_b\), so some term is nonzero. Exchanging the corresponding \(b,c\) leaves both triples independent and produces another positive partition. This gives a co-occurrence edge across every pair of the three original blocks. Since
\[
 y^* L y=\tfrac13\sum_T m_T\sum_{\{i,j\}\subset T}|y_i-y_j|^2,
\]
the kernel consists of constant label vectors, and the zero-sum \(\Delta\) is in the range of \(L\). One may pin the last potential to zero. Its difference from the zero-mean potential cancels in \(Y_i-\tfrac13\sum_{\ell\in T}Y_\ell\).

On tables whose trace is zero in each slot and whose sum is zero on each triple, use the weighted inner product \(\sum_T m_T\sum_{i\in T}\operatorname{Tr}(X_{iT}Z_{iT})\). The adjoint of \(A\) is \((A^*Y)_{iT}=Y_i-\tfrac13\sum_{\ell\in T}Y_\ell\). Thus \(AA^*=L\), and the minimum-norm correction is \(A^*L^\dagger\Delta\). A second transport table with the same equalities differs by a table \(K\) whose slot traces, triple sums and weighted label sums all vanish. The SDP can use these directions to reach the PSD cone. The minimum-norm correction leaves the baseline's component in this kernel fixed. The affine baseline \(I/3+\tfrac12(P_i-\tfrac13\sum_{\ell\in T}P_\ell)\) differs from \(I/3\) by a term in the range of \(A^*\), so they produce identical transported tables.

## Exact reducible case

The rays in order are two copies of the coordinate plane basis, the rotated plane basis \(((3,4,0)/5,(-4,3,0)/5)\), and three copies of \(e_3\). Every supported triple contains two independent plane rays and one line ray. With \(J=I-P_6\) the plane projector, the polar columns have projectors
\[
 Q_{iT}=\tfrac12\left(J+\frac{P_i-P_j}{|\det_{\rm plane}(x_i,x_j)|}\right),
 \qquad Q_{jT}=J-Q_{iT},\qquad Q_{kT}=P_k
\]
for plane labels \(i,j\) and line label \(k\).

The clock has the same assigned basis on this support. In the plane polar coordinates the two ray projectors can be written \((I+t\sigma_x\pm s\sigma_z)/2\), with \(t\in[0,1)\) and \(s=\sqrt{1-t^2}>0\), after rephasing. For cube-root coefficients \(c_i,c_j,c_k\), the polar of the plane clock block is a common phase times \((I+ib\sigma_z)/\sqrt{1+b^2}\), where \(b=\pm\sqrt3\,s\). Multiplying the plane block by the adjoint of this candidate gives a Hermitian matrix with eigenvalues proportional to \(\sqrt{1+b^2}\pm t>0\). The two distinct eigenvalues of the plane polar factor have positive real parts in the phase of \((c_i+c_j)/2\), and the perpendicular clock eigenvalue is in the opposite phase because \(c_k=-c_i-c_j\). Each plane label has overlap \((1+s)/2\) with its assigned column. The third label has overlap 1. This gives the unique bottleneck assignment.

On the slot \((T,i)=((0,5,6),5)\) and the normalized direction proportional to \((2,1,0)\), the replay evaluates the transported polar Rayleigh quotient to \(-46713/1056725<-1/25\). Replacing the baseline by \(18Q/25+7I/75\) gives \(X_{iT}\succ I/100\) on all 39 supported triples, proved by exact Sylvester minors and exact equalities. The difference of the two transport tables is an explicit kernel element that improves the failing direction by more than \(1/25\). [Rational replay](verify_explicit.py)

## Exact full-spark case

Take the union of the identity basis and the row bases of the real rotation matrices from integer quaternions \((-3,-5,5,-5)\) and \((3,-4,0,-1)\). The replay verifies the rational projectors are unit trace, sum to \(3I\), and give positive marginal to all 84 triples. On the slot \((T,i)=((5,6,8),6)\), a convex combination of two rational normalized Rayleigh tests is below \(-7/100\) throughout the uniform coefficient interval \([0,1]\). The endpoint checks suffice because transport is affine in the baseline. This gives \(\lambda_{\min}(X_{6,T})<-7/100\) for every uniform polar mixture. A supplied list of 84 rational polar coefficients, one per triple, gives transported normalized PSD slack greater than \(1/100\). The same replay checks a rational feasible table with the exact prescribed marginals. [Certificate coefficients and trial directions](mixed-obstruction.json)

Each radical is enclosed by a residual computation. For a triple's matrix of real unit ray rows \(X\), let \(H=(XX^\mathsf{T})^{1/2}\), \(U=H^{-1}X\), and let \(B\) be a proposed positive rational square root. The replay checks \(B\succ bI\) for \(b=1/40\). The Sylvester equation
\[
 H(H-B)+(H-B)B=XX^\mathsf{T}-B^2
\]
implies \(\|H-B\|\leq \|XX^\mathsf{T}-B^2\|/b\), using its exponential integral and \(H\succeq 0\). Since \(U\) is orthogonal, \(\|U-B^{-1}X\|\leq \|XX^\mathsf{T}-B^2\|/b^2\). Exact row-sum bounds on symmetric residuals, an outer-product error bound, and rational rounding give an operator enclosure of each polar projector. The replay adjusts its rational centers to satisfy the triple equalities exactly and includes the adjustment error. Because \(\sum_{T\ni i}m_T=1\), the slot errors propagate through transport by at most
\[
 1+\max_{i\in T}\sum_{j=0}^7\left|
 (L_{\rm pin}^{-1})_{ij}
 -\tfrac13\sum_{\ell\in T}(L_{\rm pin}^{-1})_{\ell j}\right|,
\]
where \(L_{\rm pin}\) is the eight-by-eight principal block and the omitted potential row is zero. The verified transported error is less than \(10^{-5}\). [Exact residual checks](verify_explicit.py)

## Exact obstruction to independent coefficients on the two-pair frame

Use the exact Parseval center of the archived \(0.7627\) two-pair fixture. Its normalized rational ray projectors \(P^0\) and exact projectors \(P^\star\) satisfy \(\|P_i^\star-P_i^0\|\leq48\cdot10^{-25}\). The replay runs the archived Newton-contraction proof for this enclosure and verifies all 84 exact triples are independent. [Archive and center proof](../../qutrit-clock-84-test/reducible-limit/Reducible-limit.md)

Let \(D_{iT}=Q^{\rm polar}_{iT}-I/3\), and write the baseline as \(I/3+\alpha_T D_{iT}\), with independent \(\alpha_T\in[0,1]\). The certificate uses 82 fixed rank-one direction tests with nonnegative weights summing to one. Let \(W_{iT}\) denote their weighted projectors aggregated by slot. The weighted sum of the transported Rayleigh quotients is affine in \(\alpha\). Pin \(Z_8=0\) and solve the first eight coordinates of
\[
 (LZ)_j=\sum_{T\ni j}\left(W_{jT}-\tfrac13\sum_{i\in T}W_{iT}\right).
\]
The maximum of the weighted sum over the coefficient box is
\[
 \tfrac13+\sum_i\operatorname{Tr}\left[Z_i\tfrac34(P_i-I/3)\right]
 +\sum_T\max\left(0,\sum_{i\in T}\operatorname{Tr}[(W_{iT}-m_TZ_i)D_{iT}]\right).
\]
The replay evaluates this expression at rational centers and adds a uniform operator-norm enclosure. The resulting upper bound is below \(-1/500\), so at least one of the tested directions is negative for every \(\alpha\).

For the enclosure, if \(\epsilon=\max_i\|P_i^\star-P_i^0\|\), the determinant of the sum of the three projectors varies by at most \(81\epsilon\) by column multilinearity and Hadamard's bound. Each product of three determinants therefore changes by at most \(243\epsilon\). Summing at most 280 products for the normalizer and at most 10 for any triple numerator gives \(|m_T^\star-m_T^0|\le10^5\epsilon\), using the replayed lower bound on the normalizer. For each polar, the replay aligns the three exact unit rays to their nominal phases, checks the rational root residual as in the full-spark case, and includes the change of the ray matrix in the residual. For the transport solve, it bounds the difference of the two pinned Laplacians and applies the inverse perturbation estimate \(\|L_\star^{-1}\|\le2\|L_0^{-1}\|\) once \(\|L_0^{-1}\|\|L_\star-L_0\|<1/2\). The bound applies uniformly to the entire coefficient box.

The replay also checks a separate primal table on the same frame. It imposes the local affine equalities on rational proposals, transports to the exact marginals and verifies normalized PSD slack above \(3/100\) with the same determinant-mass and pinned-inverse enclosures. Thus the scalar family fails even though the full determinant-marginal constraints pass at \(3/4\). [Verifier](verify_triple_specific.py) · [Dual and primal data](triple-specific.json.gz)

## Numerical panel

The table reports floating-point diagnostics. The unit-ray polar baseline is \(S_T^{-1/2}P_i S_T^{-1/2}\) and has unit trace because the three whitened columns form a square unitary. Reapplying trace normalization keeps this rank-one seed fixed. The scaled-polar column whitens ray columns first multiplied individually by \(1/\sqrt{\operatorname{Tr}(P_i S_T)}\). The full-rank Sinkhorn column starts with \(0.85P_i+0.15I/3\) and alternates positive congruence normalization with scalar trace normalization. The clock column assigns eigenlines to labels by maximizing the minimum intended overlap, breaking ties by total overlap. The last column optimizes a single isotropic coefficient over the grid \(0,1/400,\ldots,1\). [Screening program](screen_transport.py) · [Raw panel](screen.jsonl)

| Fixture | Pure polar | Clock | Scaled polar | Full-rank Sinkhorn | Best uniform mix on grid |
|---|---:|---:|---:|---:|---:|
| Hesse | 0.005737 | 0.005737 | 0.005737 | −0.026055 | 0.018051 |
| Deformed Hesse | −0.005767 | −0.005767 | −0.005767 | −0.044403 | 0.017307 |
| Three-axis collisions | 0.083333 | 0.083333 | 0.083333 | 0.083333 | 0.083333 |
| Exact reducible (\(2,2,1,1\)) | −0.045225 | −0.045225 | −0.045225 | 0.012320 | 0.017362 |
| Exact reducible trine | −0.004287 | −0.004287 | −0.004287 | 0.028014 | 0.032855 |
| Archived (0.77128) fixture | −0.073184 | −0.072691 | −0.073038 | −0.039174 | −0.022717 |
| Archived (0.7627) two-pair fixture | −0.048293 | −0.046684 | −0.046978 | −0.051290 | −0.017849 |
| Archived (0.76456) two-pair fixture | −0.050315 | −0.055524 | −0.048931 | −0.051564 | −0.021297 |
| Worker 1 Weyl descent minimum | −0.005839 | −0.006042 | −0.005960 | −0.043759 | 0.009260 |

The exact Hesse polar average is \(v_H P_i+(1-v_H)I/3\) with \(v_H=(1+4\cos(\pi/9))/6>3/4\). At Hesse the constant isotropic coefficient \(1-(3/4)/v_H\) already gives the target with zero transport correction. [Archived derivation of the polar average](../../qutrit-pair-library/Partitions.tex)

| Fixture | SDP slack for free triple coefficients | Full fixed-marginal SDP visibility |
|---|---:|---:|
| Exact reducible (\(2,2,1,1\)) | 0.028652 | 0.903608 |
| Archived (0.77128) fixture | 0.019285 | 0.829029 |
| Archived (0.7627) two-pair fixture | −0.002267 | 0.828049 |
| Worker 1 Weyl descent minimum | 0.010445 | 0.789922 |

The coefficient SDPs for the three archived or Worker 1 cases above returned optimal-inaccurate status. The exact two-pair certificate above verifies the obstruction indicated by the negative numerical slack. On that row, the worst polar direction has Rayleigh quotient \(-0.048293\) at slot \(((0,1,7),7)\). Diluting the full SDP optimizer to \(3/4\) gives a quotient of \(0.082703\) in the same direction and an overall minimum eigenvalue of \(0.031419\). The two transported tables differ by a numerical kernel element with maximum marginal residual about \(2.6\times10^{-13}\). [Numerical comparison records](comparison.jsonl)

The exact examples exclude the pure polar and assigned clock choices and the full polar–isotropic mixture family, even with independently selected coefficients. The general fixed determinant-marginal target at \(3/4\) remains open.

## Replay

~~~sh
python3 -IS -B try/qutrit-partition-lemma/explicit/verify_explicit.py
python3 -IS -B try/qutrit-partition-lemma/explicit/verify_triple_specific.py
~~~

The numerical screen and proposal generator use NumPy, SciPy, and CVXPY. The replays use the Python standard library. The two-pair replay reuses the archived rational Newton-contraction code.
