# Uniform coefficient inequalities for locally colored rooted forests

**Scope.** This is a proof of Conjecture 4.2 as printed on p. 16 of Kim–Park, [arXiv:2612.15972v1](https://arxiv.org/pdf/2612.15972v1). It is an analytic argument with a finite exact-arithmetic remainder, not an injection, not a Lean verification and not a claim of priority. The proof applies to every finite integer \(m\ge3\). All decimal inequalities in the proof are one-sided bounds at rational numbers. Two companion scripts, `kimpark42_bounds.py` and `kimpark42_bridge.py`, check the arithmetic.

## 1. Generating functions and plan

Fix \(m\ge3\). Let \(F=\sum_{k\ge0} f_k x^k\) count forests, including the empty one; let \(T=\sum_{n\ge1} t_n x^n\) count trees, with the superscript \(m\) suppressed. A forest is a multiset of trees; a tree consists of a root and an unordered collection of at most \(m\) nonempty child forests (pad with empty forests to exactly \(m\)). This is the local color permutation convention in the paper. In particular both counts are coefficientwise monotone in \(m\), with the unrestricted generating functions as upper bounds.

Use
\[
 A_j(y,x)=[z^j]\exp\left(yz+\sum_{i\ge2} F(x^i)z^i/i\right),
 \qquad B(x)=\sum_{i\ge2} T(x^i)/i .
\]
Here all subsidiary functions use the same fixed \(m\), even for \(j<m\). The multiset formula gives
\[
 A(x):=T(x)/x=A_m(F(x),x),\qquad
 F(x)=\exp(T(x)+B(x)).
\]
For \(w=\log F\) near zero this becomes
\[
 w=\Phi(x,w):=xA_m(e^w,x)+B(x).
\]
The desired two series are \(A-2F\) (positive coefficients for \(k\ge11\)) and \(3F-A\) (positive for \(k\ge0\)); \(k=n-1\).

We will find a disk of radius \(R=1/4\), cut along the positive axis from \(\rho\) to \(R\), on which the relevant solution satisfies
\[
 .23<\rho<.243,\quad |w|<.76,\quad \Re w<\log 2.
\]
For real \(x\) on the cut the equality \(A=(w-B)/x\) controls the imaginary part exactly. The two jumps are positive and dominate the outer contour simultaneously and uniformly. This yields the result from \(k=640\) on. For smaller indices the monotonic bounds need only four individual values of \(m\) and one bracket for the rest.

## 2. Uniform estimates

All counts \(t_j,f_j\) for \(j\ge1\), including the unrestricted versions, are at most \(8^j\). In fact a plane forest with an auxiliary root is a plane rooted tree with \(j\) edges, counted by the \(j\)-th Catalan number, at most \(4^j\). At each original parent, cuts among its ordered children divide them into the color groups, with at most \(2^j\) choices overall. This maps onto all forest types: order the groups and their children arbitrarily. Thus the subsidiary series are analytic for \(|x|<1/\sqrt8\), larger than \(R\), and \(\Phi\) is entire in its second argument. The formal solution at the origin agrees with the analytic implicit solution there.

Put
\[
 C(x)=\sum_{i\ge2}(F(x^i)-1)/i,\quad
 D(x)=xB'(x),\quad E(x)=xC'(x).
\]
Uniform bounds at \(R\) are
\[
 B<.041,\qquad C<.043,\qquad D<.095,\qquad E<.105.                    \tag{1}
\]
For reproducibility: compute the unrestricted functions through degree \(32\) by §7. For a series \(H=T,F-1\) with coefficients \(h_j\), keep just \(2\le i\le32,\ 1\le j\le32\) in \(\sum h_jR^{ij}/i\) or \(\sum jh_jR^{ij}\). In all four cases an upper bound on the discarded part is
\[
 \frac1{1-R}\left[
 \frac{b^{33}(33-32b)}{(1-b)^2}+\frac{d}{(1-d)^2}\right]<10^{-7},
 \qquad b=8R^2,\quad d=8R^{33}.
\]
This follows by summing in \(i\) first and using \(jh_j\le j8^j\) for both types of sum.

Define \(P_j(y)=\sum_{\ell=0}^j(y-1)^\ell/\ell!\). The identity
\[
 A_m(y,x)=[z^m]\frac{\exp((y-1)z)}{1-z}
           \exp\left(\sum_{i\ge2}(F(x^i)-1)z^i/i\right)
\]
shows \(A_m(y,0)=P_m(y)\). For \(0\le y\le1\) one has \(0\le P_j(y)\le1\); for \(y\ge1\), \(P_j(y)\le e^{y-1}\). Hence at real \(r\le R,\ r\ge0\),
\[
 A_j(y,r)\le L(y)e^{C(r)},\qquad L(y)=\exp(\max(y-1,0)).
\]
Each \(A_j\) has nonnegative coefficients in \(y,x\), and \(\partial_y A_j=A_{j-1}\) for \(j\ge1\).

For real \(u\), write \(\Phi(x,u)=\sum_{k\ge1}q_k(e^u)x^k\) with nonnegative coefficients in the polynomials \(q_k\). The \(k=1\) polynomial is \(P_m\). At \(R\), for \(0\le y\le2\), the preceding product and its derivative give
\[
 \sum_{k\ge2} k q_k(y)R^k
 \le D(R)+R L(y)\big(e^{C(R)}(1+E(R))-1\big)<.201.             \tag{2}
\]
Indeed the terms with positive subsidiary \(x\)-degree are bounded coefficientwise by \(L(y)(e^{C(x)}-1)\); differentiating the additional factor \(x\) gives (2).

For \(s=\log 2\) one obtains, whenever \(|x|\le R,\ \Re w\le s\),
\[
 |\Phi(x,w)|\le\Phi(R,s)\le R e^{1+.043}+.041<.751,\qquad
 \Phi(R,s)-s<.058.                                            \tag{3}
\]
Also \(\Phi(.23,s)<s\), by \(B(.23)\le(.23/R)^2 B(R)\) and the same inequality for \(C\). These are power series starting in degree two.

## 3. Locating the positive characteristic point

For real \(r>0,\ r\le R\), the function \(H_r(u)=\Phi(r,u)-u\) is strictly convex in \(u\) and strictly increasing in \(r\). At \(r=.23\) its minimum on \([0,s]\) is negative by (3). At \(r=.243\) it is positive. Here is an explicit bound for the latter assertion. With \(b=.243\), put
\[
 h_2=1+b^2+2b^4+5b^6,\quad h_3=1+b^3+2b^6,\quad
 h_B=\sum_{i=2}^6 (b^i+b^{2i}+3b^{3i})/i .
\]
For \(u\ge0\) the product formula shows \(A_m(e^u,b)\ge A_3(e^u,b)\), since every \(P_j(e^u)\) is nondecreasing in \(j\) and the remaining factor has nonnegative coefficients. The initial coefficients in §7 now give
\[
 H_b(u)\ \ge\ h(u):=\frac{b}{6}(e^{3u}+3e^u h_2+2h_3)+h_B-u.
\]
At \(u_0=.612\), \(h(u_0)>.0007,\ |h'(u_0)|<.002\), and \(h''(u)\ge b(3+h_2)/2>.48\) for \(u\ge0\). Thus \(h(u)\ge h(u_0)-.002^2/.96>0\).

There is consequently a unique \(\rho\in(.23,.243)\) where the minimum of \(H_\rho\) on \([0,s]\) is zero. It is attained in the interior: \(H_\rho(0)>0\) and
\(\Phi_w(\rho,s)\ge2\rho P_{m-1}(2)\ge5\rho>1\).
For \(0<r<\rho\) the first real zero is in \((0,s)\) with negative derivative of \(H_r\), and continues the implicit branch from zero. For \(\rho<r\le R\) there are no real zeros in \([-.76,s]\), because \(H_r(u)>0\) also when \(u<0\).

For \(-R\le x<0\) the branch likewise continues along the real axis. At \(x=-r\), \(\Phi(-r,0)<0\) by the linear term \(-r\) and (2) (the tail is at most \((r/R)\cdot .201<r\)). At \(u=-.76\), \(\Phi(-r,u)-u>0\) by (3). For \(u\le0\), \(|\Phi_w(-r,u)|\le R e^{.043}<1\). Thus there is one real zero between these bounds, with nonsingular implicit derivative.

## 4. Continuation in the upper half-disk

Fix \(x=r e^{i\theta}\), where \(0<r\le R\), \(0<\theta<\pi\). In the \(w\)-plane consider the domain
\[
 \Omega=\{w=u+iv:\ u<s,\ v>0,\ |w|<.76\}.
\]
We show there is no zero of \(w-\Phi(x,w)\) on its boundary. The circular arc is excluded by (3).

**Bottom edge.** For \(-.76\le u\le s\), \(y=e^u>.46\). The inequality \(|\sin(k\theta)|\le k\sin\theta\) and (2) imply
\[
 \Im\Phi(x,u)\ \ge\
 r\sin\theta\left(P_m(y)-\frac{.095}{R}
 -L(y)\big(e^{.043}(1+.105)-1\big)\right)>0 .
\]
Indeed \(P_m(y)\ge P_3(.46)\) for \(.46\le y\le1\) by the alternating series and monotonicity in \(y\). For \(1\le y\le2\) use \(P_m(y)\ge1\) and \(L(y)\le e\).

**Right edge.** Suppose \(w=s+iv\) were a zero, \(0\le v\le.76\). Then \(r>.23\) by (3), and
\[
 \Delta:=\Phi(r,s)-\Re\Phi(x,s+iv)=\Phi(r,s)-s<.058.
\]
If \(\Phi(x,w)=\sum_{k,j}c_{kj} x^k e^{jw}\), every contribution \(c_{kj}r^k 2^j(1-\cos(k\theta+jv))\) to \(\Delta\) is nonnegative. Write \(\alpha_j=c_{1j}2^j=2^j P_{m-j}(0)/j!\) for \(j\le m\), zero otherwise.

The following estimates use only the \(k=1\) terms.
* \(\alpha_0+\alpha_1\ge1\). If \(\theta\ge.75\), both angles \(\theta,\theta+v\) lie in \([.75,2\pi-.75]\); hence \(\Delta\ge .23(1-\cos(.75))>.058\). Thus \(\theta<.75\).
* \(\theta+3v<\pi\) and \(\sum_{j=0}^3\alpha_j\ge2\). Consequently \(\theta<.51\), since \(2(.23)(1-\cos(.51))>.058\). The same three positive-index terms give \(v<.4\): \(.23\sum_{j=1}^3\alpha_j(1-\cos(.4j))>.058\).
* Now \(\theta+6v<\pi\). The bound \(.23\sum_{j=1}^6\alpha_j(1-\cos(.21j))>.058\) forces \(v<.21\). For the finite arithmetic in these bullets use \(1-\cos z\ge z^2/2-z^4/24\); take \(m=3,\ldots,7\) individually, and \(P_{m-j}(0)\ge1/3\) when \(m\ge8,\ j\le6\).

For all \(0\le\theta'\le\theta\), the derivative in \(\theta'\) of \(\Im\Phi(r e^{i\theta'},s+iv)\) is strictly positive. In fact its \(k=1\) part is bounded below, using \(\cos z\ge1-z^2/2\), by
\[
 r\left[\frac83(1-.51^2/2)-2e(.51)(.21)-3e(.21)^2\right]>.201,
\]
because \(\sum\alpha_j=P_m(2)\ge8/3,\ \sum j\alpha_j\le2e,\ \sum j^2\alpha_j\le6e\). The other terms cost at most .201 by (2).

At \(\theta'=0\), use \(\sin z\ge z-z^3/6\) for \(z\ge0\) and
\(\Phi_{www}(r,s)\le(2+3\cdot4+8)R e^{1+.043}=22R e^{1+.043}\). It follows that
\[
 \Im\Phi(r,s+iv)-v
 \ge v\left[5(.23)-1-(.21)^2\cdot 22 R e^{1+.043}/6\right]\ge0,
\]
strictly when \(v>0\). Increasing \(\theta'\) makes this strict in all cases. This excludes the right edge. The same right-edge argument also excludes a zero at positive real \(x=r\) with \(v>0\) (no increase in \(\theta'\) is needed).

**Counting roots.** By the argument principle the number of zeros in \(\Omega\), with multiplicities, is constant on the connected open upper half-disk. For \(x=i\epsilon\) small every such zero must be close to zero by the majorant \(\Phi(\epsilon,s)\), and the implicit solution \(w=x+O(x^2)\) supplies exactly one. Hence this solution is unique in \(\Omega\), simple, and holomorphic throughout the upper half-disk. Reflection gives the lower half. The real branches of §3 agree with these continuations by local uniqueness near zero and continuation along the two real intervals. This proves holomorphy on the slit disk.

For real \(\rho<r<R\), neither the bottom, right nor circular edge can contain a zero, by §3 and the preceding bounds. The same count therefore gives a simple upper boundary value \(w(r+i0)=u+iv\) in \(\Omega\). Compactness or the implicit function theorem gives continuity locally along that open interval. No expansion at the branch point is required: both target functions stay bounded on the slit disk.

## 5. Signs and size of the jumps

For the upper boundary value at \(\rho<r<R\), taking imaginary parts gives
\[
 v=\Im\Phi(r,u+iv)\le v\Phi_w(r,u).
\]
Since \(\Phi_w(r,\log1.7)\le R(1.7)e^{.7+.043}<1\) and the derivative is increasing in \(u\), we have \(1.7<e^u<2\). As \(u>0\), \(\Phi_x(r,u)\ge P_m(e^u)\ge1\). The real critical minimum property and \(1-\cos z\le z^2/2\) imply
\[
 r-\rho\ \le\ \Phi(r,u)-u
 =\Phi(r,u)-\Re\Phi(r,u+iv)
 \le \tfrac12 v^2\Phi_{ww}(r,u)
 \le 3R e^{1+.043} v^2.
\]
In particular \(v>.68\sqrt{r-\rho}\).

As \(B(r)\) is real, \(\Im A(r+i0)=v/r\), whereas \(\Im F(r+i0)=e^u\sin v\). Thus
\[
 \Im(A-2F)\ge v(1/r-4)>0,\qquad
 \Im(3F-A)\ge v\left[3(1.7)(1-.76^2/6)-1/.23\right]>.1v.
\]
For \(k\ge640\) and \(\rho<r\le \rho(1+1/k)\), the first bound also exceeds \(.1v\) since \(r\le .243(1+1/640)\).

## 6. Extracting coefficients

For either target \(G\), \(|G|\le e^{1+.043}+6<9\) in the slit disk. Deform a small Cauchy circle to a circle of radius \(R'<R\), with a slit from \(\rho\) to \(R'\), using conjugate lower and upper values. The clockwise boundary of the removed slit traverses its top in the increasing direction, so its contribution is \(+\pi^{-1}\int_\rho^{R'}\Im G(r+i0) r^{-k-1}dr\). Small arcs at the ends vanish by boundedness. Let \(R'\uparrow R\), bounding the outer-circle contribution in absolute value by \(9(R')^{-k}\).

Discarding the nonnegative part after \(\rho(1+1/k)\), for \(k\ge640\) this gives
\[
 \begin{aligned}
 [x^k]G
 &\ge -9R^{-k}+\frac{.068}{\pi}
  \int_\rho^{\rho(1+1/k)}(r-\rho)^{1/2}r^{-k-1}\,dr\\
 &\ge -9R^{-k}+
 \frac{.068\cdot 2\sqrt\rho}{3\pi(1+1/k)^{k+1}}\,\rho^{-k}k^{-3/2}\\
 &> -9R^{-k}+.002\,\rho^{-k}k^{-3/2}>0 .
 \end{aligned}
\]
Here \(\sqrt\rho>.47,\ (1+1/k)^{k+1}<3\), and \((250/243)^{640}>4500\cdot640^{3/2}\). The ratio \((250/243)^k/k^{3/2}\) increases thereafter. This proves the infinite tail uniformly, without appealing to an unquantified error term in a singular expansion.

## 7. Exact finite bridge

For \(0\le k\le639\), compute the coefficients for \(m=3,4,5,6,7\) and for unrestricted occupancy. The following are exact recurrences (all divisions have zero remainder):
\[
 \sigma_k=\sum_{i\mid k}i\,t_i,\qquad
 kf_k=\sum_{j=1}^k\sigma_j f_{k-j},\qquad f_0=1.
\]
For finite \(m\), let \(S_{j,k}\) count multisets of \(j\) forests, allowing empties. Then \(S_{j,0}=1,\ S_{0,k}=0\) for \(k>0,\ S_{1,k}=f_k\), and
\[
 t_{k+1}=S_{m,k},\qquad
 j S_{j,k}=\sum_{i=1}^j\sum_{d=0}^{\lfloor k/i\rfloor}
 f_d S_{j-i,k-id}.
\]
These follow by logarithmic differentiation of the multiset generating functions in \(x\) and \(z\), respectively. At each positive \(k\) the previously computed \(t_k\) determines \(f_k\), after which \(j=2,\ldots,m\) are computed in increasing order.

For unrestricted \(m\), set \(a_0=1,\ t_{k+1}=a_k\), and use
\[
 k a_k=\sum_{j=1}^k\left(\sum_{i\mid j} i f_i\right)a_{k-j}.
\]
For the upper and lower endpoints of the bracket \(m\ge7\), verify
\(a_k^{(7)}>2f_k^{(\infty)}\) when \(k\ge11\) and
\(a_k^{(\infty)}<3f_k^{(7)}\) when \(k\ge0\) in this finite range. Monotonicity then covers every \(m\ge7\). For the four smaller choices use their own \(a_k=t_{k+1}\) and \(f_k\).

All comparisons passed. For orientation only, the minima of the lower tested ratios for \(m=3,4,5,6\) and the \(m\ge7\) bracket occur at \(k=11\), approximately \(2.01941,2.06877,2.08127,2.08446,2.08463\). The largest upper tested ratio, in the bracket, is less than \(2.401\). The comparisons use integers, not these decimal values.

Run `python3 kimpark42_bridge.py` and `python3 kimpark42_bounds.py` in the same directory, with assertions enabled. The latter checks (1) and the numerical margins by exact rational arithmetic: for \(0\le x\le2\) it brackets \(e^x\) between its Taylor polynomial through 16 and that polynomial plus \(x^{17}/(17!(1-x/18))\). This supplies the finite arithmetic used above. Together with §6 the two strict coefficient inequalities give precisely the requested two ranges.