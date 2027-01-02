# A stronger separation estimate via complete subgroup sums

This is a continuation of [the elementary Fourier argument](separation.md). The variables $q,a$ in this note denote a rational denominator and numerator. They do not refer to an endpoint word.

**Theorem.** For every $\epsilon>0$ there is $C_\epsilon$ such that at every level of every strict integer orbit,
$$
 |x_k-a/q|\ge\frac{2^{-C_\epsilon q^{1/2+\epsilon}}}{q(k+q+2)}
 \quad (a/q\in[0,1]\text{ reduced}). \tag{1}
$$
In particular two matching or bitwise complementary words of length $L$ at distance $p$, the first starting at position $k+1$, satisfy
$$
 L\le C_\epsilon p^{1/2+\epsilon}+2\log_2(k+p+L+2).
$$
A finite ending is allowed at a cost of one additional bit, as explained in [Section 5](separation.md). This rules out certain long repetitions. It gives no lower bound on visits to a stopping pattern.

The only deep input here is **Bourgain's complete subgroup sum theorem**. For every $\alpha>0$ there is $\beta>0$ such that, for arbitrary $d$ and a subgroup $U\le (\mathbb Z/d)^\times$ of size $>d^\alpha$,
$$
 \max_{(c,d)=1}\left|\frac{1}{|U|}\sum_{y\in U}e_d(cy)\right|
 \ll_\alpha d^{-\beta},\qquad e_d(z)=\exp(2\pi i z/d).
