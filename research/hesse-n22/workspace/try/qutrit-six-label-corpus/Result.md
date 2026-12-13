# A six-label certificate on 755 neighborhoods

**Exact finite covering result.** Take any of the 755 rows of the archived [corpus](../qutrit-interpolation-stress/corpus.npz). Interpret each nonzero direction by normalizing its literal complex binary64 coordinates. Let each projector change independently by at most
\[
                  r_*=949212/10^{10}
\]
in operator norm. For the resulting directions \(X_i\), one can select at most six labels before seeing any costs. For every \(A_i\succeq 0\) with \(A_iX_i=0\), some orthonormal basis with labels in that set, possibly repeated, satisfies
\[
 \sum_{j=1}^3 \langle e_j,A_{i_j}e_j\rangle
 \ \le\ \alpha_H\sum_{j=1}^3\operatorname{tr} A_{i_j},\qquad
 \alpha_H=(1-v_H)/3,\quad v_H=(1+4\cos(\pi/9))/6.
\]
There are 17 rows of each size 4, 6, 7, 8 and 10, plus 23 of size 5 and 647 of size 9. There is no identity resolution hypothesis on the selected directions. The assertion concerns the contact inequality. It does not by itself imply a simulation for a particular noisy measurement or the global theorem.

## Basis distributions

For 753 rows the witness uses a fixed subset and a fixed distribution throughout the entire neighborhood. Entries of a Hermitian matrix are stored as three diagonal entries, three upper real parts in lexicographic order and three upper imaginary parts in that order. All entries use one implicit common scale. The verifier checks positivity by the three leading principal minors.

* A binary block for \((i,j)\) is a positive matrix \(M\) with trace \(s\). Sample an eigenvector according to the normalized eigenvalues and label it \(i\). Give an orthonormal completion label \(j\). At mass \(s\) the mean effects are \(M,sI-M\).
* A ternary block contains three positive matrices, each of trace \(s\), summing to \(sI\). They are the mean effects of a basis distribution of mass \(s\). To see this, divide by \(s\) and consider an extreme point of this compact convex set. If all three ranks are at least two, the traceless Hermitian perturbations supported on the three ranges have total real dimension at least nine. Their sum lies in dimension eight. A nonzero kernel perturbation works with both signs for small magnitude, contradicting extremality. Otherwise one effect is a rank-one projector. The other two sum to the complementary projector and can be jointly diagonalized on that plane. Their trace constraints give a convex combination of the two assignments in this eigenbasis.

Let \(F_i\) be the total mean effect, \(t_i=\operatorname{tr}F_i\). The total mass is positive. The expected number of uses of label \(i\), times the total mass, is \(t_i\). It suffices to bound the compression of \(F_i/t_i\) to \(X_i^\perp\) by \(\alpha_H I\). In fact the bound below is strict for all 753 rows.

## Two matrix checks

Set \(D=10^{10}\), \(A=689571953\). Then \(A/D<\alpha_H\) since \(9-18A/D\) lies above the root greater than six of \(T(T-6)^2=24\). For the central projector \(P\), set \(Q=I-P\), \(G=F_i/t_i\). The first verifier computes integer upper bounds
\[
 a/D\ge\lambda_{\max}(QGQ),\qquad b/D\ge\|QGP\|.
\]
For \(P=[q]\), \(h=q^*q\), \(m=q^*F_iq\), \(m_2=\|F_iq\|^2\), the two-dimensional compression of \(hF_i\) has trace \(ht_i-m\) and squared Frobenius norm
\(h^2\operatorname{tr}(F_i^2)-2hm_2+m^2\). Its larger eigenvalue follows from these two invariants. Also \((ht_i)^2\|QGP\|^2=hm_2-m^2\). All square roots are rounded outward by integer arithmetic.

A unit vector \(z\) orthogonal to the changed ray has \(\|Pz\|\le r\). Thus
\(\langle z,Gz\rangle\le a/D+2rb/D+r^2\).
The [first replay](verify.log) reports the verified radii for each size. In 689 rows the radius is at least \(1/100\), in 522 at least \(1/20\).

The [second replay](audit.log) checks the full ambient inequalities directly at \(r=r_*\),
\[
 \frac AD I + \lambda(P-r^2I)-G\succ0,\qquad
 \lambda=1+\frac b{Dr}.
\]
This test uses no upper bound on the compressed eigenvalue. Any positive value of the multiplier that passes suffices. All 4,461 tests passed.

## Hesse entries and numerical search

Rows 0 and 79 lie within \(10^{-14}\) per ray of Hesse. In each nonzero coordinate pair \((u,w)\) the distance squared is
\(|w+\omega^b u|^2/(2(|u|^2+|w|^2))\). The verifier encloses \(2\cdot10^{20}\omega^b\) within one unit using an integer square root. Since \(3(r_*+10^{-14})<1/350\), the [six-label stability theorem](../qutrit-hesse-six-stability/Result.md) applies. In these two neighborhoods the selected set may depend on the perturbed directions.

**Floating point search.** The [initial screen](screen.log) ranked six-sets by an approximate weighted purity. Of the 698 inputs of sizes 6 through 9, only the two Hesse rows missed the negative threshold after 868 solves. Their small negative objective estimates do not certify a strict gain. The [first extra screen](first-extra.log) skipped R10-033 because its solver residual exceeded the discovery cutoff. A looser numerical filter recovered it, and every [extra witness](extras.log) passed the same strict integer checks. No solver tolerance enters the proof.

## Replay

From this directory run the following with the standard library only.

~~~sh
python3 -IS ../qutrit-hesse-six-labels/proof.py
python3 -IS ../qutrit-hesse-six-stability/dual.py
python3 -IS ../qutrit-hesse-six-stability/station.py
python3 -IS ../qutrit-hesse-six-stability/constants.py
python3 -IS verify.py
python3 -IS audit.py
~~~

To repeat the floating point discovery in a separate copy with NumPy, SciPy and Clarabel, run

~~~sh
export PYTHONPATH=../qutrit-six-label-phased-sic:../qutrit-hesse-six-stability:../qutrit-hesse-six-labels:../qutrit-six-residual-census:../qutrit-residual-shape-duals:../qutrit-tilted-residual-oracle:../qutrit-adaptive-filter-triples:../qutrit-triple-cost-continuum:../qutrit-triple-cost-pairs:../qutrit-pure-quadratic-envelope:../qutrit-matrix-outliers:../qutrit-matrix-distinct-six:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python screen.py
python round_effects.py
python extras.py
~~~

Solver versions can change the rounded witnesses. Run both integer checks on any regeneration.
