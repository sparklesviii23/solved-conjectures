# An exact six-ray failure of the fixed two-frame extension

**Exact negative result for one construction.** In the [two-frame interpolation](../qutrit-two-frame-interpolation/Result.md), take the representative for assigned slot 0 and average over the two orders of the other slots. When there is freedom to express a flag vector using \(J_k,E_k\), use the minimum Euclidean norm coefficients as in [numerics.py](../qutrit-two-frame-interpolation/numerics.py). This fixes the extension away from the test set. Other polynomial coefficients that agree on Hesse and the flagged tetrahedron can behave differently.

## Six contacts and costs

Write \(\omega=e^{2\pi i/3}\). For \(a=1,2,\ j=0,1,2\) take
\[
 v_{aj}=(e_0+\sqrt2\,\omega^j e_a)/\sqrt3,\qquad
 d_{aj}=(\sqrt2\,e_0-\omega^j e_a)/\sqrt3,\qquad
 A_{aj}=d_{aj}d_{aj}^*.
\]
Each cost has trace 1 and kills its ray. The six projectors with weights \(1/2\) sum to I by the cube root identity. Write \(\alpha=(1-t_H)/3\).

Every independent triple uses two rays of one trine and one of the other. The 18 choices are equivalent by phase rotations of the coordinate axes, a swap of the axes and permutations. The remaining two triples have zero contribution. Take \((10,11,20)\) as representative. Its three squared overlaps are \(1/3,1/9,1/9\) and its determinant is \(4/9\). Let \(M_h\) be the proposed effect for the h-th ray, \(m=\sum_h\operatorname{tr}(M_h)/3\). Direct evaluation gives
\[
 \begin{split}
 .015454&<\operatorname{tr}M_0-\operatorname{tr}M_2<.015455,\\
 .034459&< e_0^*(\sum_h M_h)e_0/m-1<.034460,\\
 .040111&<\sum_h\operatorname{tr}(A_hM_h)/m-3\alpha<.040112.
 \end{split}
\]
The axis error and loss persist under the full weighted average because all triples have equal weights and the symmetries preserve the first coordinate line. The first two inequalities violate the ternary balance conditions, even with frame averaging for the second. The third is a diagnostic on the proposed effects.

**A valid basis beats these costs.** Use labels 10 and 11. Assign the positive eigenline of \(A_{10}-A_{11}\) to 11 and its orthogonal plane to 10. The loss is \(1-\sqrt{2/3}-3\alpha\in(-.024,-.023)\), since the cost rays have squared overlap \(1/3\). Thus this example refutes the fixed extension only. It supplies no strict separator for N22.

## Exact replay

Run `python3 -IS two.py` for the [integer log](two.log). The checker uses outward rounding to integer multiples of \(10^{-30}\). Multiplication uses all four endpoint products, inversion requires a strict sign, and square roots use integer square roots. The triple computation directly uses vectors in \(\mathbb C^3\). To check the coefficients, put \(T=3+6t_H\), \(L=\sqrt T,\ m_0=(T-3)/2,\ n=\sqrt{3/8}\). The positive square roots y of the Hesse Gram eigenvalues obey \(y^3-Ly^2+m_0y-n=0\). Reducing \(y^4\) gives the coefficients of the polar interpolant
\[
 c=(8/3)/(n-Lm_0),\quad b=(m_0-T)c,\quad a=-Lnc.
\]
The code brackets the unique \(T>6\) with \(T(T-6)^2=24\). For the flagged plane with \(x=1/\sqrt3,\ D_0=2/3\), \(K_i=2J_i-D_0E_i\). A vector \(p v_i+w v_j\) has coefficients \(((p+w/x)/D_0,-w/x)\) in \(J_i,E_i\). A flag multiple uses equal coefficients on the two identical columns. These are all the needed conversions.

## Floating-point census

[Geometry replay](data.log) covers all 855 entries of the local atlas_50.csv including its 100 path points, and all 9,660 entries actually present in atlas_10k.csv. The two compressed base data sets are copied here. The expansion uses the original [generator](../qutrit-cyclic-atlas/modal/expand_atlas_cpu.py), seed 20261201 and the zone and index encoded in each identifier. [Selected CSV columns](checkrows.csv.gz) check the maximum triple determinant, maximum squared overlap and minimum weight against both atlases. Their maximum absolute errors were below \(10^{-13}\). Frame residuals were below \(2\cdot10^{-12}\).

The [stress log](stress.log) includes the lowest recorded visibility entries by zone, Two-Trine, the real icosahedral lines, and the reducible \(R(h)\) family. The latter requires one more effect on the last coordinate when \(h>0\). Its three qubit rays have weight \(2/(3(1+h))\), and the extra ray has weight \(2h/(1+h)\). This completes the input to a POVM.

Out of 10,515 rows, 10,507 fail local balance, and 10,471 fail frame normalization at tolerance \(10^{-8}\). In 9,792 cases, some trace-one costs give positive normalized diagnostic loss. For each label, the maximizing cost projects onto the largest eigenline of the compressed aggregate effect. Allowing traces in \([1,1/\alpha-2]\) raises the count to 10,367. The maximizing traces are endpoint choices by linearity. Such costs need not lose against any other strategy. The atlas entries are samples, not independent proofs of thresholds.

To reproduce the census with NumPy from this directory, run

~~~sh
python3 data.py
PYTHONPATH=../qutrit-two-frame-interpolation python3 stress.py
~~~

The second command regenerates scores.csv. It also compares the vectorized calculation to the ordered three-slot implementation on twelve extra complex triples.
