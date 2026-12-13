# A most-biased anchor fails on an interval

**Analytic result.** At every lower eigenvalue fraction \(9/100\le d\le 7/20\) there is a resolving frame with a unique most-biased label 0 for which every constant labeling, every two-label basis and every three-label basis containing 0 loses strictly, even at visibility .793. This includes five labels and six distinct labels. The restriction on the three-label tests is essential. The construction is no counterexample to N22.

**Floating search.** The two-draw fits at all seven requested floors had effectively zero optimized margin. No positive left endpoint was established by this search. At .05 the physical search did not detect a restricted violation, which leaves this floor undecided.

## Hand proof

In the orthonormal coordinates \(e_0,e_1,e_2\) take the labels \(0,F,T_0,T_1,T_2\) with rays and resolution weights
\[
 e_2,\ e_1,\ (17e_0+16\omega^j e_2)/\sqrt{545},\qquad
 33/289,\ 1,\ 545/(3\cdot289),
\]
where \(\omega=e^{2\pi i/3}\). The last ray and weight are used for each j. The sum of the weighted projectors is the identity by cancellation of the phases. Denote by \([w]\) the outer product \(ww^*\), also for unnormalized vectors.

Use the following costs, in common arbitrary units.
\[
 A_0=10000\,\operatorname{diag}(1-d,d,0),\quad A_F=\operatorname{diag}(f,0,h),\quad
 A_{T_j}=L[16e_0-17\omega^j e_2]+b[e_1].
\]

| d | f | h | L | b |
|---|---:|---:|---:|---:|
| .09 | 1094 | 110 | 5 | 1120 |
| .35 | 1200 | 1060 | 21/2 | 3110 |

Interpolate these entries linearly. The costs annihilate their rays. At the endpoints both eigenvalues on each ordinary complementary plane exceed \(ds_i\) for \(s_i=\operatorname{tr}A_i\). This follows from the pairs \((f,h),(545L,b)\). It persists throughout because each \(s_i\) is nondecreasing. In fact, for interpolation parameter t, the interpolated endpoint products exceed \(d(t)s_i(t)\) by \(t(1-t)(d_1-d_0)(s_i(1)-s_i(0))\). The anchor has lower share exactly d.

Let \(\alpha=69/1000\), \(C_i=A_i-\alpha s_i I\). Each constant assignment has loss \(.793s_i>0\). For any label i used once and j used twice, the loss equals the expectation of \(C_i-C_j+.793s_j I\) in the column assigned i. At each endpoint all these matrices are positive definite. To check the arithmetic, use the splitting \(U=\operatorname{span}(e_0,e_2)\) and the flag \(e_1\). The seven ordered pair types are \(0F,F0,0T,T0,FT,TF,T_0T_1\). In this order of tests one can take the following common strict lower bounds.

| d | flag | each diagonal on U | determinant on U |
|---|---:|---:|---:|
| .09 | 1247 | 237 | 170570 |
| .35 | 4347 | 198 | 1208548 |

For the only two types of remaining triples \(J=(0,F,T_0)\) or \((0,T_0,T_1)\), choose a Hermitian Y zero on the flag with block
\[
 Y|_U=\begin{pmatrix}a&c\zeta\\c\bar\zeta&h' \end{pmatrix}.
\]
Take \(\zeta=1\) for the first type and \(\zeta=1+\bar\omega\) for the second. The three offsets follow the order of J.

| d | type | a | c | h' | offsets |
|---|---|---:|---:|---:|---|
| .09 | first | 90 | −1069 | −1051 | 900, 0, 1120 |
| .09 | second | −942 | −670 | −961 | 900, 1120, 1120 |
| .35 | first | 40 | −1440 | −3030 | 2470, 0, 2110 |
| .35 | second | −1600 | −960 | −3500 | 2770, 2180, 2180 |

Each \(A_i-Y-z_i I\) for \(i\in J\) is positive semidefinite. The following entries are minima over the three blocks and the last column gives \(\operatorname{tr}Y+\sum_{i\in J}(z_i-\alpha s_i)\).

| d | type | flag | U diagonal | U determinant | loss lower bound |
|---|---|---:|---:|---:|---:|
| .09 | first | 0 | 70 | 11639 | 20.619 |
| .09 | second | 0 | 61 | 29872 | 16.39 |
| .35 | first | 0 | 538 | 122465 | 134.6175 |
| .35 | second | 730 | 730 | 2842710 | 121.115 |

All these tests are rational arithmetic. In the U block use \(\det M=M_{00}M_{22}-|M_{02}|^2\) and \(|u+v\bar\omega|^2=u^2-uv+v^2\) for real u and v. Phase rotation and conjugation cover the other triples. Summing the inequalities over an orthonormal basis gives the last column because the three projectors sum to I. Interpolate Y and the offsets along with the costs. Matrix positivity and the strict loss lower bounds persist by convexity. Increasing visibility from .793 to \(v_H\) or .79313 increases the loss for every labeling.

**Six distinct rays.** Split F into \(\cos t\,e_1\pm\sin t\,e_0\) with weights \(1/(2\cos^2t)\). Multiply all trine weights by \(1-\tan^2t\) and set the anchor weight to \(1-(256/289)(1-\tan^2t)\). These weights still resolve the identity. Rotate the two copies of \(A_F\) with their rays. At zero the added anchored triple reduces to a two-label assignment. Its loss is strictly positive. Compactness of the basis group and the closed interval of d, together with the finite number of assignments, preserve strict positivity at all sufficiently small nonzero t. The ordinary eigenvalue fractions remain unchanged. The six projectors are linearly independent over the reals since the two flag projectors add independent flag diagonal and flag cross terms to the four-dimensional U block.

## Numerical paths and limitations

[marked.py](marked.py) fixes the anchor exactly and applies the Lorentz-cone scaling \(1-2d\) to each ordinary trace-free part. The inner game maximizes the smallest adjusted basis loss at trace sum equal to the number of labels. A positive value means the restricted test fails. [search.py](search.py) varies a residual isometry, retaining the exact resolution. The [gradient checks](grad.log) use centered differences with step .001. The [56 searches](global/report.csv) include 48 iteration-limit and three abnormal terminations. [Continuation](continue.log) found positive six-label restricted scores .01417 and .03255 at .09 and .10, respectively. Their unrestricted-label games were negative. [The trine family](trine.log) gave an apparent lower crossing near .083402 for an anchor of weight .001.

[twodraw.py](twodraw.py) fixes the upper eigenvector and varies the lower eigenvector in its orthogonal plane. The zero-cost kernel is the remaining direction. For each of the two independent ordinary draws the exact substitution \(D=(1-2d)T+d\,\operatorname{tr}(T)I_2\) with \(T\succeq0\) imposes the requested floor. The same linear map acts by congruence on the lifted quadratic forms. The compact test uses the previous angular kernels and additional signed terms involving the anchor eigenvector. The [summary](two.log) reports optimized gaps, number of feasible fresh triples, scores below −1e−7 and minimum. All gaps have magnitude below 5e−9. A near-zero score on a fresh row has no evidentiary value for a fit of effectively zero size. [Numerical audit](check.log) also records solver tolerances near the boundary and recomputes the hand tables in double precision.

## Replay

From this directory use Python with NumPy, SciPy and Clarabel. First inspect the saved data. The last three commands regenerate the searches.

~~~sh
export PYTHONPATH=../qutrit-pure-quadratic-envelope:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python3 check.py
python3 search.py
python3 trine.py
python3 search.py 2 42
python3 continue.py 2
python3 twodraw.py 2
~~~
