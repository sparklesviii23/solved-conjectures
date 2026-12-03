# Visibility and lock witnesses

For each frame, the solver takes unit rays and chooses a two-column orthonormal basis \(V_i\) for the kernel of each ray projector. For a simulator with effects \(M_i\), write \(t_i=\operatorname{Tr} M_i\), \(C_i=V_i^\dagger M_i V_i\), and \(\tau=(1-v)/3\). At each tested visibility the solver maximizes a common margin \(\epsilon\) subject to
\[
\tau t_i I_2-C_i \succeq \epsilon I_2.
\]
This problem depends on the rays. The fixed-effect SDP returns the ordinary visibility \(v_{\rm true}\) for the given cone weights. A simulator for \(v_{\rm true}\) satisfies the lock with \(t_i=c_i\) and \(C_i=\tau c_i I_2\), so the unrestricted lock value is at least \(v_{\rm true}\).

## Libraries and brackets

A restricted library uses nonnegative basis weights summing to one. Intended assignment sends each polar-basis column to its source ray. Free relabelling uses nonnegative column-to-label masses with equal total mass on the three columns of each basis. These mixtures include repeated labels. A second-order cone expresses the \(2\times2\) kernel inequalities. The zero-bias rung adds the three linear equations \(\operatorname{Tr}(C_i\sigma_k)=0\) for every label \(i\). The stored zero-bias residual is the largest absolute entry across these equations.

The polar basis is the unitary polar factor of the three-ray column matrix. The clock basis diagonalizes the unitary polar factor of \(P_i+\omega^2 P_j+\omega P_k\). The pair basis diagonalizes \(P_i-P_j\). The code omits polar triples with squared determinant at most \(10^{-10}\), clocks with minimum singular value or eigengap at most \(10^{-9}\), and pairs with largest eigenvalue at most \(10^{-6}\). Library sizes record the resulting counts. The names \(84\), \(36\), and \(120\) give the maximum counts for nine rays.

The unrestricted problem uses the archived tangent-lock cone formulation. Its three-distinct blocks consist of positive effects with trace \(m\) summing to \(m I_3\). Oriented binary blocks have traces \(m,2m\) and sum to \(m I_3\). One-label blocks contribute \(m I_3\) to one outcome. The implementation limits individual solver calls to one thread so frames can run in parallel.

The searches test the common margin with tolerance \(5\times10^{-9}\). A local Newton proposal uses the pairing of primal masses and dual traces. Signed interpolation and bisection safeguard the bracket. The numerical endpoints use the suffixes `_lo` and `_hi`. The target width is \(3\times10^{-6}\). An atlas point estimate requires width at most \(2\times10^{-5}\). Restricted `_primal_effect_value` fields give separate conditional leakage estimates on labels with at least \(10^{-4}\) mass. The visibility endpoints and all witness residuals use floating-point conic optimization. Small masses amplify errors in conditional values because the matrix residual is divided by the label mass. In the final sweep the largest drop from the rung estimate to this conditional diagnostic was 0.00038212 (polar relabel, R05-062). The largest increase was 0.00524155 (intended polar, R07-055), where the diagnostic omits low-mass labels. The matrix replay uses all label effects and their unnormalized kernel inequalities.

## Simulator anatomy

Each lock certificate contains the optimized \(M_i\), the kernel basis \(V_i\), masses, and conditional tangent data for labels with \(t_i>10^{-4}\). It supports replay of
\[
\bar s_i=\frac{\operatorname{Tr} C_i}{t_i},\qquad
b_{i,k}=\frac{\operatorname{Tr}(C_i\sigma_k)}{t_i},\qquad
\bar s_i+\lVert b_i\rVert=\frac{2\lambda_{\max}(C_i)}{t_i}.
\]
Tight labels satisfy equality to \(10^{-4}\). Mass entropy normalizes the masses of active labels. Basis pattern fractions are the total weights in the three block classes. Co-occurrence uses blocks of mass greater than \(10^{-4}\) and retains active labels. Its gap is the second-smallest eigenvalue of the weighted normalized graph Laplacian. Its density and triangle count use the corresponding unweighted graph.

The triple decomposition uses trace-preserving perturbations within the effects' ranges until an effect has rank one. The other effects then form a two-outcome measurement on its orthogonal plane. The binary decomposition uses the spectral theorem. Certificates list resolved basis matrices, label assignments, and weights. The code compares the reconstructed effects with the block marginals before emitting basis counts and tilts. A second pass with tighter thresholds and a trace-preserving shrink toward the identity repairs small numerical violations of block positivity when needed. The count identifies bases up to column permutations and phases and counts those with mass above \(10^{-4}\). Tilt is the mass-weighted mean nearest-library distance with basis distance
\[
\sqrt{1-\max_{\pi\in S_3}\frac{1}{3}\sum_c|\langle u_c,Q_{\pi(c)}\rangle|^2}.
\]
Count, tilt, pattern fractions, and co-occurrence describe one numerical optimizer. A separate search determines the smallest support that clears \(3/4\). Support sizes one and two are excluded by a common kernel vector \(u\), which forces \(1=\sum_i \langle u,M_i u\rangle\le 3\tau\).

## Adversary anatomy

The unrestricted kernel-cone multipliers give dual matrices \(G_i\) supported on \(P_i^\perp\). Their common normalization is \(\sum_i c_i\operatorname{Tr} G_i=3\). Anisotropy is the Euclidean length of the Pauli vector divided by the trace. Rank-one counts use anisotropy greater than \(0.9\). Direction cosines omit vanishing vectors. Effective rank is the exponential of spectral entropy. The condition number uses the numerically nonzero dual Gram eigenvalues, with a separate flag for rank deficiency.

The oriented binary surplus with rank-one label \(a\) and rank-two label \(b\) is
\[
\tau(\operatorname{Tr}G_a+2\operatorname{Tr}G_b)-\operatorname{Tr}G_b-\lambda_{\min}(G_a-G_b).
\]
The planted-ray antipodal value maximizes the exact two-dimensional antipodal formula over planted rays and all assignments on the frame's numerical dual tuple. The isotropic-cost field applies the same calculation with \(G_i=(I-P_i)/2\).
