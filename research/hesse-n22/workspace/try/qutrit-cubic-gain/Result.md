# Global determinant gain and a larger class of mixed witnesses

**Exact computer-assisted results for N22 in dimension three.** Let $\sum_i p_i P_i=I/3$ with $P_i$ pure projectors and $p_i>0$. Take three independent labels, write $G$ for their Gram matrix, $D=\det G$, $U=(\operatorname{tr}\sqrt G)^2$. Write $x,y,z$ for the squared moduli of the pair overlaps, $s=x+y+z-3/4$ and $\nu=\mathbb E x^2-1/6$. Let $v_H=(1+4\cos(\pi/9))/6$, $T=3+6v_H$, $\alpha=(1-v_H)/3$.

* For any number of labels the determinant under volume sampling satisfies
$$
 \boxed{\mathbb E D^2/\mathbb E D\ \ge\ 3/8+1.3239\nu.} \tag{1}
$$
* With at most nine labels the average polar score satisfies
$$
 \boxed{\mathbb E D^2(U-T)\ \ge\ 4.28\nu\,\mathbb E D^2.} \tag{2}
$$
It is strict for $\nu>0$. The old coefficient was [3](../qutrit-volume-coercivity/Result.md). In particular some independent triple attains total polar fidelity at least $T/3+4.28\nu/3$.
* For arbitrary positive costs $A_i=Q_i A_i Q_i$ with $Q_i=I-P_i$, set $s_i=\operatorname{tr}A_i$, $b_i$ the gap between its two plane eigenvalues. For any common reference $s_*>0$ define
$$
 \sigma^2=\sum_i p_i[(s_i/s_*-1)^2+(b_i/s_*)^2].
$$
Put $m=1/(T-2)$, $a=T(T-6)m/3$ and
$$
 R_0=D(U-T)-a(D-3/8)+m s+s^2/25,\qquad R=\mathbb E D R_0\ge0.
$$
With at most nine labels a sufficient condition for the Hesse comparison is
$$
 \boxed{\sigma^2\le\nu/4+2R/5.} \tag{3}
$$
Under (3) the ordinary polar basis, in the sampled order, obeys
$$
 \mathbb E D^2\sum_{\rm slots\ i} \operatorname{tr} A_i(R_i-\alpha I)\le0
$$
where $R_i$ projects onto column $i$. Singular triples have zero weight. Since $\mathbb E D=2/9$, some independent triple wins. The [earlier criterion](../qutrit-polar-conditional-variance/Result.md) was $\sigma^2\le(\nu+R)/9$. Equation (3) allows an RMS deviation of $\sqrt\nu/2$ even if one discards $R$. Unrestricted mixed witnesses remain open.

## A floor for the cubic gain

