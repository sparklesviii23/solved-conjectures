# At most one start and endpoint per block near a rational multiple of a power of two

Fix a positive odd integer $u$ and write $N=2^m$. A block classification is possible near $N/u$, with $u$ allowed to grow. The result below restricts the **start** to an interval of length two that can be computed without any unknown binary digits. It leaves the later, unrestricted spans open.

All logarithms are binary. Use $H=n+s$ for the last selected index and assume $s\ge m\ge5$, $n\ge2$. Set
$$
 c=uH-N,\quad L=\lfloor s/m\rfloor,\quad t=(L+1)m-s-1,\quad
 B=|c|+u((L+2)m+4),\quad U=\log_2(N/u).
$$
Define $Z_0=0$ and for $1\le i\le L$ solve the scalar equations
$$
 r_i+\log_2 r_i=iU-Z_{i-1},\qquad Z_i=Z_{i-1}+\log_2 r_i. \tag{1}
$$
There is a unique $r_i>0$ since $x+\log_2 x$ increases continuously from $-\infty$ to $+\infty$ on $(0,\infty)$.

**Theorem.** Suppose
$$
 4u(3B)^{L+1}<N. \tag{2}
$$
If the finite sum is possible, then
$$
 \boxed{\left|\frac{N}{u}-n-\big((L+1)U-Z_L\big)\right|<1.} \tag{3}
$$
For fixed $m,u,L$, there is **at most one successful pair of start and endpoint**, even as $c$ and $s$ vary subject to (2). The interval (3) contains at most two consecutive integer candidates. Section 4 excludes simultaneous success and gives an exact integer test for each candidate without scanning the spans.

## 1. Exact signed calculation with the multiplier $u$

Put $C=c+ut$. The exact complement equation for $x=2^t(2^s-q)$ is
$$
 (N+C)x-uD(x)+u2^{t+1}=uN^{L+1}. \tag{4}
$$
Here $q$ is the odd word of selections. We use the [balanced expansion proof](multicarries.md) with the following explicit changes. Its digit and borrow definitions are unchanged, with $D_*(z)=2-D(-z-1)$ for negative integers.

We have $a_L=u$. Indeed $2^t\le x$ implies $|N(x-uN^L)|\le (B+2u)x$. It follows that
$$
 \left|x/N^L-u\right|\le u(B+2u)/(N-B-2u)<1/4
$$
by (2). The absolute contribution of all the lower centered digits to $x/N^L$ is less than $N/(2(N-1))$, forcing the top digit. Put
$$
 F_i=(uim-C)a_i+u[D_*(a_i-e_{i-1})-2e_{i-1}].
$$
Then $|F_i|\le B|a_i|$ and
$$
 u2^{t+1}-F_0+\sum_{i=1}^L N^i(a_{i-1}-F_i)=0.
$$
The integer $W_i$ of Section 3 in the balanced expansion proof, with $2^{t+1}$ now multiplied by $u$, satisfies
$$
 |W_i|\le (B+1)N/(2(N-1))+u\le 2B.
$$
Consequently $|a_{i-1}|\le B|a_i|+2B$, and $|a_i|\le u(3B)^{L-i}$. Since $\nu_2(a_0)=t$, we have $2^t\le|a_0|$. Condition (2) bounds the bottom coefficient by $(B+2u)u(3B)^L<N$ and the others by $N$ strictly. Successive reductions give
$$
 a_{i-1}=F_i,\qquad F_0=u2^{t+1}. \tag{5}
$$
In particular $u\mid a_i$ throughout by reduction modulo $u$ from $a_L=u$ downwards.

Write $a_0=2^t z$ with $z$ odd. Then $D_*(z)-(c/u)z=2$. If $z>0$ this gives $c/u=(D(z)-2)/z$, and if $z<0$ it gives $c/u=D(|z|)/|z|$. In either case
$$
 C/u\le t+\log_2|z|=\log_2|a_0|<m-2
$$
by (2). Therefore all the $a_i$ are positive as in the balanced expansion proof, since the correction in brackets in $F_i$ is at least $-2a_i$ for a positive input.

