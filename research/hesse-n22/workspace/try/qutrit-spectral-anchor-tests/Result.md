# Limits of choosing one label by its weight and cost spectrum

**Exact negative result for a restricted game.** Consider positive weights \(p_i\) and qutrit ray projectors \(P_i\) with \(\sum p_iP_i=I\). Each \(A_i\ge0\) kills its ray. Write \(\ell_i\le r_i\) for the two eigenvalues on the orthogonal plane, \(s_i=\ell_i+r_i\), and \(\beta_i=(r_i-\ell_i)/s_i\). All examples have \(\ell_i>0\). Set
\[
 V=(1+4\cos(\pi/9))/6,\qquad \alpha=(1-V)/3,\qquad C_i=A_i-\alpha s_i I.
\]
A labeled orthonormal basis has loss \(\sum_j\langle b_j,C_{i_j} b_j\rangle\). A winning basis has nonpositive loss. The restricted game allows every constant and binary assignment and every ternary assignment containing a chosen label.

1. For **every real power** \(d\), any rule maximizing a strictly coordinate-increasing function of \((p_i^d\ell_i,p_i^d r_i)\) can fail on an extreme **six**-effect resolution. It suffices that the function be strictly increasing when both arguments increase. This covers weighted trace, largest or smallest plane eigenvalue, and every Schatten norm. Case 1 works for the entire range \(d\le4\). The [archived heaviest example](../qutrit-anchor-game/Result.md) works for \(d\ge4\).
2. Even a unique maximum of \(\beta_i\) equal to \(83/100\) can fail on an extreme six-effect resolution. In case 2 that label also has the largest trace and largest eigenvalue.
3. On an **eight**-effect resolution one label simultaneously maximizes \(p_i,\ell_i,r_i,\beta_i\), all strictly, and fails. Thus every increasing selection rule on these four statistics that strictly respects simultaneous domination fails on the same input. A specified perturbation makes this resolution extreme.

Each new unperturbed example has minimum restricted loss greater than \(1/2000\) and an explicit unrestricted assignment of loss less than \(-1/2000\). These results leave the full Hesse conjecture open. In particular selection based on several labels or on their relative geometry remains possible.

## Construction

The apex is \(e_0\) with weight \(a\). On the first circle use the \(p\)th roots \(\zeta\) and on the second use the \(q\)th roots \(\eta\). The rays and their weights are
\[
 g_\zeta=\sqrt x\,e_0+\zeta\sqrt{1-x}\,e_1,\quad u,\qquad
 h_\eta=\sqrt y\,e_0+\eta\sqrt{1-y}\,e_2,\quad v.
\]
Here \(v=(3-a-pu)/q,\ x=1-1/(pu),\ y=1-1/(qv)\). Root sums vanish. The diagonal entries of the resolution are \(a+pux+qvy=pu(1-x)=qv(1-y)=1\).
With \(E_j=[e_j]\) and \([r]=rr^*\), the costs are
\[
 mE_1+nE_2,\qquad t(E_0+E_1-[g_\zeta])+wE_2,\qquad
 cE_1+b(E_0+E_2-[h_\eta]).
\]

All columns from \(a\) to \(b\) are integers in units \(10^{-4}\).

| case | p | q | a | u | m | n | t | w | c | b |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 3 | 4850 | 5002 | 1590 | 8410 | 570 | 1650 | 1350 | 7130 |
| 2 | 2 | 3 | 4300 | 5001 | 850 | 9150 | 608 | 1830 | 2162 | 6008 |
| 3 | 3 | 4 | 4300 | 3340 | 2100 | 7900 | 950 | 1050 | 1980 | 7410 |

In case 1 the apex weight is strictly smallest. At \(d=4\) both weighted eigenvalues strictly dominate every other pair. Decreasing the power only strengthens the comparisons. The archived example has strictly largest apex weight and the two strict comparisons at \(d=4\), so increasing the power suffices there. The exact [checker](proof.py) verifies the comparisons, including both endpoints of this argument. The earlier checker verifies the archived losses.

## Exact loss bounds

The polynomial \(T(T-6)^2-24\) increases on \(T>6\), with the target root at \(T=3+6V\). It places \(\alpha\) between \(6895719/10^8\) and \(6895720/10^8\). Use the upper endpoint for all restricted lower bounds.

