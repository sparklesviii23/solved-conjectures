# Exact starts and approximations for prescribed starts

For $n\ge2$, put $H=n+s$ and require $0<q<2^s$ odd. Write
$$
D(q)=\sum_{j\ge0}j2^j e_j(q),\qquad E=Hq-D(q)-n2^s,
$$
where $e_j$ are the binary digits. The desired equality is $E=0$. Each set bit selects the index $H-j$. A single index cannot suffice since $k/2^k$ strictly decreases for $k\ge2$. For $n=1$ the indices $3,6,8$ work separately.

## 1. Exact solutions with prescribed outer digits

**Theorem.** Choose any finite binary word beginning in 1 and any finite suffix ending in 10. Infinitely many starts $n$ have both these outer words and admit an exact solution.

Set $d=2^s-q$. The words $q$ and $d-1$ are complementary in $s$ bits. Since $d$ is odd, $D(d-1)=D(d)$. Summing the digit weights gives
$$
 E=2^{s+1}-2+D(d)-Hd.
$$
We will factor the numerator before constructing the start.

For any $t\ge1$ put
$$
 a=5^t,\quad u=1+4\cdot5^{2t-2},\quad j=(2^u-2)/a,\quad X=2^j.
$$
Raising a number congruent to $\pm1$ modulo $5^v$ to the fifth power preserves that sign modulo $5^{v+1}$ for $v\ge1$, by the binomial theorem. Starting with $16\equiv1\pmod5$ gives $5^{2t-1}\mid 2^u-2$. Thus $j$ is integral and divisible by $5^{t-1}$. Also $j\equiv2\pmod4$. Starting with $4\equiv-1\pmod5$ gives $4^{5^{t-1}}\equiv-1\pmod a$. Raising this to the odd power $j/(2\cdot5^{t-1})$ gives $X\equiv-1\pmod a$.

We have $X>a$ since $j=6$ for $t=1$ and $j\ge2\cdot5^{t-1}>t\log_2 5$ for $t\ge2$. Put $d=a(X+1)$. The two shifted copies of $a$ are disjoint, so
$$
 D(d)=(X+1)D(a)+jaX.
$$
Choose any sufficiently large positive $\ell$ satisfying
$$
 2^{u+1}\ell\equiv D(a)\pmod a.
$$
This specifies one class modulo $a$. Set $e=2j\ell+u$, $s=e-1$ and
$$
 C=\frac{X^{2\ell}-1}{X+1}=(X-1)\sum_{i=0}^{\ell-1}X^{2i}\equiv-2\ell\pmod a.
$$
Since $ja=2^u-2$, we obtain
$$
 2^e-2+D(d)=(X+1)(2^u C+ja+D(a)).
$$
Hence $H=j+(2^u C+D(a))/a$ is an integer. With $n=H-e+1$ and $q=2^{e-1}-d$ we have $E=0$. For fixed $t$ as $\ell$ increases, $d$ stays fixed and $n\sim2^e/d$, so eventually $n\ge2$ and $0<q<2^s$.

For a suffix of length $b\ge2$, take $t$ large enough that $j\ge b$. Reducing the original formula for $H$ modulo $2^b$ gives
$$
 n\equiv (D(a)-2)a^{-1}-2j\ell-u+1\pmod{2^b}.
$$
As $a\equiv u\equiv1\pmod4$ and $4\mid D(a)$ (the bit at position 1 vanishes), this is 2 modulo 4. Increasing $\ell$ by $a$ changes this residue by $-2ja$, divisible by 4 and no higher power of 2. Therefore every requested suffix occurs for arbitrarily large $\ell$.

Finally, for each fixed $t$,
$$
 \log_2 n=e-t\log_2 5-\log_2(1+2^{-j})-j+o(1)
$$
as $\ell\to\infty$. The fractional parts of $-t\log_2 5$ are dense even after deleting any finite initial segment. Indeed the rotation is irrational by unique factorization. Pigeonholing its first $N+1$ multiples gives a positive step in the index with rotation distance $0<\delta<1/N$ from an integer. From any starting index, taking this step up to $\lfloor1/\delta\rfloor$ times leaves gaps at most $\delta$ on the circle. A leading word of length $L$ and value $W$ corresponds to the interval $[\log_2 W-L+1,\log_2(W+1)-L+1)$ for the fractional part, once the integer is long enough. Choose arbitrarily large $t$ in the middle third of this interval for the rotation, making $\log_2(1+2^{-j})$ negligible. Then choose sufficiently large $\ell$ with the desired suffix. This proves the theorem.

For example $t=1$, $\ell=2$ give $d=325$, $s=28$, $H=1651918$, $q=268435131$, $n=1651890$.

## 2. Prescribed starts and arbitrary moduli

**Theorem.** For every fixed $n\ge2$ and $M\ge1$, arbitrarily large even $H$ admit odd words with $0<|E|=O_M(H)$ and $M\mid E$, separately for either sign. Thus $|E|/2^s$ can be arbitrarily small at the same time. The words can share arbitrarily long initial segments with the positive continuation.

First, for integers $A,B$ the congruence
$$
 A2^v-v-B\equiv0\pmod m
$$
has solutions in every sufficiently long interval of sufficiently large positive integers, with interval length and threshold depending only on $m$. To see this take $L=\mathrm{lcm}(1,\ldots,m)$ and start at any $v\ge L$. Build a divisor $P$ of $L$ from 1 to $L$ by adjoining prime factors in increasing order with multiplicities. At each step assume the congruence holds modulo $P$. For the next prime $p$, the new prime power is $p^h$ where $p^{h-1}\Vert P$. If $p$ is odd then $(p-1)p^{h-1}\mid P$ since all factors of $p-1$ are smaller and $p-1\le m$. Consequently replacing $v$ by $v+iP$ leaves the exponential unchanged modulo $p^h$ by Euler's theorem. For $p=2$ the exponential already vanishes modulo $2^h$. The same invariance holds for every earlier prime power. The linear term now gives exactly one choice $0\le i<p$ lifting to $pP$. Total increase is at most $L-1$ by telescoping. This proves the claim.

Take $m=2M$. Starting with $R_n=n$, choose each digit $b_k$ so $R_k=2R_{k-1}-kb_k$ lies in $[1,k]$, possible by induction. Stop this prefix at $K$. If $P_K$ is its binary value, appending $v$ ones yields $q=2^v P_K+2^v-1$, $H=K+v$ and
$$
 E=2^v(K+2-R_K)-v-(K+2).
$$
Alternatively append $v-1$ zeros and a one, giving $q=2^vP_K+1$ and
$$
 -E=2^v R_K-v-K.
$$
These follow by iterating the remainder recurrence. In either case apply the congruence lemma in the interval starting at $L+3$, giving $v\le2L+2$. Divisibility by $2M$ forces $H$ even. To ensure strict signs uniformly in $K$, use the first construction when $R_K\le (K+2)/2$ and the second when $R_K\ge K/2$.

Both ranges occur infinitely often. If eventually $R_K<K/2$ then the next digit is always zero and the positive remainder doubles forever, impossible. If eventually $R_K>(K+2)/2$ then the next digit is always one and $K+2-R_K$ doubles forever, also impossible. Along each chosen subsequence the exponential coefficient is at least $K/2$ and at most $K+2$, proving the strict signs and linear bounds for large $K$.

## 3. The missing step

The first theorem lets the middle digits and the length of $n$ vary. The second fixes $n$ but its constructed errors grow at least linearly for fixed $M$. A sufficient upgrade would be to arrange $M\mid E$ and $|E|<M$ for the same word. Neither argument establishes that upgrade.
