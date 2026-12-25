# A uniform Fourier bound for the middle range

This is the principal new step for [Conjectures 4 and 5 of Ballantine, Beck and Merca](https://arxiv.org/abs/2408.13346). Let \(E(n,j)=\sum_{\lambda\vdash n}e_j(\lambda)\). The argument proves
\[
  \frac{E(n-1,j)E(n+1,j)}{E(n,j)^2}
       <\frac{(n-1)p(n-1)(n+1)p(n+1)}{n^2p(n)^2}                 \tag{1}
\]
for **all** \(n\ge8000,\ 16\le j\le n/5\). No asymptotic threshold in \(j\) is implicit. The proof uses two interval computations on compact sets, [cycles.cpp](cycles.cpp) and [margin.cpp](margin.cpp). The argument for the first is in [cycles.md](cycles.md). The second only compares explicit real functions of two variables.

## 1. Generating functions and the target curvature

Put \(A=\pi^2/6\), \(P(t)=\prod_{k\ge1}(1-e^{-kt})^{-1}\), \(x_k=k/(e^{kt}-1)\) and \(p_r(t)=\sum_k x_k^r\) (the subscript distinguishes this power sum from the partition number). For \(t>0\),
\[
 \sum_n E(n,j)e^{-nt}=P(t)h_j(t),\qquad h_j=[y^j]\prod_k(1-yx_k)^{-1}.
\]
Indeed each occurrence of a part \(k\) has weight \(1+ky\), so the bivariate product is \(\prod_k(1-(1+ky)e^{-kt})^{-1}\). Define an integer-valued variable \(N\) proportional in law to the summands in the first display of this paragraph. Choose \(t\) by \(\mathbb E N=n\). The mean decreases strictly with derivative \(-\operatorname{Var}N\), tends to infinity at zero and to \(j<n\) at infinity.

Let \(f(\theta)=\mathbb E e^{i\theta(N-n)}\). Fourier inversion gives
\[
 2-\frac{\Pr(N=n-1)+\Pr(N=n+1)}{\Pr(N=n)}
       =\frac{\int_0^\pi 4\sin^2(\theta/2)\Re f(\theta)d\theta}
                   {\int_0^\pi\Re f(\theta)d\theta}.
\]
The denominator is positive. If this ratio exceeds \(2(1-\sqrt{Q})\), where \(Q\) is the right side of (1), the arithmetic-geometric mean inequality gives (1) since the exponential tilts cancel in the product.

The argument uses the following upper bound on the target:
\[
                 2(1-\sqrt Q)\le n^{-3/2}(\sqrt A/2+2/n)
                      \qquad(n\ge8000).                          \tag{2}
\]
Here are details. In Rademacher's convergent series for \(p(k)\) (Andrews, *The Theory of Partitions*, Theorem 5.1), set \(C=2\sqrt A,\ x=k-1/24\). The leading positive exponential is
\[
     p_0(k)=\frac{C e^{C\sqrt x}}{4\pi\sqrt2 x}
                   (1-1/(C\sqrt x)).
\]
The remaining terms with index \(m\ge2\) in the series have total absolute value at most
\(C^3\cosh(C\sqrt x/2)\sum_{m\ge2}m^{-3/2}/(6\pi\sqrt2)\), using \(|A_m(k)|\le m\) for the exponential sum and \(z\cosh z-\sinh z\le z^3\cosh z/3\) for \(z\ge0\). Including the decaying exponential at \(m=1\) gives \(|p(k)-p_0(k)|\le3 e^{C\sqrt x/2}\). In particular \(|\log p(k)-\log p_0(k)|<10^{-20} k^{-5/2}\) for \(k\ge7999\), by the bound at 7999 and monotonicity of \(k^{7/2}e^{-C\sqrt x/2}\). The negative second derivative of \(\log(k p_0(k))\) is bounded above by
\[
  \frac C{4x^{3/2}}+\frac1{2x^2(C\sqrt x-1)}
              +\frac C{4x^{3/2}(C\sqrt x-1)^2}.
\]
The term from \(\log(k/x)\) was nonpositive. For \(n-1\le k\le n+1\) this is at most \((C/4+1.5/n)n^{-3/2}\), using \(x\ge n-25/24\). Integrating with the unit triangular kernel and using \(2(1-e^{a/2})\le-a\) with \(a=\log Q\) proves (2).

## 2. Condition on permutation cycle counts

Expand \(h_j=[y^j]\exp(\sum_{r\ge1}p_r y^r/r)\). On integer vectors \(c_r\ge0\) with \(\sum r c_r=j\) use probabilities proportional to \(\prod_r(p_r/r)^{c_r}/c_r!\). This is the permutation cycle representation. It gives the conditional form of the centered characteristic function,
\[
 f(\theta)=\mathbb E_c F_c,\qquad
 F_c=e^{-in\theta}\frac{P(t-i\theta)}{P(t)}G^j\prod_r\Psi_r(\theta/t)^{c_r},       \tag{3}
\]
where \(G=x_1(t-i\theta)/x_1(t)\) and \(G^r\Psi_r=p_r(t-i\theta)/p_r(t)\). This conditioning keeps the formula useful even when many marks occupy the same small part.

Let \(L=\sum c_r,\ b=tj,\ l=t\mathbb E L\). Then \(0\le l\le b\). For any integer \(R\ge2\),
\[
 l\le b/R+\sum_{1\le r<R}\frac{1-r/R}{r}B_r,\qquad
 B_1=A e^{.54t},\quad B_r=2/r+t\ \ (r>1),                         \tag{4}
\]
when \(t\le.30\). Indeed \(\mathbb E c_r=p_r h_{j-r}/(r h_j)\le p_r/(r x_1^r)\), by adding \(r\) copies of 1 in the complete homogeneous polynomial. For \(r>1\), \(x_k/x_1\le e^{-(k-1)t/2}\) gives the bound by a geometric series. For \(r=1\), integrate the decreasing \(g(u)=u/(e^u-1)\) to obtain \(t\sum g(kt)\le A\), and use \(1/g(t)\le e^{t/2+t^2/24}\le e^{.54t}\) by the product for the hyperbolic sine. Finally \(L\le j/R+\sum_{r<R}(1-r/R)c_r\).

The sequence \(h_m\) is log-concave in \(m\). It is a convolution of geometric sequences, followed by a coefficientwise limit. For completeness, a nonnegative sequence without internal zeros is log-concave exactly when its triangular Toeplitz matrix has nonnegative order-two minors. Products preserve this by Cauchy–Binet. The factorial moments of the cycle counts are obtained by lowering the indices in the sum, e.g.
\[
 \mathbb E c_r(c_r-1)=(p_r/r)^2 h_{j-2r}/h_j,\quad
 \mathbb E c_r c_s=(p_r/r)(p_s/s)h_{j-r-s}/h_j\quad(r\ne s),
\]
with negative indices interpreted as zero. Consequently \(\operatorname{Var}(c_r)\le\mathbb E c_r\) and different counts have nonpositive covariance. In particular for \(-a\le d_r\le a'\) with \(a,a'\ge0\),
\[
      {\rm SD}\left(\sum c_r d_r\right)\le(a+a')\sqrt{\mathbb E L}.       \tag{5}
\]
Split the coefficients into positive and negative parts and use the triangle inequality for centered variables.

## 3. Mean and the scale of the saddle

For clarity, the standard Dedekind eta transformation used below is
\[
 P(z)=\sqrt{z/(2\pi)}\exp(A/z-z/24)\, P(4\pi^2/z),\qquad\Re z>0 .
\]
It gives \(A-.51t\le -t^2(\log P)'(t)\le A\) for \(0<t\le.30\). For the lower bound the extra negative contribution is \(4\pi^2\sum k/(e^{4\pi^2 k/t}-1)<.01t\), and the upper bound follows by the same decreasing integral as above. The mean obtained by differentiating (3), together with (C) in [cycles.md](cycles.md), gives
\[
 A-.51t+b+.99l\ \le\ t^2\mathbb E N\ \le A+1.16 b+1.04l           \tag{6}
\]
for \(t\le.30\), since \(w_1=t/(1-e^{-t})\le1.16\). At \(t=.30\), using (4) with \(R=5\) gives \(l\le b/5+3\), so the upper mean is at most \(54+4.56j<n\) in the claimed range. The saddle therefore satisfies \(t<.30\).

Define
\[
 \begin{split}
 v&=2A+b,\quad \sigma=v+1.02l,\quad
 T=\min\{.30,b/16,\sqrt{(A+1.16b+1.04l)/8000}\},\\
 M&= A+b+.99l-.51T,\qquad h=T/\sigma,\qquad
 \rho=(\sqrt A/2+2T^2/M)\sigma/M^{3/2}.
 \end{split}                                                     \tag{7}
\]
In particular \(t\le T,\ t^2 n\ge M\). In (4) one may replace \(t\) on the right by \(T\). By (2), after scaling by \(\sigma/t^3\) it suffices to beat the target \(\rho\). Set
\[
 u=\theta/t,\quad x=\sqrt{\sigma/t}\,u,\quad
       g_0(x)=4(\sigma/t^3)\sin^2(\theta/2).
\]
The argument requires \(\int (g_0(x)-\rho)\Re f(\theta)\,dx>0\) over \(0\le\theta\le\pi\). It follows that \(0\le x^2-g_0(x)\le T^2 h x^4/12\).

## 4. Major arc

Take \(0\le u\le1/4\). For the partition factor in (3),
\[
 -Au^2/t\le \log|P(t-i\theta)/P(t)|
       \le -Au^2/(t(1+u^2))+.251u^2 .
\]
The phase differs from its linear term by at most \((A/t+.17)u^3\). Indeed the main terms of its logarithm are \(\frac12\log(1-iu)+(A/t)((1-iu)^{-1}-1)+itu/24\). The eta correction \(\log P(4\pi^2/(t(1-iu)))\) on the complex circle \(|u|=.70\) has modulus below \(10^{-31}\), since \(\Re (1-iu)^{-1}\ge1/1.70\). Cauchy's estimate bounds the even real and odd imaginary errors separately. The same upper modulus inequality holds on \(1/4\le u\le2\) since the real correction there has modulus below \(10^{-10}\).

For the common geometric factor,
\[
 |G|^{-2}=1+\frac{\sin^2(tu/2)}{\sinh^2(t/2)},\qquad
 -u^2/2\le\log|G|\le -(1-.1t^2-u^2)u^2/2 .
\]
For \(u\le3/8\) the fraction is at least \((1-.1t^2)u^2\), using \(\sin z/z\ge1-z^2/6\) and \(\sinh z/z\le e^{z^2/6}\). Apply \(\log(1+x)\ge x-x^2/2\). The phase error after the linear term is at most \(.34u^3\) by expanding \(-\log(1-e^{-t+i\theta})\) and bounding \(t^3\sum m^2e^{-mt}\le 2\). For the latter, the sum equals \(\cosh(t/2)/(4\sinh^3(t/2))\). The inequality \(\sinh^3 y\ge y^3\cosh y\) follows by differentiating \(3\log(\sinh y/y)-\log\cosh y\), or by its power series for the difference.

Write \(F_c=\exp(B_c+iH_c)\) with phases followed from zero and let \(\bar B=\mathbb E B_c\). Define
\[
 \begin{split}
 w_0&=(v-.51T-.1T^2 b-.005 b)/\sigma,\qquad
 w=w_0+.919(l-bT)_+/\sigma,\\
 w_b&=w_0-v/(16\sigma),\qquad w_c=w-v/(16\sigma),\\
 a&=1.015^2 l/\sigma,\qquad z=h((A+.17T+.34b+.39l)/\sigma)^2,\quad
 s=.513\sqrt{lT}/\sigma .
 \end{split}                                                       \tag{8}
\]
The preceding estimates and (C) imply
\[
 \begin{split}
 -x^2/2 \le \bar B&\le -(w-(v/\sigma)u^2)x^2/2,\\
 B_c&\le -(w_0-(v/\sigma)u^2)x^2/2,\\
 {\rm SD}(B_c)&\le s x^2,\qquad \mathbb E H_c^2\le a x^2+z x^6 .
 \end{split}                                                       \tag{9}
\]
For the improved upper bound on the mean log modulus, at most \(b\) cycles can have \(rt>1\), since \(\sum r c_r=j\). For the standard deviations, use (5) with the ranges of the residual log modulus and phase. The expected linear phase vanishes exactly by the choice of \(t\), so the bound for the mean phase uses only the cubic errors. These observations avoid any Gaussian assumption for the cycle-count distribution.

Let \(U\) denote the exponential of the pointwise upper bound on \(B_c\) in (9). The exponential function on that range is \(U\)-Lipschitz. Hence
\[
 e^{\bar B}(1-\mathbb E H_c^2/2)-Usx^2
       \le\Re f(\theta)\le e^{\bar B}+Usx^2 .
\]
Use the lower inequality when \(x^2\ge\rho\) and the upper one otherwise. For the main term \((x^2-\rho)e^{\bar B}\) one can replace the exponential by \(e^{-x^2/2}\) except for a loss where \(x^2<\rho\). **On that interval use the bound with \(w_c\)**, so the loss is at most \((1-w_c)\rho^{5/2}/15\) by integrating \((\rho-x^2)x^2/2\). A sharper version used below instead keeps the small quartic contribution, giving
\[
           (1-w)\rho^{5/2}/15 + (hv/\sigma)\rho^{7/2}/35 .         \tag{10}
\]
Indeed \(e^{\bar B}-e^{-x^2/2}\le ((1-w)x^2+(hv/\sigma)x^4)/2\) by (9) and the fact that both exponents are nonpositive.

For the other losses write
\[
 \begin{split}
 C_k(W)&=\sqrt{\pi/2}(2k-1)!!\,W^{-k-1/2},\\
 D_k(W)&=C_{k+1}(W)-\rho C_k(W)
                 +2\rho^{k+3/2}/((2k+1)(2k+3)),\\
 J_k(W,W')&=D_k(W)+(hv/(2\sigma))D_{k+2}(W'),\\
 R(W,X)&= e^{-WX^2/2}(X/W+1/(XW^2)),\qquad X_0=1/(4\sqrt h).
 \end{split}                                                       \tag{11}
\]
Here \(C_k\) is the half-line Gaussian moment of degree \(2k\), and \(D_k\) bounds the same moment multiplied by \((x^2-\rho)_+\), since on the subtracted interval the exponential is at most one. For the absolute value instead, add the last term of \(D_k\) once more. In applying this observation to \(U\) below, take care to include that term in **both** moments of \(J_k\). The estimate for \(J_k\) uses
\[
 e^{-(W-(v/\sigma)u^2)x^2/2}
 \le e^{-Wx^2/2}+(hv/(2\sigma))x^4 e^{-W'x^2/2},\qquad W'=W-v/(16\sigma).
\]
Finally \(\int_X^\infty x^2 e^{-Wx^2/2}\,dx\le R(W,X)\) by integration by parts. The major arc ends at \(x\ge X_0\).

It follows that the major arc contributes at least \(\sqrt{\pi/2}(1-\rho)-L_1-\dots-L_5\), with
\[
 \begin{split}
 L_1&=(1-w)\rho^{5/2}/15+(hv/\sigma)\rho^{7/2}/35,\\
 L_2&=(a J_1(w,w_c)+z J_3(w,w_c))/2,\\
 L_3&=s\left[J_1(w_0,w_b)+2\rho^{5/2}/15+
                          (hv/(2\sigma))2\rho^{9/2}/63\right],\\
 L_4&=T^2h C_2(w_b)/12,\qquad L_5=R(1,X_0).
 \end{split}                                                       \tag{12}
\]
Here \(L_2\) accounts for phase errors, \(L_3\) for variation of log modulus, \(L_4\) for replacing \(g_0\) by \(x^2\), and \(L_5\) for completing the main Gaussian integral.

## 5. The rest of the integral

In the remaining region \(|g_0-\rho|\le x^2\), since \(X_0>2,\ \rho<1.01\) as checked below. For \(1/4\le u\le3/8\), the partition factor is at most \(\exp(-1.35u^2/t)\). The geometric bound gives \(\log|G|\le-.46u^2\), since \(\log(1+.991u^2)/(2u^2)>.46\). The extra modulus estimate in [cycles.md](cycles.md) therefore bounds the entire mark factor in (3) by \(\exp(-.405j u^2)\), using \(L\le j\). The absolute integral on this arc is at most
\[
                        L_6=R((2.70+.81b)/\sigma,X_0).
\]

For larger \(u\) the argument uses an elementary comparison. In the average defining a single \(p_r(t-i\theta)/p_r(t)\) let \(k\) have probabilities proportional to \(x_k^r\). Then
\[
 \left|p_r(t-i\theta)/p_r(t)\right|\le \mathbb E H_k^r,\qquad
 H_k=\left(1+\sin^2(k\theta/2)/\sinh^2(kt/2)\right)^{-1/2}.
\]
Shifting the entire sum of weights by \(m\) positions shows that
\(\Pr(k>m)\le e^{-mrt/2}\). If \(H_k\le e^{-a}\) for \(kt\le q\), then with \(c=(q-.30)/2\)
\[
 \log\mathbb E H_k^r\le -ar+\log(1+e^{-cr}(e^{ar}-1))
                         \le-ar(1-e^{-(c-a)r}).
\]
For \(0\le u\le1,\ kt\le2\), the ratio \(|\sin(k\theta/2)|/\sinh(kt/2)\) is at least \(u\sin(1)/\sinh(1)\). Take \(a=.20u^2,\ c=.85\), giving a bound \(-.09r u^2\). For \(1\le u\le2,\ kt\le1.5\) the ratio is at least \(\sin(.75)/\sinh(.75)\), so \(a=.25,\ c=.60\) give \(-.07r\).

For the partition factor on the intervals \([3/8,1/2],[1/2,3/4],[3/4,1]\), the upper bounds \(-C u^2/t\) on the log modulus hold respectively with \(C=1.23,.97,.73\), by §4. On \([1,2]\) use \(-A/(2t)+(\log 5)/4+10^{-10}\le-.69/t\). Thus the next two losses are bounded by
\[
 \begin{split}
 L_7&=\sum_{(q,C)=(3/8,1.23),(1/2,.97),(3/4,.73)}
             R((2C+.18b)/\sigma,q/\sqrt h),\\
 L_8&=(8/3)h^{-3/2}\exp(-(.69+.07b)/T).
 \end{split}
\]

Finally, in \(\log P\) keep only the first term of each series \(-\log(1-e^{-kt})\) when bounding the damping, since all other terms give nonnegative damping. This gives
\[
 \log|P(t-i\theta)/P(t)|\le-\sum_{k\ge1}e^{-kt}(1-\cos k\theta)
       =-\tfrac12\coth(t/2)(1-H_1^2)\le-(1-H_1^2)/t .
\]
In each \(p_r\) keep only the \(k=1\) improvement over the trivial bound, using \(\Pr(k>1)\le e^{-rt/2}\). This yields
\[
 \log\mathbb E H_k^r\le -rt/2+\log(1+(e^{rt/2}-1)H_1^r)
           \le -rt(1-(H_1 e^{t/2})^r)/2 .
\]
If \(u\ge q\) and \(\theta\le\pi\), the ratio \(\sin(\theta/2)/\sinh(t/2)\) is at least \(\sin(.15q)/\sinh(.15)\) for \(2\le q\le10\). Consequently \(|F_c|\le\exp(-C/t-D b)\) with the following safe values.

| \(q\) | \(C\) | \(D\) |
|---:|---:|---:|
| 2 | .77 | .21 |
| 3 | .88 | .29 |
| 6 | .96 | .37 |
| 10 | .97 | .40 |

They follow by substitution into \(1-H_1^2,\ (1-H_1 e^{.15})/2\), respectively. In all four cases \(H_1e^{.15}<1\). This gives
\[
 \begin{split}
 L_9&=\sum_{(q,C,D)=(3,.77,.21),(6,.88,.29),(10,.96,.37)}
              \frac{q^3}{3h^{3/2}}\exp(-C/T-D b),\\
 L_{10}&=\frac{\pi^3}3(\sigma/T_1^3)^{3/2}\exp(-.97/T_1-.40 b),
           \qquad T_1=\min(T,.97/4.5).
 \end{split}
\]
In \(L_9\), \(q\) is the upper endpoint of each interval. For \(L_8,L_9\) replacing \(t\) by \(T\) uses that \(y^{-3/2}e^{-C/y}\) increases for \(0<y\le .30,\ C\ge.69\). In \(L_{10}\) the exponent of \(y\) is \(-9/2\), hence the indicated cap.

## 6. Verifying the numerical inequalities for all parameters

It remains to show
\[
              \sqrt{\pi/2}(1-\rho)>L_1+\cdots+L_{10}.                \tag{13}
\]
Only \(b>0,0\le l\le b\) subject to (4) with \(t\) replaced by \(T\) occur. The formulas use just \(b,l\), without access to the actual saddle point.

**Middle.** On \(1/32\le b\le512\), [margin.cpp](margin.cpp) starts with each dyadic \(b\)-interval and \(l/b\in[0,1]\). On each rectangle it either excludes the rectangle by (4) for \(R\le20\), verifies \(w_b,w_c>.10,\ X_0>2,\ \rho\le1.01\) and strict (13) by outward interval evaluation, or splits one variable and requires both closed children. If a box cannot be certified by depth 40 the program aborts. The [run](margin.log) completed at maximum depth 17. The smaller of the two endpoints used in the displayed margin is rounded down internally. The decimal log is diagnostic. The Boolean interval comparison is the test.

**Small \(b\).** Here \(0<b\le1/32\), \(0\le l\le b\). Put \(y=b+l\), so \(T\le b/16,\ h\le .01901 b,\ M\ge A+.968y\). From (7),
\[
 \rho\le (1+1.02 y/(2A))(1+.008b^2)(1+.968y/A)^{-3/2}
 \le (1+.311y)/(1+.882y)\le1-.54 y .
\]
Hence the left side of (13) is at least \(.676(b+l)\). By (8) one has \(1-w\le.322b,\ w\ge w_0\ge.989,\ w_b,w_c\ge.926,\ a\le.314l,\ z\le.079T,\ s\le.040b\). The full moments in (11) also bound the costs of both \((x^2-\rho)_+\) and \(|x^2-\rho|\), the latter with the small added integral where \(x^2<\rho\). More explicitly, \(D_k(W)\le C_{k+1}(W)\) here, and this still holds if the last summand of \(D_k\) is doubled, since \(W\le1,\ \rho\le1,\ k\ge1\). Thus the cost factors with \(k=1,3\) in (12), including the extras for \(L_3\), are less than 3.93 and 145 respectively by
\(C_{k+1}(.989)+.00030 C_{k+3}(.926)\). Consequently
\[
 L_1<.023 b,\quad L_2<.618l+.359b,\quad L_3<.158b,\quad L_4<.001 b.
\]
Also \(L_5+\cdots+L_{10}<.001b\). For explicit bounds, in the five \(R\) terms use \(W\ge .40,\ X\ge .25/\sqrt{.01901 b}\). Their sum divided by \(b\) is bounded by the value at \(b=1/32\) of \(5R(.40,.25/\sqrt{.01901b})/b\), below \(10^{-5}\). This uses monotonicity of \(b^{-p}e^{-c/b}\) for \(b<c/p\). In \(L_8,L_9,L_{10}\) use \(\sigma\le3.36,\ T\le b/16\) with the same monotonicity, giving a combined bound below \(10^{-10}b\). These inequalities prove (13).

**Large \(b\).** For \(b\ge512\), (4) at \(R=20\) gives \(l\le b/20+4<.08b\). Thus \(\sigma\le1.09b,\ M\ge b,\ h<.00060,\ \rho<.04\), and (8) gives \(w\ge w_0\ge.89,\ w_b,w_c\ge.82,\ a<.083,\ z<.00010,\ s<.004\). Equations (11)–(12), using full moments as in the small case, give \(L_1+\cdots+L_5<.4\). For instance the two cost factors are bounded by \(C_{k+1}(.89)+.00030 C_{k+3}(.82)<5.3,247\) for \(k=1,3\), respectively. In \(L_6\) use \(W>.74,\ X>.25/\sqrt{.00060}\), and in \(L_7\) use \(W>.16,\ X>.375/\sqrt{.00060}\), for a combined bound below .001. The final three losses sum to less than .001 by using \(\sigma\le1.09b,\ T\le.30,\ T_1\le.97/4.5\) and the decreasing functions \(b^{3/2}e^{-c b}\) for \(b\ge512,\ c\ge .21\). This proves (13) also at this end. All ranges have \(X_0>2\).

## Reproduction

Run the [one-cycle certificate](cycles.md) first. Then, on the same host,

~~~sh
c++ -std=c++17 -O3 -ffp-model=strict -I/opt/homebrew/include -L/opt/homebrew/lib margin.cpp -lmpfr -lgmp -o /tmp/bc_margin
/tmp/bc_margin
~~~

Compare [margin.log](margin.log). Both programs use [interval.hpp](interval.hpp) with the compilation and rounding assumptions recorded in [cycles.md](cycles.md). The recurrence of the distribution of \(N\) is used only through the analytic generating functions and moment identities. No step extrapolates an observed sign from integer samples.
