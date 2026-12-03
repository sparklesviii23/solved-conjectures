# A full-spark reduction for the universal clock question

For an equal-weight nine-ray frame, call a triple independent if its three rays span the qutrit space, and call the frame full spark if every triple is independent. A proof at visibility \(3/4\) on all full-spark frames would settle the clock question on **all** equal-weight nine-ray frames. Moreover, every full-spark frame has precisely one unordered clock eigenbasis for each triple. Here is a finite system whose infeasibility would suffice.

## Simplicity for every independent triple

Write \(C=XDX^*\), \(D=\operatorname{diag}(1,\omega^2,\omega)\), \(X\) invertible. Write \(C=UH\), \(H>0\). Suppose \(U\) has an eigenvalue \(e^{i\theta}\) with an eigenspace containing a two-plane \(S\). The compression of \(e^{-i\theta}C\) to \(S\) is positive definite Hermitian since on that plane it has the same sesquilinear form as \(H\). Thus on \(X^*S\) the imaginary part of \(e^{-i\theta}D\) vanishes as a form and the real part is strictly positive.

If none of the three diagonal sines vanishes, the imaginary part has inertia \((2,1)\) or \((1,2)\), since its trace is zero. A totally isotropic plane is impossible because its projection onto the smaller sign space would have to be injective. Otherwise exactly one sine vanishes. On quotienting out its one-dimensional radical the form has inertia \((1,1)\), so a totally isotropic plane must contain the radical. If the corresponding cosine is \(-1\), its real form is negative on the radical. If it is \(+1\), both other cosines are \(-1/2\); the plane meets their coordinate span in a nonzero vector of negative real form. Both contradict strict positivity. This excludes repeated clock eigenvalues, even when the singular values of \(C\) coincide.

## Passing to all frames

A unitary completion of a polar contrast satisfies \(U^* C\succeq0\). Conversely this condition implies that \(U\) is a valid polar completion, since the unique positive square root of \(C^*C\) is then \(U^*C\). This condition, the eigenbasis equations and the deterministic labeling possibilities have closed graph. The space of unitary bases is compact. A tuple of nine Hermitian effects summing to \(I\) lies in a real affine space of dimension 72. Carathéodory's theorem therefore permits at most 73 deterministic labeled bases in any simulator. Along a convergent sequence of passing frames, take a subsequence along which all labels and triples stabilize and all weights, bases and polar completions converge. Their limit simulates the limit frame at the same visibility. This argument covers the extra completions and eigenspaces available at a singular limit.

Full-spark frames are dense in the complex finite unit-norm tight frame space, including these parameters \(d=3,N=9\). Together with the previous paragraph this proves the reduction. In particular a strict failure would persist on a relatively open set containing full-spark frames. Approaching a singular frame can still be numerically difficult because the spectral gaps need not be bounded uniformly. [Cahill, Mixon and Strawn, *Connectivity and Irreducibility of Algebraic Varieties of Finite Unit Norm Tight Frames*](https://doi.org/10.1137/16M1068773)

## The remaining feasibility question

The existential unknowns are the nine frame projectors, 84 sets of polar spectral data, a Hermitian witness \(W_a\) for each label, and real numbers \(t_{sj}\). Impose the following equations and inequalities over the reals, using real and imaginary parts as coordinates.

1. Each \(P_a\) is a Hermitian idempotent of trace one, and \(\sum_aP_a=3I\). For every triple \(s=(i,j,k)\) set \(C_s=P_i+\omega^2P_j+\omega P_k\) and impose \(|\det C_s|^2>0\).
2. For each \(s\), take three orthogonal rank-one Hermitian projectors \(Q_{sj}\) summing to \(I\). Take three unit-modulus complex numbers \(z_{sj}\) and set \(U_s=\sum_jz_{sj}Q_{sj}\). Require \(U_s^* C_s\) Hermitian positive definite. These constraints fix the three original clock projectors up to permutation by the simplicity proof.
3. Fix the common witness gauge by \(W_8=0\). Put \(T_a=P_a/4+I/36\). Require \(t_{sj}\ge\operatorname{Tr}(W_aQ_{sj})\) for all \(s,j,a\) and \(\sum_jt_{sj}\le\sum_a\operatorname{Tr}(W_aT_a)-1\) for all \(s\).

A solution is a strict counterexample, since maximization over reports on a basis separates column by column. Any strict counterexample on a full-spark frame has a separating functional by compact convex separation; a positive rescaling gives the margin one. Hermitian positive definiteness can be imposed with principal minors and the coefficients lie in the real algebraic numbers. Thus feasibility of this one existential system is equivalent to failure anywhere on the physical frame space. This is a reduction of the unresolved sign problem. No infeasibility certificate for it is known from this run.