$$
See [Bourgain's 2007 note, Remark 2 after Corollary 3, formula (1)](https://www.numdam.org/item/10.1016/j.crma.2007.01.019.pdf) and [the statement in his lecture, Theorem 5](https://www.ias.edu/sites/default/files/math/pdf/Exponential_Sums.pdf). Only the complete sum result for arbitrary modulus is used. Below we explain the passage to incomplete sums in the specific range needed.

## 1. Large scalar sums have very short periods

Assume a sequence violating (1) with $0<\epsilon<1/2$. As in [Sections 1–2](separation.md) it is enough to take $q$ odd tending to infinity and $M\ge q^{1/2+\epsilon}$ with $P_q=\operatorname{ord}_q(2)>2M$. Write $P_d=\operatorname{ord}_d(2)$ for $d\mid q$, with $P_1=1$. The points
$$
 \xi_i=\{a2^i/q\},\qquad \zeta_i=\{(k+i)a2^i/q\}
$$
satisfy $\|\zeta_i+F(\xi_i)\|_{\mathbb R/\mathbb Z}\le2^{-5M}$ through $i=2M$. Every length-$M$ window of the first coordinates is asymptotically uniform. Here $F(x)=\sum_{j\ge0}2^{-j}\{2^jx\}$ on $[0,1)$, a bounded Riemann-integrable function by uniform convergence.

For an integer $c$ put $d(c)=q/\gcd(c,q)$. For every fixed $\delta>0$ the implication
$$
 \left|\frac1M\sum_{j=1}^M e_q(c2^j)\right|\ge\delta
 \quad\Longrightarrow\quad P_{d(c)}=q^{o(1)} \tag{2}
$$
holds uniformly in $c$. Here and below $q^{o(1)}$ for a positive integer means at most $q^\eta$ eventually for every $\eta>0$. Also
$$
 P_q\le(q/d)P_d \qquad(d\mid q). \tag{3}
$$
Indeed at most $q/d$ distinct powers modulo $q$ lift the same power modulo $d$.

For (2), reduce the phase to a unit modulo $d=d(c)>1$, the case $d=1$ being immediate. If $P_d\ge\delta M/4$, average over the first $J=\lceil\sqrt q\rceil$ shifts, with a change at most $2J/M$. The first $M$ powers modulo $d$ have multiplicity bounded in terms of $\delta$, and the first $J$ are distinct. Cauchy–Schwarz and orthogonality bound the shifted average in modulus by $O_\delta(\sqrt{d/(MJ)})=o(1)$. Otherwise full periods give a complete subgroup mean of modulus at least $\delta/2$, since discarding the remainder changes the normalized mean by at most $2P_d/M$. Bourgain's theorem gives $P_d=q^{o(1)}$ since a violation along a subsequence would imply $P_d\ge q^\eta\ge d^\eta$ for some $\eta>0$ and $d\to\infty$.

## 2. A second coordinate forces a simultaneous short period

Suppose $U,V$ are residues modulo $q$ with
$$
 P_{d(U)}=q^{o(1)},\qquad
 \left|\frac1M\sum_{j=1}^M e_q\big((V+jU)2^j\big)\right|\ge\delta. \tag{4}
$$
Then some $R=q^{o(1)}$, $R\ge1$, satisfies
$$
 (2^R-1)U\equiv0,\qquad (2^R-1)V+RU\equiv0\pmod q. \tag{5}
$$
In particular both $(U2^j,(V+jU)2^j)$ and its second coordinate have period $R$. Every multiple of $R$ also satisfies (5).

To prove this put $P=P_{d(U)}$ and $g_j=e_q((V+jU)2^j)$. Some $H=lP$ with $1\le l\le K$, $K$ bounded in terms of $\delta$, satisfies
$$
 \left|\frac1M\sum_{j=1}^M g_{j+H}\overline{g_j}\right|\ge\delta^2/4.
$$
Indeed average the $K$ translates by $0,P,\ldots,(K-1)P$. Their mean over $j$ has modulus at least $\delta-o(1)$ as $KP=o(M)$. The mean square over $j$ is at least the square of this quantity. Expanding it, the diagonal contributes $1/K$, and off-diagonal terms are translates of the displayed correlations up to $O(KP/M)$. Taking $K>4/\delta^2$ suffices.

Since $2^HU\equiv U$, this correlation is a scalar mean with coefficient
$$
 W=(2^H-1)V+HU.
$$
By (2), $S=P_{d(W)}=q^{o(1)}$. Take $R=HS$. The identity $g_{j+H}/g_j=e_q(W2^j)$ telescopes to
$$
 g_{j+R}/g_j=e_q(Z2^j),\qquad Z=W\sum_{l=0}^{S-1}2^{lH}.
$$
By construction $2^RZ\equiv Z$, so each progression of step $R$ is a geometric progression with ratio of order $d(Z)$. This order is independent of the starting index since $q$ is odd. If $Z\not\equiv0$, all complete cycles cancel and the mean in (4) has modulus at most
$$
 R d(Z)/M\le R d(W)/M\le RS q/(MP_q)=o(1)
$$
by (3) and $M\ge q^{1/2+\epsilon}$. Hence $Z\equiv0$. The telescoped difference also equals $((2^R-1)V+RU)2^j$ in the exponent modulo $q$, proving (5). This step keeps the linear factor $j$ in the phase, including when $q$ has repeated prime factors.

## 3. Large correlations are rare even at composite moduli

Use $V_i=(\xi_{i+j}-1/2)_{1\le j\le M}$ as in [the energy argument](separation.md), with subscript to distinguish these real vectors from (4). For every $i\in[0,M)$ there are at most $q^{o(1)}$ indices $l\in[0,M)$ such that
$$
 |\langle V_i,V_l\rangle|\ge M/50. \tag{6}
$$

To see this take $h=l-i$ and use inverse powers of 2 modulo $q$ if $h<0$. Put $X_j=\xi_{i+j}$ and $Y_j=\xi_{l+j}$. Approximate both centered sawtooth functions by a fixed bounded mean-zero trigonometric polynomial with sufficiently small $L^1$ error. For example one can linearly interpolate across a short arc at zero and use uniform trigonometric approximation followed by subtraction of the mean. Both marginal distributions are uniformly asymptotic to Lebesgue measure so the mean of the absolute errors is small, and a product approximation is valid without independence. It follows from (6) that for some bounded nonzero integers $u,v$ and a fixed $\delta>0$,
$$
 \left|\frac1M\sum_{j=1}^M e(uX_j+vY_j)\right|\ge\delta,
 \qquad e(x)=\exp(2\pi i x).
$$
Applying (2) to this scalar sum gives $P_{d(N_h)}=q^{o(1)}$, where
$$
 N_h=u+v2^h.
$$

The graph condition at both indices shows
$$
 e\big((k+i+j)(u X_j+vY_j)+vhY_j\big)
 e\big(uF(X_j)+vF(Y_j)\big)=1+O_{u,v}(2^{-5M}).
$$
Approximate $e(uF)$ and $e(vF)$ by uniformly bounded fixed trigonometric polynomials in $L^1$. This is possible, for example by first truncating the series for $F$, smoothing across the finitely many jumps and using uniform approximation. As above, the individual error functions are Riemann-integrable, so the approximation in the mean is valid uniformly. Taking coefficients of the product, some bounded integers $r,s$ therefore give a mean of modulus bounded below by a fixed positive number for the phase
$$
 (k+i+j)(u X_j+vY_j)+vhY_j+rX_j+sY_j.
$$
Only a fixed finite set of quadruples $u,v,r,s$ occurs. In (4) take
$$
 U=a2^i N_h,\qquad V=a2^i\big((k+i)N_h+B_h\big),\qquad
 B_h=r+(vh+s)2^h.
$$
Cancel the unit and use the first equality of (5). For some $R_h=q^{o(1)}$ we have simultaneously
$$
 (2^{R_h}-1)N_h\equiv0,\qquad
 (2^{R_h}-1)B_h+R_h N_h\equiv0\pmod q. \tag{7}
$$

Now hold $u,v,r,s$ fixed, and take any two lags $h<h'$ satisfying (7). Use the common period $R=R_h R_{h'}=q^{o(1)}$ and put $b=h'-h>0$. Subtract the first equations and next the second equations. Since
$$
 2^{-h}(B_{h'}-B_h)=(vh+s)(2^b-1)+vb2^b,
$$
multiplying the second difference by $v$ and using the first gives, modulo $Q=q/\gcd(v^2,q)$,
$$
 (2^R-1)(2^b-1)\equiv0,\qquad
 b(2^R-1)+R(2^b-1)\equiv0. \tag{8}
$$

**Elementary lemma.** For odd $Q$, (8) implies $Q\mid 2^{Rb}-1$. To check this at a prime power $p^e\parallel Q$, if either factor of the first product is a unit modulo $p$, the other is divisible by $p^e$ and the claim follows. Otherwise $t=\operatorname{ord}_p(2)$ divides both $R$ and $b$. With $z=2^t-1$ and $p$ odd, the binomial theorem gives
$$
 \frac{(1+z)^c-1}{cz}\equiv1\pmod p\qquad(c\ge1),
$$
where cancellation is performed in the rationals with denominators prime to $p$. Indeed the terms of order $m\ge2$ after division have valuation at least $m-1-\nu_p(m)>0$. Thus $b(2^R-1)$ and $R(2^b-1)$ equal $(Rb/t)z$ times units congruent to 1 modulo $p$. Their sum has exactly the valuation of $(Rb/t)z$, which also equals $\nu_p(2^{Rb}-1)$. This proves the lemma.

By (3),
$$
 2M<P_q\le v^2 P_Q\le v^2 R b.
$$
Consequently distinct lags of this type have spacing at least $M/q^{o(1)}$. This is uniform in the pair of lags, since all the estimates for periods in (2) and (5) are uniform at the fixed thresholds. The lag interval has length $M$, so summing over the fixed finite list of coefficients proves (6)'s claimed count.

## 4. Conclusion

In [Section 3 of the elementary argument](separation.md) each additive quadruple of $A$ has a pair satisfying (6). Choose the first index, its partner, then any third index. The fourth index is determined by the first congruence since all first coordinates are distinct. Thus the additive energy is at most $M^2 q^{o(1)}$. The bilinear Fourier estimate there now gives, for fixed $b,c$ with $c\ne0$,
$$
 |T_M|^4\le |c| q E(A)/M^4\le q^{1+o(1)}/M^2=o(1).
$$
First-coordinate harmonics already tend to zero. This contradicts the missing rectangle exactly as before. Reduction to odd denominators and the assertion about blocks are unchanged, proving (1).

The $q^{o(1)}$ terms and the positive margin in the power $1/2+\epsilon$ play separate roles. No endpoint estimate with $\epsilon=0$ is claimed here.
