# The terminal congruence for signed digits

This estimate supplies the major-arc factor in [the signed proof](signed.md). For $0<d\le 1/100$ use independent signed digits $e_i$ with probabilities
$$
 \mathbb P(e_i=0)=(1-d)/2,\qquad
 \mathbb P(e_i=1)=\mathbb P(e_i=-1)=(1+d)/4.
$$
Write
$$
 G_v(c)=2^v\mathbb P\left(\sum_{i=0}^{v-1}(c-i)2^i e_i\equiv0\bmod2^v\right).
$$
All norms below are for a uniform $c$ at any sufficient precision.

**Lemma.** For every $\xi>0$, all sufficiently small fixed $d>0$ satisfy
$$
 \limsup_{v\to\infty}\mathbb P_c(G_v(c)<1)<\xi .
$$
The order of choices is important. The small parameter can be fixed before the number of blocks in the argument is chosen.

## 1. Conditioning on an odd first digit

Let $h_v(c)$ be defined as $G_v(c)$ with the digit law conditioned on $e_0\ne0$. Then $\mathbb E_c h_v=1$, since the coefficient of $c$ is odd. Partition by the first nonzero digit to get
$$
 G_v(c)=(1-d)^v+\frac{1+d}{2}
               \sum_{j=0}^{v-1}(1-d)^j h_{v-j}(c-j). \tag{1}
$$
We show, uniformly for $0\le d\le1/100$, that for absolute positive constants $C,\rho$
$$
 \|h_v-h_{v-1}\|_2\le C\,2^{-\rho v}\qquad(v\ge2). \tag{2}
$$

At $d=0$ the digits are the differences of two independent fair binary words. The event $e_0\ne0$ has probability $1/2$. By [the fiber bound](fibers.md) the value of $h_b(c)$ at $d=0$ is at most $2^{o(b)}$, uniformly in $c$, since after fixing one word the other has at most $2^{o(b)}$ possibilities. For general $d$ the likelihood ratio under the conditional law is bounded by $(1+d)^b$. Thus
$$
 h_b(c)\le(1+d)^b2^{o(b)}. \tag{3}
$$

## 2. The upper digits in a lift

Put $b=\lceil v/2\rceil$, $s=v-b$, $c=c_0+2^b z$. Fix $c_0$ and the low $b$ digits under the conditional law. Only low words solving the congruence at depth $b$ contribute. Their contribution in units of $h_b$ has weight $2^b$ times the low word probability. After division by $2^b$ the condition on the higher digits is a congruence modulo $2^s$ using the coefficient $c_0-b$ and a shift $u+z x$, where $x=\sum_{i<b}2^i e_i$ is odd. The sign of this shift is immaterial. The high-digit law is independent.

By finite Fourier inversion, subtracting depth $v-1$ removes exactly the even frequencies. The squared norm over $z$ of the resulting high-digit factor is
$$
 \sum_{a\bmod2^s\text{ odd}}\prod_{j=1}^s
       |P_d((c_0-v+j)a/2^j)|^2,\qquad
 P_d(B)=\cos^2(\pi B)-d\sin^2(\pi B). \tag{4}
$$
Indeed $x$ is invertible modulo $2^s$, so the distinct characters remain orthogonal. Apply the triangle inequality over the low words. By (3), the squared norm in (2) is bounded by $(1+d)^{2b}2^{o(b)}$ times the mean of (4) over $c_0$.

For clarity that mean is $O((3/4)^s)$. To see this take uniform odd $a$ and uniform $c_0\bmod2^s$. Then $a$ and $(c_0-v)a$ are independent, with the second coordinate uniform. The first step has $A_1=1/2$, and each further step is a uniform choice among the four preimages under $T(A,B)=(2A,2B-2A)$, by the two independent new high bits. Including a factor of 2 per further step accounts for the $2^{s-1}$ odd frequencies in (4). The corresponding operator is
$$
 Qg(z)=\tfrac12\sum_{Tz'=z}|P_d(B')|^2 g(z').
$$
Writing $R=Q1$ gives
$$
 R(A,B)=(1+d)^2\big(1-\tfrac12\sin^2(\pi(B+A))\big)-2d .
$$
In a preimage, varying its first lift bit shifts $A'$ by $1/2$ and leaves $B'$ and the weight fixed. Averaging $R$ over that bit gives the constant $3(1+d)^2/4-2d\le3/4$. Thus $QR\le(3/4)R$, and $\sup R\le1+d^2$. The first step contributes at most 1. This proves the claimed bound including short lengths by increasing the constant. Since $(1+1/100)^2(3/4)<1$, we obtain (2).

## 3. Averaging the translates

Fix $\ell$ and replace $h_{v-j}$ by $h_\ell$ in (1) whenever $v-j\ge\ell$. After multiplying (1) by $d$, the total $L^2$ error is $O(2^{-\rho\ell})$ by (2). For each fixed $d,\ell$ the omitted last terms and the initial $(1-d)^v$ vanish as $v\to\infty$. The remaining weighted average can be extended to
$$
 d\sum_{j\ge0}(1-d)^j h_\ell(c-j).
$$
It converges uniformly to 1 as $d\downarrow0$ for fixed $\ell$. Indeed $h_\ell$ has period $2^\ell$, mean 1 and bounded values uniformly in $d$, and the geometric weights in each class $j\bmod2^\ell$ tend to $2^{-\ell}$. Letting $\ell$ increase shows
$$
 \lim_{d\downarrow0}\limsup_{v\to\infty}\|dG_v-1/2\|_2=0.
$$
The lemma follows by the second moment inequality.
