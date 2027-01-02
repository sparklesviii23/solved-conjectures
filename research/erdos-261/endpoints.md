# Sparse possible stopping levels for Erdős 261(ii)

Write $w_j=j/2^j$. A start $n\ge1$ and arbitrary binary choices $b_{n+1},\ldots,b_H$ give an integer
$$
r_H=2^H\left(w_n-\sum_{k=n+1}^H b_kw_k\right),
\qquad r_n=n,\quad r_k=2r_{k-1}-kb_k.
$$
This includes every prefix of the greedy path and every other candidate expansion. The results below allow the start and all the choices to vary with $H$.

**Theorem.** Each of the following sets of positive levels $H$ has upper Banach density zero.

1. Possible largest indices of finite representations of $w_n$ with at least two distinct terms, over all $n$.
2. Levels with $|r_H-\alpha H|\le C$ for some start and binary choices, for any fixed rational $0<\alpha<1$ and finite $C\ge0$.
3. Levels with $r_H=c$ for any fixed nonzero integer $c$.

Upper Banach density zero means that the proportion in every interval of $T$ consecutive integers tends uniformly to zero as $T\to\infty$. In particular, even the union over all starts of the possible exact stopping levels, first splits, and complementary stops is sparse. These tests use $2r_{H-1}=H,H+1,H+2$, respectively, so taking $b_H=1$ gives $r_H=0,1,2$.

## 1. Suffix congruences

For the first assertion the indices in the sum must all exceed $n$, by positivity and the fact that $w_j$ is nonincreasing. Also $b_H=1$ at the largest index. By taking all available terms after $n$ through $H$ we get the general bound
$$
 r_H\ge H+2-2^{H-n+1}.
$$
This uses $\sum_{j>n}w_j=(n+2)/2^n$. Thus, whenever $r_H=(pH+c)/d$ with $0\le p<d$ and $p,d,c$ fixed integers, $H-n$ tends to infinity as $H$ grows. In particular any fixed suffix length is available for all sufficiently large candidate levels.

For $m\le H-n$ let
$$
 q=\sum_{j=0}^{m-1}2^j b_{H-j},\qquad
 D(q)=\sum_{j=0}^{m-1} j2^j b_{H-j}.
$$
Unrolling the steps gives
$$
 r_H=2^m r_{H-m}-Hq+D(q).
$$
A necessary congruence is therefore
$$
 (dq+p)H\equiv dD(q)-c\pmod {2^m}. \tag{1}
$$
In the endpoint case $(p,d,c)=(0,1,0)$ we restrict to odd $q$. For the other two assertions we take $p,d$ coprime, $d>0$, and $(p,c)\ne(0,0)$. A fixed strip about $\alpha=p/d$ uses only the finitely many integers $c$ with $|c|\le dC$.

## 2. Bounded powers of two in the coefficient

We claim that for all large enough $m$, every admissible solution of (1) has $v_2(dq+p)\le E$ for a constant $E$ independent of $m,H,q$. Here $v_2$ denotes the exponent of two, with $v_2(0)=+\infty$. In the endpoint case $E=0$ by oddness of $q$. If $d$ is even then $p$ is odd, so again $E=0$. If $p=0$, $d=1$, and $c\ne0$, one can take $E=v_2(c)$ since divisibility of $q$ by $2^s$ forces the same divisibility of $D(q)$.

Suppose $0<p<d$ and $d$ is odd. Let $\ell$ be the order of $2$ modulo $d$, so $1\le\ell\le d-1$. Put $B=2^\ell-1$ and $A=pB/d$. The $\ell$-bit word $A$ repeated from low bits to high bits represents $-p/d$ modulo every power of two. Indeed its first $u$ copies form $A(2^{u\ell}-1)/B$. For $s\le u\ell$ this is congruent to $-p/d$ modulo $2^s$, where odd denominators are inverted modulo $2^s$.

For this repeated word the corresponding value of $dD$ modulo $2^s$ is the residue of
$$
 R=\frac{-d D(A)+\ell 2^\ell p}{B}.
$$
To verify this, sum the contributions $d\,2^{i\ell}(D(A)+i\ell A)$ for $0\le i<u$. The geometric sum and its weighted sum reduce to $1/(1-2^\ell)$ and $2^\ell/(1-2^\ell)^2$ modulo $2^s$, since the discarded terms contain $2^{u\ell}$.

