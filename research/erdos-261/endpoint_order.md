# The order of the number of admissible last-index classes

Let $D(x)=\sum_j j2^j e_j(x)$ and
$$
 \mathcal H_t=\{D(x)/x\bmod 2^t : 0<x<2^t,\ x\text{ odd}\}.
$$
Division here is by an odd unit. All logarithms are binary. We prove
$$
 \boxed{|\mathcal H_t|\asymp 2^t/t.} \tag{1}
$$
This gives an $O(X/\log(2X))$ upper bound on the number of possible largest exponents of solutions of Erdős 261(ii) in any interval of $X$ consecutive integers, allowing every start. The lower bound in (1) is for residue classes only. [The exact local constructions](local_exact.md) realize each such class at arbitrarily large spans, while leaving the start free.

The lower bound in (1) was proved in [the endpoint second moment](endpoint_moment.md). The argument below replaces the exceptional-probability estimate in [the earlier upper bound](endpoint_rate.md). It uses the [local Fourier cost lemma](local_cost.md), [the estimate for large Fourier sums](large_values.md), and the earlier [collision moment estimates](collision_moments.md).

## 1. Good low digits

Write $F_c(x)=D(x)-cx$ and use the notation
$$
 H_j(c)=2^{-j}\#\{x,y\bmod 2^j:x-y\text{ odd},\ F_c(x)\equiv F_c(y)\pmod {2^j}\},
 \quad G_j=H_j-H_{j-1}\quad(j\ge2).
$$
We will use
$$
 \mathbb E_c H_j=1/2,\qquad \|H_j\|_2\ll1,\qquad \|G_j\|_2\ll2^{-\rho j} \tag{2}
$$
for fixed $\rho>0$, from (4) and (7) of the collision estimates. Norms use uniform averages over sufficient low bits.

**Claim.** Given a fixed integer $C>1$ and any $\zeta>0$, for all large $J$ there is a good set of residues modulo $2^J$ of proportion at least $1-\zeta$ such that, for some $\kappa>0$ depending only on $C,\zeta$, **all** lifts $c$ of good residues satisfy
$$
 |G_j(c)|\le2^{-\kappa J}\qquad(J<j\le CJ). \tag{3}
$$

To construct these sets put $B=\lfloor J/4\rfloor$ and let $E_L$ be the exceptional lists of [the local cost lemma](local_cost.md). For every length $R_0\le L\le B$ require
$$
 \#\{0\le l\le CJ: c-l\bmod2^L\in E_L\}
 \le (CJ+1)2^{-L/8}. \tag{4}
$$
By the list sizes and Markov's inequality this excludes proportion at most $\sum_{L\ge R_0}2^{-L/8}$. Choose $R_0$ large enough to make this less than $\zeta/2$. For $L\ge B/2$ the count on the left must then be zero for large $J$.

Make two additional exclusions, each determined modulo $2^B$.

* Exclude all residues $c$ for which $\sum_{p<B}(p-c)d_p2^p\equiv0\pmod{2^B}$ for a word $d_p\in\{-1,0,1\}$ with odd $d_0$ and at most $B/100$ nonzero entries. The coefficient of $c$ is odd, so this costs at most $\sum_{s\le B/100}\binom Bs2^s=o(2^B)$ residues.
* For every $0\le b<B$, $1\le L\le B/10$ and nonzero word $e_p\in\{-2,-1,0,1,2\}$, $0\le p<L$, put $X=\sum e_p2^p$, $Y=\sum p e_p2^p$. If $X\ne0$ and $2^{\nu_2(X)}\mid Y$, exclude $c\equiv b+(Y/2^{\nu_2(X)})/(X/2^{\nu_2(X)})\pmod{2^B}$. This costs at most $B^2 5^{B/10}=o(2^B)$ residues.

