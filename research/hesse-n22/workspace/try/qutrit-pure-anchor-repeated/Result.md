# Arbitrary complementary costs on the same ordinary ray

**Exact.** Fix the [pure-anchor formulation](../qutrit-pure-anchor-envelope/Result.md), $V=0.79313$ and $\alpha=(1-V)/3$. Use the [435-term function](../qutrit-pure-quadratic-envelope/features.py) with parameters $(5,6,2,1)$ and the [revised integer coefficients](../qutrit-pure-symmetric-cone/coeff.json) divided by $10^{10}$. Suppose the two ordinary slots have the **same ray** and both complementary costs are arbitrary, possibly different. The anchor cost is $t[e_0]$. Assume all assignments using these three labels have nonnegative shifted loss. Normalize the sum of the three prices to one.

The minimum score $m_{\rm rep}$ on this set satisfies
$$
      0.00338972904\ \le m_{\rm rep}<\ 0.003389729051 .
$$
The upper witness has strictly positive losses. This covers the type of obstruction in the [earlier diagonal example](../qutrit-pure-quadratic-envelope/Result.md). The [symmetric face theorem](../qutrit-pure-anchor-rational/Result.md) covers some distinct rays with matching spectra. Neither theorem covers a general pair of distinct rays.

## Reduction to identical costs

Write $F(X,Y)$ for the score at ordinary slots $X,Y$, keeping the anchor price fixed. The score is homogeneous of degree two in the prices and entries. Choose the same horizontal coordinates and phases for the two copies of the ray. Each free term is a sum of contributions depending on one cost and the geometry of the two rays. With identical rays it equals the average of its two diagonal values. For each of the signed kernels the contribution is $-z\operatorname{Re}\langle g(X),g(Y)\rangle$ with $z\ge0$. This includes the scalar harmonics, which take the value one at horizontal inner product one. Consequently
$$
 F(X,Y)\ge [F(X,X)+F(Y,Y)]/2
$$
by summing squared differences. At $x=0$ the two representatives may also be chosen with equal phases. If different horizontal phases are used, the free terms are unchanged on this ray and the same Gram inequality follows with the two representatives in the respective feature maps.

Let the ordinary prices be $s_X,s_Y$. Every assignment using one ordinary cost twice and the anchor is allowed in the original problem. Thus both diagonal tuples obey the binary tests. A diagonal lower bound $d$ for normalized costs implies
$$
 F(X,Y)\ge d\big((t+2s_X)^2+(t+2s_Y)^2\big)/2
 \ge d(t+s_X+s_Y)^2 .
$$
Zero-total tuples have zero score by homogeneity.

## Diagonal tuple

Take coordinates $(q,h,\eta)$ with $e_0=\sqrt x\,q+\sqrt{1-x}\,h$ and the ordinary cost
$$
 A=\begin{pmatrix}0&0&0\\0&a&c\\0&\bar c&b\end{pmatrix},
 \qquad s=a+b,\quad t+2s=1,\quad z=|c|^2\le ab .
$$
The [binary cap](../qutrit-six-pure-support/Proof.md) gives $x\le0.637415$. Indeed both prices are positive, since assigning the kernel of a positive cost once and the zero cost twice would contradict nonnegative loss. In that proof the first bound may be non-strict, with the final numerical comparison strict. The checker verifies the final comparison by squaring. Put $g=(V+\alpha)t-\alpha s$ and $f=(V+\alpha)s-\alpha t$. The matrices $gI+A-t[e_0]$ and $fI+t[e_0]-A$ are positive semidefinite by binary assignments. Their leading plane determinants are $d=g(g+a-t)-atx$ and $e=f(f+t-a)-atx$. Their full determinants are
$$
 (g+b)d-(g-tx)z,\qquad (f-b)e-(f+tx)z .
$$
[nets.py](nets.py) uses these tests and additional principal minors.

Use $w=4u/3$, $W=1+w^2$, $x=w^2/W$, $a=p/2$, $b=(1-t-p)/2$ and $z=q_0/16$. The four cube coordinates are $(u,q_0,t,p)$ since $ab\le 1/16$. In the score the contribution at $z=0$ is the [symmetric formula](../qutrit-pure-quadratic-guard/certify.py) at $r=1$. The coefficient of $z$ is given by the function **coupling**. Indeed in each free radial group the last scalar monomial is $|c|^2$ and the off-diagonal horizontal terms vanish. For the vector, traceless matrix and symmetric tensor kernels the features containing $c$ are orthogonal to the other three features in that group. Their squared norms are respectively $z,2z,2z$. The relevant coefficient blocks begin at zero-based indices 135, 199 and 263. The higher scalar kernels have no $c$ dependence. [A numerical cross-check](audit.log) compares this expansion with the generic function.

Multiply the score minus the lower bound by $W^5$ and the necessary tests by $W$. Their separate degrees are bounded by $(10,1,3,3)$. The [rational Bernstein procedure](../qutrit-pure-anchor-rational/Result.md) gives [a tree](precise.json) with 16,680 leaves, checked by [integer arithmetic](verify.log). [upper.py](upper.py) gives a rational tuple with identical ordinary labels, strict binary determinants and score below the upper endpoint. The leading minors and constant assignments suffice to verify all losses. [Exact check](upper.log).

## Replay

Run here with the three adjacent folders qutrit-pure-anchor-rational, qutrit-pure-symmetric-cone and qutrit-pure-quadratic-guard.

~~~sh
python3 -IS verify.py precise.json
python3 -IS upper.py
~~~

**Floating only.** An attempt to transfer the higher symmetric lower bound failed. [The search](min.log) localized the lower minimum. [The fit](precise.log) generated the certificate. Discovery requires NumPy and SciPy. Use a scratch copy.

~~~sh
python minimize.py 9 1738
python fit.py .00338972904 precise 3
export PYTHONPATH=../qutrit-pure-quadratic-envelope:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python audit.py
~~~