**Exact test.** Begin at $a_L=u$. Compute
$$
 a_{i-1}=(uim-C)a_i+uD(a_i) \quad(i=L,\ldots,1),
 \qquad uD(a_0)-Ca_0=u2^{t+1}. \tag{6}
$$
Require positive digits below $N$ at all steps, the last equality, and $\nu_2(a_0)=t$. These conditions are necessary and sufficient in the stated range. For sufficiency, $x=\sum a_i N^i$ satisfies (4) and $0<x<(u+1)N^L<2^{s+t}$ by (2). Hence $q=2^s-2^{-t}x$ is an exact word. For $u=1$ the last equality specializes to the two isolated offsets of [the preceding theorem](multicarries.md).

## 2. A loss of at most two bits

For every positive integer $y$,
$$
 0\le \eta(y):=\log_2 y-D(y)/y\le 2-2/y. \tag{7}
$$
The lower bound follows from the highest bit. For the upper bound write $y=2^k+w$ with $0\le w<2^k$. For $w=0$ the claim is immediate. Otherwise induction gives
$$
 D(y)\ge k2^k+w\log_2 w-2w+2.
$$
We have $y\log_2 y-k2^k-w\log_2 w\le y\le 2^{k+1}$ by the bound of 1 on binary entropy, or by maximizing the elementary function $-p\log_2 p-(1-p)\log_2(1-p)$ on $[0,1]$. This proves (7).

Put
$$
 \delta=\eta(a_0)+2^{t+1}/a_0=\eta(z)+2/z\in (0,2].
$$
The bottom equation of (6) gives $C/u=\log_2 a_0-\delta$. Define positive real numbers $R_i=a_{i-1}/(u a_i)$ and $S_i=\sum_{j=1}^i\log_2 R_j$, with $S_0=0$. From (6),
$$
 R_i=iU-S_i+\delta-\eta(a_i). \tag{8}
$$
Indeed $\log_2(a_0/a_i)=i\log_2 u+S_i$. Also $a_L=u$ implies $\log_2 a_0=(L+1)\log_2 u+S_L$. Substituting $C/u=H-N/u+t$ yields
$$
 N/u-n=(L+1)U-1-S_L+\delta. \tag{9}
$$

## 3. No accumulation of the errors

Let $E_i=S_i-Z_i$. Equation (1) gives $r_i=iU-Z_i$. Subtracting from (8) shows
$$
 R_i-r_i=\delta-\eta(a_i)-E_i,\qquad
 \log_2 R_i-\log_2 r_i=E_i-E_{i-1}.
$$
These differences have the same sign. Hence $E_i$ lies between $E_{i-1}$ and $\delta-\eta(a_i)$, strictly between them if they are unequal. Starting at $E_0=0$ and using (7), we obtain
$$
 \delta-2<E_i<\delta \qquad(i\ge1).
$$
For the lower inequality when $\delta=2$, use $\eta(a_1)<2$ at the first step. Equation (9) now proves (3). The width in (3) does not grow with the number of blocks.

## 4. A single exact test for the whole block of spans

For a fixed $n,m,u,L$ the combined offset is already known:
$$
 C=c+ut=u(n+(L+1)m-1)-N. \tag{10}
$$
In particular (6) computes $a_0$ without knowing $t$. If there is a success, it determines $t=\nu_2(a_0)$ and hence a unique $s=(L+1)m-t-1$. The last equation of (6) can be checked in the equivalent form
$$
 D(a_0-1)-2=(C/u)a_0, \tag{11}
$$
using $D(x)-D(x-1)=2^{\nu_2(x)+1}-2$ for positive integers. Require $0\le t<m$ and (2) for the resulting candidate. A candidate outside (2) is outside the claimed test range. In fact whenever the positive digit bounds and final identity in (6) hold, (4) can be verified directly.