Use $M=\mathbb E P_i^{\otimes 2}$ on the symmetric square and $N'$ the operator $H\mapsto\sum_i p_iP_i\operatorname{tr}(P_i H)$ restricted to traceless matrices. Set $X=M-I/6$, $Y=N'-I/12$ on those spaces, $c_M=\operatorname{tr}X^3$, $c_N=\operatorname{tr}Y^3$, $B_M=\operatorname{tr}(MX^2)$ and $B_N=\operatorname{tr}(N'Y^2)$. The two centered squared norms are $\nu$. For $\nu>0$ put
$$
 q=\frac{\mathbb E D^2/\mathbb E D-3/8}{\nu}
   =\frac{9(B_M+B_N)}{\nu}
   =9\left(1/4+\frac{c_M+c_N}{\nu}\right).
$$
The [tensor identities](../qutrit-symmetric-cubic/Result.md) give
$$
 c_M+c_N\ge\max\{-\sqrt{3/10}\,\nu^{3/2},
 -\nu^{3/2}/\sqrt 6+(3-\sqrt5)c_M/4\}.
$$
Weighted Cauchy gives $B_M\ge\nu^2$, $B_N\ge3\nu^2/2$. In particular $q\ge22.5\nu$.

For a positive semidefinite spectrum of length $n$, sum $b$, squared sum $C=b^2/n+\nu$, the minimum of the centered cubic on $(k-1)C\le b^2\le kC$ is
$$
 f(b,n,k)=\frac{b^3}{k^2}+\frac{3b d}{k}
 -(k-2)\sqrt{\frac{d^3}{k(k-1)}}-\frac{b^3}{n^2}-\frac{3b\nu}{n},
 \qquad d=C-b^2/k .
$$
Indeed on the positive support either all entries coincide or the two constraints are independent. In the latter case the multipliers give two distinct roots of a quadratic with positive leading coefficient. A repeated smaller root would have a negative constrained second variation on splitting two copies in opposite directions, since the derivative of that quadratic there is negative. Thus there are $k-1$ equal larger entries, one smaller and the rest zero. Solving the two constraints gives the formula, continuous at the endpoints. It is concave in $\nu$ on each indicated interval.

To verify $q\ge Q=1.3239$, use the first tensor bound up to $1/30$ and Cauchy from $Q/22.5$ on. Between them the following lower bounds on $(q/9-1/4)\nu$ are concave on the indicated intervals. Checking the endpoints against $(Q/9-1/4)\nu$ suffices.

| Interval for $\nu$ | Lower bound |
| --- | --- |
| $[1/30,.042933]$ | $-\nu^{3/2}/\sqrt6+(3-\sqrt5) f(1,6,5)/4$ |
| $[.042933,1/18]$ | $f(1,6,5)+f(2/3,8,5)$ |
| $[1/18,Q/22.5]$ | $f(1,6,5)+f(2/3,8,4)$ |

At $\nu=0$ the determinant identity gives equality in (1). In formulas below one can then assign $q=Q$.

## From the gain to polar fidelity

The [overlap calculation](../qutrit-volume-coercivity/Result.md) gives $\mathbb E D s=-\nu$, $\mathbb E D\sum_{\rm pairs}(x-1/4)^2\le\nu(1-4.5\nu)$ and
$$
 \mathbb E D s^2\le\nu(1-4.5\nu)+3\mathbb E a_i^2,\qquad
 a_i=\mathbb E_j x_{ij}^2-1/6.
$$
Here each of the six ordered cross terms conditioned at the common mark is bounded by $a_i^2/2$ by the two-dimensional trace inequality. Now $a_i$ equals both $\langle P_i^{\otimes 2},X\rangle$ and $\langle J_i,YJ_i\rangle$ with $J_i=P_i-I/3$ in Hilbert–Schmidt coordinates. Cauchy and $\|J_i\|^2=2/3$ give
$$
 \mathbb E a_i^2\le\min(B_M,2B_N/3)\le2(B_M+B_N)/5.
$$
Consequently with $u=1-4.5\nu+2q/15$, one has $\mathbb E D s^2\le u\nu$ and
$$
 \Lambda=\mathbb E D^2(U-T)\ge L\nu+R,\qquad
 L=(2/9)(.78985q+4.5\cdot .17364-.18u). \tag{4}
$$
This uses $a>.78985$, $m>.17364$.

There is also a pointwise square
$$
 R_0\ \ge\ 1.175(D-3/8-.15s)^2. \tag{5}
$$
For the verification set $X_0=(U-3)/6$, $y_0=12\sqrt{DU}/(U-3)^2$ for $U>3$. Both belong to $[0,1]$ by the elementary symmetric functions of the three singular values. Specifically their pairwise products have sum $(U-3)/2$ whose square dominates $3\sqrt{DU}$. Then $UD=9X_0^4 y_0^2$ and $s=6X_0^2 y_0-U(U-6)/4$. The formulas extend at $U=3$ with $D=0$. After multiplying (5) by $U^2$, [square.py](square.py) verifies the polynomial on the whole square, using the [integer Bernstein and Hessian test](../qutrit-polar-conditional-variance/Signs.md). The only box using convexity contains the point $U=T,\sqrt{D/U}=(T-6)/8$. Both sides and their gradients vanish there by substitution using $T(T-6)^2=24$.

Jensen under $D/\mathbb E D$ gives $R\ge(2/9)1.175(q+.675)^2\nu^2$. To get (2) it suffices to check
$$
 (9/2)L+1.175(q+.675)^2\nu-4.28(3/8+q\nu)>0 .
$$
It is increasing in $q$ up to and including $\nu=1/6$, the largest possible defect. Substitute $\max(Q,22.5\nu)$. The result is positive affine up to the join and a cubic with positive coefficients in the distance from the join thereafter.

## Mixed costs

We give the precise changes to the [conditional variance argument](../qutrit-polar-conditional-variance/Result.md), retaining its definition of the marked residual $Z_i$ in Section 2. First, the [pointwise variance proof](../qutrit-polar-conditional-variance/Signs.md) admits different coefficients for the pair dispersion and the mean displacement. With $\bar x=(x+y+z)/3$,
$$
 \frac13\sum_{\rm marks}\|Z_i\|^2
 \le .0195\sum_{\rm pairs}(x-\bar x)^2+.027s^2/3+.09R_0.
$$
Indeed use $K=.0195$ and remainder coefficient $.09$ in that proof and add $(.027-.0195)s^2/3$ to the right. After clearing denominators the added term is multiplied by $(1-\zeta g)^4$, with an additional $(2\bar x)^2$ in tests 1 and 2. [split.py](split.py) checks exactly these seven polynomials using the same guards. Taking expectations after multiplication by $D$ gives
$$
 \mathbb E D\|Z_i\|^2\le .0195(1-4.5\nu)\nu+.0025u\nu+.09R.
$$

Second, in Section 1 of the conditional argument the norm budget can be strengthened to
$$
 (5/4)h+4\|m_i\|^2+4\|N_i\|^2\le\nu,\qquad h=4\|H_i\|^2.
$$
Here $m_i,N_i,H_i$ are the marked plane quantities denoted there by $m,N,H$. To see this, the plane-plane block $E$ of $X$ on the symmetric square of the plane has partial trace $-H_i$ since the full partial trace vanishes and the middle block is $2H_i$. The adjoint of the plane partial trace sends $L$ to $P_{\rm sym}(L\otimes I)P_{\rm sym}$ on that square. Applying partial trace again gives $L+(\operatorname{tr}L)I/4$. Thus $\|E\|^2\ge\|\operatorname{tf}H_i\|^2+(\operatorname{tr}H_i)^2/3$. The omitted scalar block adds $(\operatorname{tr}H_i)^2$, so the two together supply at least $h/4$.

Consequently the reference term is at most $.0085\sqrt h+.081(\nu-5h/4)$. For $t=\sqrt\nu$ this is bounded by $td(t)$ where
$$
 d(t)=\begin{cases}.0085&t\le .075,\\ .081t+.00018/t&t>.075.\end{cases}
$$
Complete the square and use the monotonicity of the maximum after division by $t$ on the first interval.

Define $k=(2/9)(.0195(1-4.5\nu)+.0025u)$. The same conditional Cauchy and trace pairing now give the sufficient test
$$
 9\sigma\left(\sqrt{k\nu+.02 R}+t d(t)\right)\le L\nu+R. \tag{6}
$$
For (3) and $\nu>0$ put $y=R/\nu$. By AM–GM and $\sqrt{1/4+.4y}\le1/2+.4y$, it is sufficient that
$$
 L\ge4.5(h_0/4+k/h_0+d(t)),\qquad
 1\ge4.5(.4h_0+.02/h_0+.8d(t)).
$$
The first difference is increasing in $q$, so use $q=Q$. Choose $h_0=.13,.137,.147,.16$ successively with breaks at $t=.225,.28,.35$. [constants.py](constants.py) verifies the affine or cubic signs in $t$ and the endpoint bounds for $d$. At $\nu=0$ the condition follows directly from $9\sqrt{.4\cdot .02}<1$.

## Replay

From this directory run

~~~sh
sh replay.sh
~~~

This rechecks the tensor identities, the new pointwise square, the seven split-variance tests and the scalar estimates. Only standard Python 3 is needed. See [proof.log](proof.log). The single-coefficient attempt with $K=.022$, remainder coefficient $.17$ leaves test 0 unresolved at depth 48. This failed certification is included for comparison in [probe.022-.17.log](probe.022-.17.log), reproducible via the following command which exits nonzero.

~~~sh
python3 -IS ../qutrit-polar-conditional-variance/verify.py .022 .17
~~~
