# Sharp Two-Trine visibility and a six-label selection obstruction

**Exact results.** Write \([q]=qq^*\) for a unit vector, \(\omega=e^{2\pi i/3}\), and
\[
 q_{j,k}=\sqrt x\,e_0-\sqrt{1-x}\,\omega^k e_j,\qquad
 j=1,2,\quad k=0,1,2,\quad 1/5\le x\le1/2.
\]
At \(x=1/3\), the actual POVM with six effects \([q_{j,k}]/2\) has critical projective visibility in
\[
             (0.8286190090704513,\ 0.8286190090704514).
\]
For general \(x\) the six directions have an exact contact threshold given below. They suffice at \(v_H=(1+4\cos(\pi/9))/6\) exactly on the closed interval \([x_-,x_+]\), with
\[
 0.203122598649546<x_-<0.203122598649547,\qquad
 0.495149339608063<x_+<0.495149339608064.
\]
For \(x_+<x<1/2\) one can complete the directions to a nine-ray identity resolution where these six labels uniquely minimize weighted purity among all six-sets. Thus choosing six labels by this rule cannot prove the unrestricted theorem. Two entries of the [stored atlas](../qutrit-six-label-atlas/Result.md) also exhibit this obstruction. Other subsets can succeed.

## 1. Scalar formula

The contact threshold is the largest \(v\) for which every choice of costs \(A_i\succeq0,\ A_iq_i=0\) admits an orthonormal basis with a label on each column, repetitions allowed, and
\[
 \sum_\ell\langle u_\ell,A_{i_\ell}u_\ell\rangle
 \le (1-v)\sum_\ell\operatorname{tr}A_{i_\ell}/3 .
\]
Put \(c=\sqrt{x(1-x)}\), \(r=c/(1+x)\). For \(u,t\) with \(t,u+t,1-u-2t\ge0\), let
\[
 a=\sqrt{1-u-2t},\qquad b=\sqrt t,\qquad d=\sqrt{u+t},\qquad
 F(u,t)=a(b+2d)+\sqrt3\,d,\qquad f(u)=\max_t F(u,t).
\]
The exact answer \(v\) is the unique root in \([0.78,0.84]\) of
\[
                          v=r f(v).                                      \tag{1}
\]
The maximum is over a compact interval. The geometric mean of two nonnegative variables is concave, so \(F\) is jointly concave. For \(0.78\le u\le0.84\) the maximizing \(t\) is unique and interior by strict concavity and the endpoint slopes. At this point
\[
 f'(u)=-\frac{b+2d}{2a}+\frac{2a+\sqrt3}{2d}<-\frac13
\]
using \(a\le\sqrt{0.22}\) and \(d\ge\sqrt{0.78}\). The derivative follows from the interior maximum, or from the tangent inequality and the same feasible \(t\) for nearby \(u\). This tangent bounds \(F\) on its entire domain.