For $u=1$ the only offsets are $c=0,-2$ as proved in [the balanced calculation](multicarries.md). Only one can succeed for a given $m,L$. Indeed if both succeeded let their respective parameters be $t_0,t_{-2}$. The final digit $a_0$ decreases strictly with $C$ in (6), by positivity of the multipliers and monotonicity of $D$. If $t_{-2}<t_0+2$, we would have $2^{t_{-2}}>3\cdot2^{t_0}$. Otherwise we would have $2^{t_{-2}}\le3\cdot2^{t_0}$. Both are impossible.

Now let $u\ge3$. Suppose two starts satisfy (3) and succeed. They must be $n$ and $n+1$ and the corresponding $C$ differ by $u$. Attach primes to all quantities for the larger start. By (6), $a_L'=a_L=u$ and $0<a_i'<a_i$ for $i<L$. We prove
$$
 a_0'\ge(5/6)a_0. \tag{12}
$$

To do so, put $A=U-\log_2(LU)-2$. Condition (2) implies
$$
 A>L\log_2(3B)+\log_2(3B/(LU)).
$$
In particular $A>6$. From (1) inductively $1\le r_i\le iU$, $0\le Z_i\le i\log_2(LU)$, and $r_i\ge i(U-\log_2(LU))$. For the induction, $iU-Z_{i-1}\ge iU-(i-1)\log_2(LU)>1$ gives $r_i>1$ before estimating its logarithm. Section 3 gives $R_i-r_i=\delta-\eta(a_i)-E_i>-2$, whence $R_i>iA$.

If $L\ge2$, (2) also gives $m>\log_2(12)+3\log_2(36m)$, implying $m>32$ by first using $m\ge5$ on the right, then $m\ge27$. Hence $3B>2^{10}$ and $3B/(LU)>9$, so $A>10L+3$.

Write $\epsilon_i=1-a_i'/a_i$, starting at $\epsilon_L=0$. As long as $\epsilon_i\le1/6$, equation (6) gives
$$
 R_i-R_i'=1+\log_2(a_i/a_i')-\eta(a_i)+\eta(a_i')<10/3
$$
since $\log_2(6/5)<1/3$. For $i=L$ the difference is exactly 1. Now
$$
 \epsilon_{i-1}=\epsilon_i+(1-\epsilon_i)(R_i-R_i')/R_i.
$$
Thus the total of the upper bounds for the increases down to any index is at most
$$
 \frac{1/L+(10/3)\sum_{i=1}^{L-1}1/i}{A}\le1/6.
$$
For $L=1$ use $A>6$. For $L\ge2$ use $6/L+20\sum_{i<L}1/i\le 10L+3$, true with equality at 2 and preserved on incrementing $L$ since the increase is at most $20/L$. This closes the induction and proves (12).

Finally put $x=a_0$, $y=a_0'$, $d=x-y>0$, $\epsilon=d/x$. Binary carrying can only increase the weighted digit sum, so $D(x-1)-D(y-1)\ge D(d)$. Indeed replacing two copies of $2^i$ by $2^{i+1}$ increases the sum of the digit weights by $2^{i+1}$. Subtracting (11) gives
$$
 (C/u)d-y\ge D(d)\ge d(\log_2 d-2).
$$
Since $C/u\le\log_2 x$, we obtain
$$
 1\le\epsilon(3+\log_2(1/\epsilon))\le (3+\log_2 6)/6<1,
$$
where the middle bound uses monotonicity for $0<\epsilon\le1/6$. This contradiction proves uniqueness.

## 5. Scope

For fixed odd $u$ and $0<\varepsilon<1/2$, the hypothesis holds uniformly for sufficiently large $m$ whenever $|n-N/u|\le m^2$ and $m\le s\le(1/2-\varepsilon)m^2/\log_2 m$. This follows as in Section 5 of [the preceding note](multicarries.md). The uniqueness result improves its count of possible starts near $N$ to at most
$$
 1+\left\lfloor (1/2-\varepsilon)m/\log_2 m\right\rfloor,
$$
including the shorter all-ones case. This gives no upper bound for the first successful endpoint, and the proof does not cover arbitrary spans.
