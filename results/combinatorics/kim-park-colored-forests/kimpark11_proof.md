# Signed rooted forests: a complete answer to the ratio question

**Scope.** This is a proof for [Kim–Park, arXiv:2612.15972v1, Question 1.1, p. 1](https://arxiv.org/pdf/2612.15972v1), which quotes Cho–Lee–Masuda–Park, Question 4.5. It concerns the signed case \(m=2\). It uses Kim–Park Theorem 1.2 and a small exact-arithmetic replay. It is not a claim of priority or a Lean verification.

Write \(f_n,t_n\) for the signed forest and tree counts, \(f_0=1,t_0=0\). For \(a=f,t\) put \(D_n(a)=a_{n-1}a_{n+1}-a_n^2\). The result is:

* \(D_n(f)>0\) for every \(n\ge2\).
* \(D_n(t)>0\) for every \(n\ge2\) **except** \(3,5,7\), where the values are \(-2,-21,-21\), respectively.

In particular \(f_n/f_{n-1}\), starting at \(n=2\), is strictly increasing. The tree ratios are **not** increasing: already \(t_3/t_2=3>7/3=t_4/t_3\). The three decreases listed above are the only exceptions. Both families of ratios are bounded above by 4 as established by Kim–Park. The three early decreases are already visible in the counts in [Cho–Lee–Masuda–Park, Table 1](https://arxiv.org/pdf/2106.12788#page=8); the argument below proves that there are no later decreases.

## 1. Explicit analytic setup

Let \(F=\sum_{n\ge0} f_n z^n\) and \(T=\sum_{n\ge1}t_n z^n\). The children at a root give an unordered pair of forests, with empties allowed; a forest is an unordered multiset of trees. Therefore
\[
 T(z)=\frac z2(F(z)^2+F(z^2)),\qquad
 F(z)=\exp\biggl(\sum_{\ell\ge1}\frac{T(z^\ell)}{\ell}\biggr).
\]
Kim–Park Theorem 1.2 gives \(f_j<2t_j<4 f_{j-1}\) for \(j\ge3\) and \(t_j<2 f_{j-1}\) for every \(j\ge1\). Since \(f_1=t_1=1,\ f_2=2\), we may use
\[
 f_j\le4^{j-1}\quad(j\ge1),\qquad t_j\le2\cdot4^{j-2}\quad(j\ge2).
\]
The series are thus analytic on \(|z|<1/4\), and the subsidiary series
\[
 H(z)=\tfrac z2 F(z^2)+\sum_{\ell\ge2}\frac{T(z^\ell)}{\ell}
\]
is analytic on \(|z|<1/2\), by uniform convergence on compact subsets. It has real nonnegative coefficients. Put \(L=zF(z)^2,\ \xi=z\exp(2H(z))\). Near zero
\[
 L e^{-L}=\xi,\qquad
 F=\exp(H+L/2),\qquad T=(L+z F(z^2))/2.                    \tag{1}
\]
The subsidiary \(F(z^2)\) in this formula always uses the original convergent series.

For \(0<r<1/2\), let \(v_r=1/(1-4r^2)\). The coefficient bounds give
\[
 \tfrac r2+\tfrac{r^2}2+\tfrac{5r^3}6\ \le\ H(r)\
 \le\tfrac r2(1+r^2v_r)+\frac{r^2v_r}{2(1-r)},
\qquad
 r H'(r)\le\tfrac r2(1+r^2v_r+2r^2v_r^2)
             +\frac{r^2(1+v_r^2)}{2(1-r)}.
\]
Indeed \(T'(s)\le(1+(1-4s)^{-2})/2\) from the tree coefficient bound, and \(F'(s)\le(1-4s)^{-2}\). The last sum in \(r H'(r)\) is \(\sum_{\ell\ge2}r^\ell T'(r^\ell)\). The lower bound retains the first three coefficients.

Take \(R=3/10\). Then \(H(R)<.30,\ R H'(R)<.46\), and there is a unique positive \(\rho\in(1/4,13/50)\) with \(\xi(\rho)=1/e\), by strict monotonicity and the displayed upper and lower bounds at the two endpoints. The rational checks are provided in the companion Python script.

## 2. One slit, with controlled jump

For \(z=re^{i\theta}\), \(0<r\le R,\ 0<\theta<\pi\), coefficient positivity and \(|\sin(j\theta)|\le j\sin\theta\) imply
\[
 2|\Im H(z)|\le 2rH'(r)\sin\theta <\sin\theta.
\]
It follows that \(\phi=\theta+2\Im H(z)\) belongs to \((0,\pi)\), so \(\xi(z)\) lies in the upper half-plane.

For such \(\xi\), set \(L=s+iv\), where \(s=v\cot(v+\phi)\) and \(0<v<\pi-\phi\). The equation on moduli is
\[
 \log|\xi|=\log\frac{v}{\sin(v+\phi)}-v\cot(v+\phi).
\]
Its right side increases from \(-\infty\) to \(+\infty\), with derivative
\[
 \frac{(1-v\cot(v+\phi))^2}{v}+v>0.
\]
This gives a unique solution with the stated angle and a continuous dependence on \(\xi\). It is holomorphic by the complex inverse function theorem since \(L\ne1\). Also \(s\le v\cot v<1\). Thus
\[
 |L|=|\xi|e^s\le R e^{1+2H(R)}<1.5.
\]
In particular \(L\to0\) as \(\xi\to0\), so this is the branch in (1).

Here are the real boundary details. On approach to a negative real point, \(\phi\to\pi\) forces \(v\to0\), and the real nonpositive solution is unique. At a positive real point, every limit with \(v>0\) must satisfy
\[
 s=v\cot v,\qquad
 \log(e\xi)=J(v):=\log(v/\sin v)+1-v\cot v.
\]
By the same derivative computation with \(\phi=0\), \(J\) increases strictly from 0. Hence for \(0<r<\rho\) the only possible limit is real, and the real solution \(s\le1\) is unique. For \(r>\rho\) no real solution exists and the upper boundary value has \(v>0\) uniquely determined by \(J\). At \(\rho\), \(L\to1\). Boundedness makes the uniqueness-of-limit statements actual convergence. Reflection gives the lower branch; the inverse function theorem identifies both branches across the real interval below the cut. We have continued (1) through \(|z|<R\) slit along \([\rho,R)\), with the indicated limits up to its outer circle, separate at the two sides of \(R\).

On this slit domain both \(A=F,T\) satisfy \(|A|\le3\), since \(|F|\le e^{.30+1/2}<3\) and \(|T|\le(1.5+R(1+R^2v_R))/2<1\). On the upper side of the cut, \(0<v<1.5<\pi/2\) so \(s>0\), and
\[
 \Im F(r+i0)\ge\sin(v/2)\ge v/\pi,\qquad
 \Im T(r+i0)=v/2.
\]
Furthermore
\[
 v^2\ \ge\ J(v)=\log(e\xi(r))\ \ge\ \log(r/\rho)\ \ge\ (r-\rho)/r .
\]
For the first inequality, \(\sin v\ge v(1-v^2/6)\) implies \(\log(v/\sin v)\le (v^2/6)/(1-v^2/6)\le(4/15)v^2\), and \(1-v\cot v\le1-\cos v\le v^2/2\). Thus both functions have positive cut density \(I(r)=\Im A(r+i0)/\pi\), with explicit control from below.

## 3. Determinants from two separated intervals

For \(j\ge1\), Cauchy's formula on the slit disk gives
\[
 a_j=M_j+E_j,\quad
 M_j=\int_\rho^R I(r)r^{-j-1}\,dr,\qquad |E_j|\le3R^{-j},\quad 0<M_j\le3\rho^{-j}.
\]
Indeed the upper edge runs from \(\rho\) to \(R\), so subtraction of the conjugate edge gives the positive sign. The small arc at \(\rho\) vanishes by boundedness; the outer boundary may first be taken at smaller radius and then passed to \(R\). The bound on \(M_j\) follows directly by integration.

The crucial cancellation is exact:
\[
 D_n(M)=\frac12\int_\rho^R\int_\rho^R
 I(r)I(s) r^{-n-2}s^{-n-2}(r-s)^2\,dr\,ds.
\]
Let \(n\ge400\). Restrict to the two rectangles interchanging
\[
 r/\rho\in[1+1/n,1+2/n],\qquad s/\rho\in[1+3/n,1+4/n].
\]
These are inside the cut, the widths are \(\rho/n\), and the separation is at least \(\rho/n\). On each interval \(v\ge1/\sqrt{2n}\) so \(I\ge1/(16\sqrt n)\), using \(\pi^2\sqrt2<16\). Also
\[
 r^{-n-2}s^{-n-2}\ge\rho^{-2n-4}e^{-6(1+2/n)}\ge\rho^{-2n-4}e^{-7}.
\]
The rectangles cancel the factor \(1/2\), hence
\[
 D_n(M)\ge\frac{\rho^{-2n}}{256e^7 n^5}>
 \frac{\rho^{-2n}}{10^6 n^5}.
\]
On the other hand each of \(\rho^j |E_j|\), \(j=n-1,n,n+1\), is at most \(3(13/15)^{n-1}\). Expanding the two products in \(D_n(M+E)\) gives
\[
 |D_n(a)-D_n(M)|\le54\rho^{-2n}(13/15)^{n-1}.
\]
At \(n=400\) one has \(54\cdot10^6 n^5(13/15)^{n-1}<1\), and the ratio of the expression at successive \(n\) is at most \((13/15)(401/400)^5<1\). This proves strict positivity for both sequences for the whole infinite tail.

## 4. Exact finite bridge

Use the companion script with assertions enabled. Integer division is checked at every step. For \(1\le j\le400\) compute
\[
 2t_j=\sum_{i=0}^{j-1}f_i f_{j-1-i}+[j\ {\rm odd}]f_{(j-1)/2},\qquad
 jf_j=\sum_{\ell=1}^j f_{j-\ell}\sum_{d\mid\ell}d\,t_d .
\]
The first identity is coefficient extraction of the tree formula (omit the final term for even \(j\)); the second follows by logarithmic differentiation of the forest formula. Starting at \(f_0=1\), the exact signs for \(2\le n\le399\) are all positive for forests, and all positive except \(3,5,7\) for trees. The companion script also verifies the rational estimates using exponential Taylor sums with positive geometric remainder bounds. Together with the previous section this proves the assertions.