Diagonal unitaries independently recenter each circle. A pair within one circle has representatives at phases \(\pm i\) for opposite points, \(\exp(\pm i\pi/3)\) for trine neighbors and \(\exp(\pm i\pi/4)\) for square neighbors. A singleton on each circle can use phase 1. This covers every pair and every ternary set with the apex. A constant assignment costs \(\operatorname{tr} C_i\). Each binary order has the positive definite test
\[
 C_i-C_j+(\operatorname{tr} C_j-1/2000)I\succ0.
\]
For each ternary set the [rational witnesses](duals.json) supply a common Hermitian matrix \(Y\) and three numbers \(g_i\) satisfying
\[
 C_i-Y-g_i I\succ0,\qquad \operatorname{tr}Y+\sum_i g_i>1/2000.
\]
Summing along any labeled orthonormal basis gives the required bound.

The checker uses congruence by \(\operatorname{diag}(1,\sqrt{(1-x)/x},\sqrt{e(1-y)/y})\) with \(e=2\) for square neighbors and 1 otherwise. The stored matrix is the congruence of \(Y\) in units \(10^{-10}\). Recover its trace using the reciprocal squared scales. Imaginary entries are rational multiples of \(\sqrt3\) for trine pairs and rational otherwise. All three leading principal minors are checked with rational arithmetic.

For an unrestricted basis use \(e_1\) with a first-circle label. Match the other two columns in the 02 plane to a most separated pair on the second circle. Choosing the first column there along the top eigenvector of the difference of the two ray projectors gives loss
\[
 tx+b-b\sqrt{q y(1-y)}-\alpha(t+w+2(c+b)).
\]
Indeed the phase chord squared is 3 for the trine and 4 for the square. A squared rational comparison with the lower endpoint of \(\alpha\) gives the strict upper bound.

## Extremality

Linearly independent rank-one effects form an extreme resolution. In a convex decomposition each summand must have the same one-dimensional supports, so independence fixes its weights. For cases 1 and 2, the 11 and 22 entries fix the sum of coefficients on each circle in any linear dependence. The complex 01 and 02 entries fix their first Fourier modes. For two or three points these equations force each coefficient to vanish. The apex coefficient then vanishes.

In case 3 the same argument leaves exactly the alternating relation on the square. To make the example extreme, rotate the two **weighted columns** \(\sqrt u g_1,\sqrt v h_1\) by a real orthogonal matrix of angle \(2\arctan(10^{-6})\). Recompute weights by squared norms. The resolution stays fixed. Only these two new effects have nonzero 12 entries and these are opposite. Their coefficients in any dependence must agree, so such a dependence would give the old alternating relation with the coefficient on \(h_1\) equal to that on \(g_1\), hence zero.

Each weighted column changes by at most \(2\cdot10^{-6}\) since the synthesis matrix has norm one. The two weights change by at most \(4\cdot10^{-6}\), preserving the strict maximum. Normalizing gives ray changes below \(8\cdot10^{-6}\) in vector norm since the old norms exceed \(1/2\). Transport each affected cost by the real plane rotation taking its old ray to its new ray. The orthogonal matrix differs from the identity by the ray change in operator norm. Spectra are preserved. The change per expectation is below \(16\cdot10^{-6}\), so all assignment signs persist with margin \(>1/2500\).

## Replay

From this directory use Python 3.10 or later with the standard library. See [exact output](exact.log).

~~~sh
python3 -IS proof.py
(cd ../qutrit-anchor-game && python3 -IS verify.py)
~~~

## Numerical discovery

The unrestricted frame searches here optimize the restricted-game loss using an SDP and a polar parameterization. The candidate [trace, eigenvalue and relative gap search](search.log), [power search](indexfit.log), and [initial two-plane scan](scan.log) are floating point. The initial scan used the earlier geometry with the second circle on 12 and failed to find simultaneous dominance in several ranges. Moving both circles to planes containing the apex gave the [new examples](discover.log). All rounded witnesses were [fitted](fit.log) and then independently checked.

Optional numerical commands use NumPy, SciPy and Clarabel. The searches can produce different iterates. Run in a scratch copy to regenerate the witnesses.

~~~sh
export PYTHONPATH=../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python search.py
python indexfit.py
python scan.py
python discover.py
python fitdual.py
~~~