The rational $R$ is not an integer. In fact $d\mid B$, but the numerator is congruent to $\ell p\not\equiv0\pmod d$. Consequently $E=v_2(R-c)$ is finite, using the odd denominator of $R$. For $m>E$, if $2^{E+1}\mid dq+p$ then $q$ agrees with the repeated word modulo $2^{E+1}$. The same low bits determine $D(q)$ modulo $2^{E+1}$. Equation (1) would require $R\equiv c\pmod{2^{E+1}}$, a contradiction. This proves the claimed bound.

## 3. Counting residue classes without assuming a uniform distribution

Take $L_1=1$ and $L_{t+1}=2^{L_t}+L_t$. Among the positions $0\le j<L_t$ there are at least $t$ with $2^{L_t}\mid j2^j$. Indeed $0$ works initially, and shifting the old positions by $2^{L_t}$ preserves the required divisibility at the next stage. Add the new position $0$. This is the same observation used in [the descent argument](termination.md).

Fix $t$ and put $L=L_t$, $P=2^L$. We may take $t$ large enough that $P>E$ and all lengths below exceed the threshold of Section 2. For each residue $0\le h<P$ use
$$
 J_h=P+h,\qquad m_h=J_h+L.
$$
For levels $H\equiv h\pmod P$ and each of the $t$ distinguished positions $j$, the coefficient
$$
 (J_h+j-H)2^{J_h+j}
$$
is divisible by $2^{m_h}$, since $J_h-H$ is divisible by $2^L$ and $2^L\mid j2^j$. Thus flipping the bit at $J_h+j$ in $q$ preserves (1) modulo $2^{m_h}$. These flips do not affect oddness when that is required. Each admissible $H$ modulo $2^{m_h}$ in class $h$ therefore has at least $2^t$ witnesses $q$.

Let $Q_h$ be the set of residues $q$ modulo $2^{m_h}$ for which (1) has an admissible solution $H\equiv h\pmod P$. For each $q$ there are at most $2^E$ solutions modulo $2^{m_h}$, by Section 2. Double counting pairs bounds the fraction of all residues $H$ modulo $2^{m_h}$ admitted in class $h$ by
$$
 2^{E-t}\frac{|Q_h|}{2^{m_h}}.
$$

The sets $Q_h$, lifted to a common modulus $2^{\max_h m_h}$, are disjoint. Otherwise reduce both congruences for the same lifted $q$ to the smaller length $m$. The two solutions for $H$ must agree modulo $2^{m-E}$ and hence modulo $P$, since $m-E\ge L$. This contradicts different values of $h$. In particular
$$
 \sum_h\frac{|Q_h|}{2^{m_h}}\le 1
$$
and in the endpoint case the sum is at most $1/2$ because $q$ is odd. No assumption on how evenly the $q$ are distributed among the classes $h$ is needed.

Apart from finitely many small levels, the set in question is covered by a periodic set of density at most $2^{E-t}$ for each fixed equation, or $2^{-t-1}$ for endpoints. Periodic sets have uniform interval density, and finitely many exceptions have upper Banach density zero. Letting $t$ grow proves the theorem. $\square$

## 4. Gaps on one path

Fix a reduced $0<p/d<1$ and integer $c$. If a single path satisfies $dr_k=pk+c$ and $dr_{k+s}=p(k+s)+c$ for $s\ge1$, put
$$
 Q=\sum_{i=1}^s 2^{s-i}b_{k+i},\qquad U=\sum_{i=1}^s i2^{s-i}b_{k+i}.
$$
Subtracting the two relations via the recurrence yields
$$
 k[(2^s-1)p-dQ]=sp-(2^s-1)c+dU. \tag{2}
$$

The bracket is nonzero. Otherwise $Q=(2^s-1)p/d$, so $d$ is odd and the $s$ bits repeat a primitive binary period of $p/d$ of length $\ell=\operatorname{ord}_d(2)$, with $\ell\mid s$. For $x=0.x_1x_2\ldots$ in binary write
$$
 F(x)=\sum_{i\ge1} i x_i 2^{-i}.
$$
For the periodic expansion with $s$-bit word $Q$, summing the repeated copies gives
$$
 dF(p/d)=\frac{dU+sp}{2^s-1}.
$$
Equation (2) would imply $dF(p/d)=c$. But applying the same formula to the primitive period gives
$$
 dF(p/d)=\frac{dU_\ell+\ell p}{2^\ell-1},
 \qquad U_\ell=\sum_{i=1}^{\ell} i2^{\ell-i}b_{k+i}.