We have \(1/3\le r\le1/(2\sqrt2)\), with the maximum at \(x=1/3\). Direct bounds give \(f(0.78)\ge F(0.78,0)>2.34\) and \(2.31<f(0.84)<2.34\). For the upper bound the last two terms \(2ad+\sqrt3\,d\) at \(u=0.84\) have initial \(t\)-slope less than \(-3\), so use their tangent and \(ab\le0.4\sqrt t\). These inequalities prove existence and uniqueness. At an optimizer for (1), \(a>1/4\) since \(\sqrt5/4+\sqrt3<2.31\), so \(f'(v)>-2\sqrt5\). Define
\[
       \lambda=\frac{1}{1+x-c f'(v)},\qquad h=1-\lambda(1+x).
\]
Then \(0.22<\lambda<0.78\) and \(h=-\lambda c f'(v)>0\). These estimates and the numerical isolations are verified in [transition.py](transition.py). It uses tangent bounds on the maximizing \(t\) and rational enclosures for square roots. The interval for \(x\) follows by solving \(r(x)\ge v_H/f(v_H)\).

## 2. A matching cost and a basis

Write \(p_{j,k}=\sqrt{1-x}\,e_0+\sqrt{x}\,\omega^k e_j\). Take trace-one complementary costs
\[
 A_{j,k}=\lambda[p_{j,k}]+(1-\lambda)[e_{3-j}].
\]
The required lower bound on every assigned cost sum is \(1-v\). When the labels all belong to one orbit the cost is at least \(1-\lambda\) by completeness of the basis. With a repeated label and a distinct singleton, the cost is at least \(1-\max(\lambda,1-\lambda)\), since the cost for the repeated label has trace one. Both bounds exceed \(1-v\).

All remaining triples reduce by phase changes and interchange of the two outer coordinates to \((1,1),(1,2),(2,0)\). Denote their costs by \(A_+,A_-,B\). Fix the unit column \(z\) for \(B\). On the plane orthogonal to \(z\), the other two columns can achieve
\[
 1+z^*\left(B-\tfrac12(A_++A_-)\right)z
     -\tfrac12\,\operatorname{gap}_{z^\perp}(A_+-A_-),                  \tag{2}
\]
and no smaller value. This follows by assigning the eigenvectors of the compressed difference in the minimizing order. The difference has entries \(-i\sqrt3\lambda c,i\sqrt3\lambda c\) in positions \(01,10\), with all others zero. Its compression has determinant \(-3\lambda^2 c^2 |z_2|^2\) by the cofactor identity, and trace \(-2\sqrt3\lambda c\,\operatorname{Im}(\bar z_0z_1)\). Consequently (2) equals
\[
 1-hu-\lambda c M,\qquad u=|z_2|^2-|z_1|^2,\quad
 M=-\operatorname{Re}(\bar z_0z_1+2\bar z_0z_2)
       +\sqrt3\sqrt{|z_2|^2+(\operatorname{Im}\bar z_0 z_1)^2}.
\]
Set \(t=|z_1|^2\) so \((a,b,d)\) above are the three magnitudes. We claim
\[
                    M\le f(v)+f'(v)(u-v).                              \tag{3}
\]
For \(d\ge1/\sqrt3\), \(d\ge\sqrt3\,ab\). If \(ab>0\), set \(w=-\operatorname{Re}(\bar z_0 z_1)/(ab)\). The square root term is at most \(\sqrt3 d+\sqrt3 a^2b^2(1-w^2)/(2d)\). Its increase over \(\sqrt3 d\) is at most \(ab(1-w)\). Hence \(M\le F(u,t)\), also true if \(ab=0\). Use the global tangent bound. For \(d<1/\sqrt3\), the first term of \(M\) is at most \(\sqrt5/2\) and \(\sqrt{d^2+a^2 b^2}\le(1+d^2)/2\). Thus \(M<\sqrt5/2+2/\sqrt3<2.31<f(v)\). Here \(u<v\), proving (3).

Using \(h=-\lambda c f'(v)\) and (1) gives \(hu+\lambda c M\le v\). Equality holds at \(u=v\), the maximizing \(t\), and the real vector \(z=(-a,b,d)\), with the other columns chosen as above. With this fixed basis and labeling the cost is \(1-v\) **for every** mixing parameter in \([0,1]\) in place of \(\lambda\). Indeed the minimizing eigendirections of the difference are independent of its positive scale and (1) cancels the scale coefficient in (2). The zero scale follows by continuity.

## 3. From symmetry to arbitrary costs and a primal threshold

Average this labeled basis under independent powers of \(\omega\) on the two outer coordinates, their interchange, and conjugation, moving labels with rays. Write \(F_i\) for the mean effect on label \(i\). Transitivity gives \(\operatorname{tr}F_i=1/2\). The stabilizer rotating the unused coordinate kills its cross terms. Evaluating the previous cost sum at mixing parameters zero and one shows
\[
 Q_i F_i Q_i=\frac{1-v}{6}Q_i,\qquad Q_i=I-[q_i].
\]
Thus every collection of complementary costs attains the contact bound in expectation and some basis attains the inequality. The trace-one costs in Section 2 give the converse at every larger visibility.

For \(x=1/3\), conjugation and covariance leave just one possible extra real coefficient \(b_0\) in
\[
 2F_i=v[q_i]+(1-v)I/3+b_0(q_ip_i^*+p_iq_i^*).
\]
The sum of the \(F_i\) is identity. Its \(00\) entry forces \(b_0=0\), as \(c>0\). This is a projective simulation of the depolarized Two-Trine POVM. Conversely, testing a visibility \(v'>v\) on the same POVM with the trace-one costs of Section 2 gives cost \(1-v'<1-v\), impossible even for mixtures and classical postprocessings. The proof of primal sharpness uses \(x=1/3\).

## 4. A resolving family on which best purity fails

Take \(x_+<x<1/2\). Add the three directions \((e_1-\omega^k e_2)/\sqrt2\) to the six above. Give each original direction weight \(1/(6x)\) and each added direction weight \((3-1/x)/3\). Directly summing the projectors gives \(I\) with strictly positive weights.

For a six-set with Gram matrix of squared overlaps \(G\), define its weighted purity by \(\min_{y\ge0,\ \sum y_i=1} y^T G y\). Put \(\epsilon=1/2-x\), so \(0<\epsilon<1/100\). On every six-set
\[
 G=\tfrac34 I+\tfrac14\mathbf1\mathbf1^T+R,\qquad \|R\|_{\rm op}\le5\epsilon .
\]
The diagonal corrections are zero. Within either original orbit the off-diagonal correction is \(3\epsilon^2\), between the two orbits it is \(-\epsilon+\epsilon^2\), between old and new it is \(\epsilon/2\), and within the new orbit it is zero.

On the original six-set the minimum is attained at \(w=\mathbf1/6\) by constant row sums and positivity. Its value is \(3/8-\epsilon/2+3\epsilon^2/2\). On any other six-set with counts \(p,q,k\) in the three orbits one has \(k\ge1,\ p+q+k=6,\ p,q,k\le3\). Thus \(-2pq+(p+q)k\ge-7\). The uniform value is at least \(3/8-7\epsilon/36\). Writing \(y=w+z\), the cross term \(2z^TRw\) can lower this by at most
\[
       \frac{25\epsilon^2}{6(3/4-5\epsilon)}
\]
after including the positive quadratic in \(z\). This still gives a strictly larger value than on the original six-set. Thus both weighted and uniform purity uniquely prefer the insufficient subset. The regularized [screening rule](../qutrit-six-label-corpus/screen.py) also selects it since its trial weighting there is uniform and on every other set the trial value is at least the weighted minimum.

## 5. Two literal atlas failures

[atlas.py](atlas.py) checks all 84 choices by rational arithmetic for X01-00874 and X01-01981 in the [stored directions](../qutrit-six-label-atlas/directions.bin.gz). The regularized rule, true weighted purity, and uniform purity all have the same strict minimizer on each input. A [cost witness](witness.json) makes every assignment on that minimizer have shifted loss greater than \(19/100000\) times the sum of the six cost traces. The [other six-sets already verified](../qutrit-six-label-atlas/Result.md) pass at \(v_H\).

Each integer cost matrix is positive definite before compression onto the exact complementary plane. A common positive scale can be dropped. Write \(C_i=A_i-\alpha s_i I\) using an upper bound on \(\alpha_H\) and let \(\mu=(19/100000)\sum s_i\). Constant assignments satisfy \(\operatorname{tr}C_i>\mu\). The ordered binary check is \(C_i-C_j+(\operatorname{tr}C_j-\mu)I\succ0\). For each unordered triple the verifier checks \(C_i-Y-\beta_i I\succ(\mu/3)I\), with a common traceless Hermitian \(Y\) and \(\sum\beta_i=0\). Summing on orthogonal columns proves the strict bound. All three comparisons for the selected subset use exact integer or rational arithmetic.

## Replay

~~~sh
python3 -IS transition.py
python3 -IS atlas.py
~~~

See [the exact threshold log](transition.log) and [the exact atlas log](atlas.log). For the floating point [phase sweep](probe.log) and [atlas candidates](candidates.log), use NumPy, SciPy and Clarabel in a separate copy.

~~~sh
export PYTHONPATH=../qutrit-six-label-corpus:../qutrit-interpolation-stress:../qutrit-six-label-phased-sic:../qutrit-hesse-six-stability:../qutrit-hesse-six-labels:../qutrit-six-residual-census:../qutrit-residual-shape-duals:../qutrit-tilted-residual-oracle:../qutrit-adaptive-filter-triples:../qutrit-triple-cost-continuum:../qutrit-triple-cost-pairs:../qutrit-pure-quadratic-envelope:../qutrit-matrix-outliers:../qutrit-matrix-distinct-six:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python probe.py
python candidates.py
~~~

These finite failures concern one selection rule. The unrestricted Hesse theorem remains open.