For good $c$, any $J<j\le CJ$ and $0\le b\le B$ put $v=j-b$, $u=c-j$. Then $B$ is a positive fixed fraction of $v$ or larger, and $B\le v$. Along every sequence with $J\to\infty$, (4) gives both conditions from the local cost lemma uniformly for these $u,v$. Indeed every $u+h$ with $0\le h\le v$ lies in $[c-CJ,c]$. The fraction of exceptional $h$ at lengths at least $R\ge R_0$ is bounded by $O_C(\sum_{L\ge R}2^{-L/8})$.

## 2. Carrying the same pair through multiple cuts

We prove (3) by contradiction. If no such exponential bound holds there is a sequence of good lifts, widths $J\to\infty$ and depths $J<j\le CJ$ for which $|G_j(c)|\ge2^{-o(J)}$. For a low pair $x,y$ of length $b\ge1$ with $x-y$ odd and $F_c(x)\equiv F_c(y)\pmod{2^b}$ define its carry
$$
 Z_b=\frac{F_c(x)-F_c(y)}{2^b}\bmod 2^{j-b}.
$$
The contribution of this pair to $G_j(c)$, summed over all upper completions, is exactly
$$
 2^{-b} f_{j-b,c-j}(Z_b),\qquad
 f_{v,u}(z)=\sum_{a\text{ odd}\bmod2^v} w_v(u,a)e(az/2^v), \tag{5}
$$
with $w_v(u,a)=\prod_{l=1}^v \cos^2(\pi(u+l)a/2^l)$. Indeed the high difference required to cancel the low part is $F_{c-b}(X)-F_{c-b}(Y)=-Z_b$ modulo $2^{j-b}$. Its Fourier transform is the squared modulus of the characteristic function of $F_{c-b}$ on the high bits. Multiplying the probability by $2^{j-b}$ gives the sum over all frequencies, and the term from depth $j-1$ removes exactly the even frequencies. Pairs failing the low congruence contribute nothing for $b\le j-1$.

Partition $[0,B)$ into a bounded number of consecutive blocks of widths at most $\lfloor B/10\rfloor$, using this width until a last possibly shorter block. At the positive cuts $b$ at their ends, discard every low pair with $|f_{j-b,c-j}(Z_b)|<\omega$, together with its completions. Here
$$
 \omega=\frac{|G_j(c)|}{4M(1+\max_{b\le B,\ b\ge1} H_b(c))},
$$
where $M$ is the number of cuts. The [uniform fiber bound](fibers.md) implies $H_b(c)\le2^{o(J)}$ for the indicated range, so $\omega\ge2^{-o(J)}$. Discard in order of increasing $b$. Every earlier restriction is fixed by the low pair at the current cut. Thus (5) bounds the absolute contribution discarded there by $\omega H_b(c)$, even though (5) is a signed sum. At least $|G_j(c)|/2$ in absolute contribution remains at the last cut.

At every cut there are only $2^{o(J)}$ possible surviving carries by [the large-value theorem](large_values.md). At the final cut every pair contributes at most $2^{-B+o(J)}$ by the sum-of-weights bound in [the dilation note](dilation.md). Consequently at least $2^{B-o(J)}$ distinct low pairs share one complete list of carries. Include the initial carry $Z_0=0$.

For any two of these pairs, subtract their signed digit differences in a block $[b,b+L)$. This gives a word $e_p$ of the type in the second exclusion. The common incoming and outgoing carries give
$$
 Y+(b-c)X\equiv0\pmod{2^{j-b}}. \tag{6}
$$
In detail each pair's outgoing carry multiplied by $2^L$ is its incoming carry plus its block contribution, modulo $2^{j-b}$. If $X\ne0$, then $|X|<2^{L+1}$ and $j-b-\nu_2(X)\ge B$, so (6) is excluded. If $X=0$ but $e$ is nonzero, its first nonzero entry, say at $p$, must be $\pm2$, with the next entry odd. Then $Y-pX$ has valuation exactly $p+1$, also impossible by (6). Hence every block has the same signed digit differences across the pairs.