$$
The denominator is divisible by $d$ and the numerator is not. This contradiction proves the claim.

Since $0\le U<2^{s+1}$ and $s\le 2^s$, equation (2) now gives
$$
 k\le (3d+|c|)2^s.
$$
In particular, for a fixed rational slope and fixed strip width, there are $O(X/\log X)$ visits through level $X$ on any single path. To see this, discard the first $\sqrt X$ levels, then use the gap bound for each of the finitely many $c$ separately. For $p=0$, $d=1$, $c\ne0$ the same gap estimate follows directly, since a zero bracket would require $Q=U=0$ and hence $c=0$.

## 5. Separation of binary tails from rational approximants

Suppose a nonterminating greedy orbit exists. For $k\ge n$ define its binary tail
$$
 x_k=\sum_{i\ge1} b_{k+i}2^{-i}.
$$
Unroll the recurrence and use $0<r_{k+j}\le k+j$ to obtain
$$
 r_k=kx_k+F(x_k),\qquad
 k+2-r_k=k(1-x_k)+F(1-x_k).
$$
Here the second series uses the complementary digits. Both left sides are positive integers. Thus neither tail can be eventually constant, and $x_{k+v}=\{2^v x_k\}$.

For any reduced rational $a/q\in[0,1]$, write $q=2^v d$ with $d$ odd. Then
$$
 |x_k-a/q|\ \ge\
 \begin{cases}
 1/[4q(k+v+2)] & d=1,\\
 1/[16 q(k+v+d)2^\ell] & d>1,\quad \ell=\operatorname{ord}_d(2).
 \end{cases} \tag{3}
$$
This is uniform in $q$, including denominators that grow with $k$.

First let $q=d>1$. The primitive-period formula above gives
$$
 \operatorname{dist}(dF(a/d),\mathbb Z)\ge (2^\ell-1)^{-1}.
$$
Let $m=\ell+\lceil\log_2 d\rceil+3$ and $\delta=|x_k-a/d|$. The distance from $a/d$ to any multiple of $2^{-m}$ is at least $1/(d2^m)$. If $\delta\ge1/(d2^m)$ the claimed bound follows from $2^m\le16d2^\ell$. Otherwise $x_k$ and $a/d$ share $m$ initial bits. Subtract the corresponding series after these bits to obtain
$$
 |F(x_k)-F(a/d)|\le m\delta+2^{1-m}.
$$
Indeed the remaining contribution after subtracting $m$ times the difference of the tails is $2^{-m}$ times a difference of two values in $[0,2]$. Since $dr_k$ and $ka$ are integers,
$$
 (2^\ell-1)^{-1}\le d(k+m)\delta+d2^{1-m}.
$$
The final term is at most $2^{-\ell}/4$, and $m\le3d$ for odd $d\ge3$. This proves (3) for $q=d$.

For $d>1$ and $v>0$, if $2^v|x_k-a/q|\ge1/d$ the bound is immediate. Otherwise multiplication by $2^v$ puts the two numbers in the same unit interval, since $a/d$ has distance at least $1/d$ to the nearest integer. Apply the odd-denominator case at $k+v$ to $x_{k+v}$ and the fractional part of $a/d$, then divide by $2^v$.

Finally suppose $d=1$ and write $K=k+v$. For either $z=x_K$ or $z=1-x_K$, the series bound $F(z)\le (K+2)z+2^{-K-1}$ follows by bounding the weights of the first $K+2$ bits by $K+2$ and summing the excess weights on later bits. Hence $1\le Kz+F(z)\le(2K+2)z+2^{-K-1}$, so $z\ge1/[4(K+2)]$. The distance from $2^v x_k$ to the integer $a$ is at least the smaller of these two $z$ values, proving (3).

For instance if $\ell\le B\log_2 d$ for a fixed $B$, then the exponential factor in (3) is at most $d^B$. For general odd denominators the period may be much longer. These exclusions of close rational approximants do not rule out every irrational tail.

## 6. What this leaves open

The conclusion restricts the possible **levels** of events. It does not bound the number of starts served by a single level. In particular, the sparsity of possible endings neither supplies an ending for a prescribed start nor prevents an infinite aperiodic path from avoiding all of them. A proof of universal termination still needs a mechanism forcing a hit.
