# A fixed six-label selection along the phased qutrit SIC family

**Exact contact theorem.** Number the nine projectors \(P_{3a+b}(t)\) by the left cyclic shift by \(a\) of
\[
 q_b(t)=(1,-\omega^b e^{it},0)/\sqrt2,\qquad \omega=e^{2\pi i/3}.
\]
It suffices to use \(0\le t\le\pi/9\). Complex conjugation reverses the sign of \(t\), with a permutation of the cube roots. A diagonal unitary with consecutive coordinate ratios \(e^{2\pi i/9},e^{2\pi i/9},e^{-4\pi i/9}\) increases \(t\) by \(2\pi/9\) up to a root permutation.

Put
\[
 p=\tan(t/2)/\sqrt3,\qquad
 v(p)=v_H+p/8-p^2/5,\qquad v_H=(1+4\cos(\pi/9))/6.
\]
For every choice of positive semidefinite costs \(A_i\) with \(A_iP_i(t)=0\), there is an orthonormal basis with three distinct labels from the **fixed set**
\[
 S=\{1,2,4,5,6,8\}
\]
and shifted loss at most zero at \(v(p)\). The seventeen permitted triples are exactly the triples in \(S\) that are independent at \(t=0\). The choice of set and list of triples is independent of the costs. At \(t=0\) the threshold is sharp by the [Hesse classification](../qutrit-hesse-six-labels/Result.md). The gain for \(t>0\) is a lower bound for the complementary-cost game. It does not assert an identical gain in the projective-simulation visibility of the fixed SIC measurement.

**Perturbed directions.** If nine rank-one directions are each within projector operator norm \(1/25000\) of the corresponding phased ray, some six-label subset suffices at \(v_H\) for every choice of complementary positive costs. The subset may depend on the directions. This adds a subset restriction to the local problem. A larger [nine-label tube](../qutrit-hesse-cone/Result.md) is available when more labels are permitted.

## Proof by interpolated basis mixtures

For a triple \(J\), a collection of three positive semidefinite matrices of common trace \(m_J\) and sum \(m_J I\) is a mixture of ordered bases of total mass \(m_J\). To see this, divide by the positive trace. If all three ranks are at least two, the real space of supported traceless perturbations has dimension at least nine. Their sum lies in dimension eight, so a nonzero two-sided perturbation preserves every constraint. Such a point is not extreme. If one term has rank one, the other two act on its orthogonal plane, sum to the identity there and diagonalize simultaneously. They are a convex mixture of complementary ordered projections. The zero-trace case is trivial.

Use \(F_i\) for the aggregate effect for label \(i\) of any such mixture over the seventeen triples. With \(Q_i=I-P_i(t)\), it suffices to show
\[
 Q_i F_i Q_i \preceq \alpha(p)\operatorname{tr}(F_i) Q_i,\qquad
 \alpha(p)=\frac{9-T}{18}-\frac p{24}+\frac{p^2}{15},\quad T=3+6v_H .
\]
Indeed, pairing with \(A_i=Q_i A_i Q_i\) and summing gives nonpositive mean shifted loss. Some basis in the mixture has nonpositive shifted loss.

The initial mixture is the exact [six-label polar distribution](../qutrit-hesse-six-labels/Result.md). All subsequent nodes use the same list of seventeen triples in lexicographic order. [field.json](field.json) stores rational parameters and three Hermitian matrices per triple. Each matrix is encoded by its diagonal followed by the coefficients of \(1,i\sqrt3\) in the upper triangular entries. Every node has positive matrices, common trace within each triple and the required sum. The integer units cancel upon normalizing the total mass to one. The verifier then multiplies all mixtures by the same positive polar denominator \(D\) used at Hesse. This preserves the inequality.

Interpolate the mixtures linearly in \(p\) on each segment. Convexity preserves all basis-mixture constraints. Write \(U=1+3p^2\), \(N=1-3p^2+2(1+2\omega)p\). Then \(e^{it}=N/U\) since \(1+2\omega=i\sqrt3\). A basis of the complementary plane is given by the same cyclic shifts of
\[
  (U,\omega^b N,0),\qquad (0,0,U).
\]
The compression of \(\alpha(p)\operatorname{tr}(F_i)I-F_i\) in these vectors is a Hermitian polynomial of degree at most seven. Its degree-seven Bernstein controls on each segment are obtained from exact values at eight equally spaced parameters. Nonnegative diagonal entries and determinant certify each control. A Bernstein convex combination preserves positivity.

This proves the inequality through \(p=51/500\). The latter exceeds \(\tan(\pi/18)/\sqrt3\) by the triple-angle tangent identity, checked by integer inequalities. The proof uses the real cubic field of \(T\) and its extension by \(\omega\). No numerical spectral tolerance enters the verification.

## Perturbation bound

Take \(\rho=1/25000\), \(p_0=13/25000\). For \(p\le p_0\) each perturbed direction lies within
\(\rho+\sin(t/2)\le\rho+\sqrt3\,p_0\)
of its Hesse reference ray. Thus the aligned chordal tuple distance is at most \(3(\rho+\sqrt3\,p_0)<1/350\). The [six-label stability theorem](../qutrit-hesse-six-stability/Result.md) applies.

For \(p\ge p_0\), normalize each \(F_i\) by its trace. Its positive square root has norm at most one, and norm at most \(\sqrt{\alpha(p)}\) on the original complementary plane. A unit vector in the perturbed complementary plane has component of norm at most \(\rho\) along the original ray. Its quadratic form is therefore at most
\[
 (\sqrt{\alpha(p)}+\rho)^2\le\alpha(p)+2(0.263)\rho+\rho^2\le (1-v_H)/3 .
\]
Here the gain is increasing throughout the parameter interval, and the last bound is checked at \(p_0\).

## Exact replay

Keep the adjacent qutrit-hesse-local, qutrit-hesse-six-labels and qutrit-hesse-six-stability directories. Standard Python suffices.

~~~sh
python3 -IS ../qutrit-hesse-six-labels/proof.py
python3 -IS ../qutrit-hesse-six-stability/dual.py
python3 -IS ../qutrit-hesse-six-stability/station.py
python3 -IS ../qutrit-hesse-six-stability/constants.py
python3 -IS intervals.py field.json
python3 -IS audit.py field.json
~~~

[The main check](exact.log) verifies 14 intervals, 714 positive node effects and 672 Bernstein controls. [The audit](audit.log) checks strict signs away from the zero endpoint controls, verifies 168 rational interior comparisons with the ambient projector formula and checks the tube constants.

## Numerical discovery and limits

[The two orientations](game.log) behave differently close to zero phase. The chosen orientation gave a favorable first variation. [Numerical dual diagnostics](discovery.log) suggested a larger initial slope. [The first search](first.log) for the gain \(0.13p-p^2/4\) stopped at a failed small node. That failure does not decide the proposed bound. [The final search](fit.log) used \(p/8-p^2/5\) and exact acceptance tests. It uses only ternary effects from the dual calculation, discarding the binary blocks. NumPy, SciPy and Clarabel are required only to regenerate the search.

~~~sh
export PYTHONPATH=../qutrit-hesse-six-labels:../qutrit-six-residual-census:../qutrit-residual-shape-duals:../qutrit-tilted-residual-oracle:../qutrit-adaptive-filter-triples:../qutrit-triple-cost-continuum:../qutrit-triple-cost-pairs:../qutrit-pure-quadratic-envelope:../qutrit-matrix-outliers:../qutrit-matrix-distinct-six:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python six.py
python discover.py
python generate.py candidate.json
python3 -IS intervals.py candidate.json
~~~