For a fixed signed difference word with $s$ nonzero positions there are just $2^{B-s}$ ordered binary pairs. Thus $s=o(J)$, which is at most $B/100$ eventually. The difference at bit zero is odd and the low congruence at the last cut holds. This contradicts the first exclusion. The claim is proved.

## 3. Small second moments have probability below every inverse power

Write $S_t(c)=2^{-t}\sum_y a_t(c,y)^2$ for the full second moment of residues. We show for every fixed $A>0$ that
$$
 \mathbb P_c(S_t(c)<t/8)\ll_A t^{-A}. \tag{7}
$$
By the first-disagreement formula in [the collision estimates](collision_moments.md),
$$
 S_t(c)=1+\sum_{l=0}^{t-1} H_{t-l}(c-l).
$$
Take $J=\lfloor\log(t/16)\rfloor$ and a fixed integer $C$ large enough that $\rho C>A+1$ in (2). For $l<t-CJ$, replace $H_{t-l}(c-l)$ first by $H_{CJ}(c-l)$. The expected sum of absolute errors is $O(t2^{-\rho CJ})$ by (2). Thus except with probability $O_A(t^{-A})$ the error is at most $t/32$.

On shifts good modulo $2^J$, (3) allows replacement of $H_{CJ}$ by $H_J$ with total error $o(t)$. On bad shifts discard the nonnegative $H_{CJ}$. The total lost $H_J$ over bad shifts is at most $O(t\sqrt\zeta)$ uniformly in $c$, by Cauchy–Schwarz and (2) over complete periods, since the shifts are consecutive and the bad set is defined modulo $2^J$. Choose the fixed $\zeta$ small enough to make this less than $t/16$. Finally $\sum_{l<t-CJ} H_J(c-l)\ge (t-CJ-2^J)/2$ by positivity and the exact average over periods. This proves (7).

## 4. Counting images and endpoints

In [Section 1 of the earlier estimate](endpoint_rate.md), the other test for a good length $t$ is $M_3(t,c)\le2 S_t(c)^2$. If $S_t(c)\ge t/8$ and that test fails then $|M_3-\tfrac32 S_t^2|>t^2/128$. By (1) of [the collision moments](collision_moments.md) and Markov's inequality with any fixed large moment, its probability is $O_A(t^{-A})$. Using (7) in the consecutive block argument of the earlier estimate gives
$$
 P_t(c)=2^{-t}|\operatorname{image}(F_c\bmod 2^t)|\ll 1/t
$$
except on $O_A(t^{-A})$ of the offsets, for each fixed $A$. Indeed the $O(\log t)$ tests there have minimum width $\gg t/(\log t)^2$, so one can increase the individual power before taking the union bound.

Now split the numerator of $D(x)/x$ at $b=\lceil t/2\rceil$. For each low odd $x_0<2^b$ the high part of the output runs over a translate and unit multiple of the image of $F_{h-b}$ at width $v=t-b$, where $h=D(x_0)/x_0\bmod2^t$. Each good offset therefore contributes $O(2^v/v)$ lifts. Every exceptional output itself reduces to $h\bmod 2^v$, so there are at most $O_A(2^t v^{-A})$ such outputs even allowing all lifts. This proves the upper bound in (1).

For an interval of $X$ consecutive levels, take $t=\lfloor(\log X)/2\rfloor$. For a representation ending at $H$ with span $s\ge t$, the identity $Hq-D(q)=n2^s$ with odd $q$ implies $H\bmod 2^t\in\mathcal H_t$. Shorter representations require $H+2\le2^{s+1}\le2^t$ by the total available sum. Cover the interval by whole periods for the long spans and add the $O(2^t)$ possible short ones. This gives $O(X/\log(2X))$ after adjusting the constant for bounded $X$.

The order in (1) concerns terminal residue classes when starts may vary. The actual candidate suffix at a fixed start is constrained by its prefix. Neither direction of (1) supplies that compatibility.
