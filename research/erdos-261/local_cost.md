# Local Fourier costs at offsets with ordinary low digits

This is the first step of an [upper bound for endpoint residues](endpoint_order.md). We give precise counting conditions on the offsets. Neither randomness along an orbit nor independence of successive offsets is assumed. All logarithms are binary.

Use the weights
$$
 w_v(u,a)=\prod_{j=1}^v \cos^2(\pi(u+j)a/2^j),\qquad
 C_j=-\log \cos^2(\pi(u+j)a/2^j).
$$
A zero factor has infinite cost. For an interval $I$ write $C(I)=\sum_{j\in I} C_j$. Digits of a frequency $a$ are exposed in order starting at the least significant digit. Step $j$ exposes bit $j-1$.

## 1. A list of exceptional multipliers

There are an absolute $\theta>0$ and sets $E_L\subset\mathbb Z/2^L$ of cardinality at most $2^{3L/4}$ for all sufficiently large $L$, with the following properties. We may take the whole space at finitely many small lengths. Let $h\ge L$ and suppose
$$
 u+h\bmod 2^L\notin E_L.
$$

* If $h=L$, no odd $a$ satisfies $C([1,L])\le\theta L$.
* For every $0\le D\le\min(\lfloor L/8\rfloor,h-L)$, fix the low $h-L-D$ bits of $a$. Among frequencies satisfying $C([h-L+1,h])\le\theta L$, there is **at most one choice** of the next $D$ bits.

Here is a construction. For $j\ge1$ put
$$
 A_j=a/2^j\bmod1,\qquad B_j=(u+j)a/2^j\bmod1.
$$
The map from level $j$ to $j-1$ on this torus is $(A,B)\mapsto(2A,2B-2A)$ modulo 1. If $B_j,B_{j-1}$ are both within $\epsilon$ of integers then $A_{j-1}$ is within $3\epsilon$ of an integer. In fact $2B_j-B_{j-1}=A_{j-1}\bmod1$. Take $\epsilon=1/100$.

If the length-$L$ cost is at most $\theta L$, all but $O(\theta L)$ of the $B_j$ in it are within $\epsilon$ of integers, with an absolute constant from the cost outside this interval. Both coordinates are therefore small in centered representatives at all but $O(\theta L+1)$ levels. In the centered square $[-1/2,1/2)^2$ write the backward map as multiplication by
$$
 T=\begin{pmatrix}2&0\\-2&2\end{pmatrix}
$$
followed by subtraction of an integer vector. That vector lies in a fixed finite set and vanishes when both coordinates are within $3\epsilon$ of zero. Thus in $L$ steps there are at most $2^{L/32}$ possible sequences of subtracted vectors for small enough fixed $\theta$ and large $L$. This follows by bounding the number with at most $\xi L$ nonzero entries by $\sum_{s\le\xi L}\binom Ls M^s$ for constant $M$, whose exponential rate tends to zero with $\xi$.

For a fixed sequence, the possible initial points at level $h$ lie in a translate of $T^{-L}[-1/2,1/2)^2$. Its coordinate widths are at most $(L+1)2^{-L}$, since $T^{-L}=2^{-L}\left(\begin{smallmatrix}1&0\\L&1\end{smallmatrix}\right)$. After reduction modulo 1 this meets $O((L+2)^2)$ squares of the dyadic grid of side $2^{-L}$. Consequently there is a list of at most $2^{L/16}$ pairs of $L$-bit words, independent of $h,u$, containing the top $L$ bits of
$$
 (a\bmod 2^h,\ (u+h)a\bmod2^h)
$$
whenever the stated cost is small.

For the first property put all ratios of the second word to the first odd word on the exceptional list. For the second, if two frequencies with the same fixed prefix differ in the next $D$ digits, write $X,Y$ for the differences of their two coordinates as integers modulo $2^h$, after dividing both differences by $2^{h-L-D}$. These agree with differences of the top $L+D$ bits because the discarded lower bits agree in each coordinate. Then $\nu_2(X)<D$ and $Y\equiv(u+h)X\pmod {2^{L+D}}$. Hence $X,Y$ determine $u+h\bmod 2^L$. Enumerate two pairs from the list with $D$ extra bits on each of the four words, and include all such possible residues. The number added is at most
$$
 (L+1)2^{L/8+4\lfloor L/8\rfloor}.
$$
Together with the first list this is at most $2^{3L/4}$ for large $L$. This proves both properties.

## 2. A condition on a sequence of offsets

Consider a sequence $v\to\infty$ and offsets $u=u_v$. Allow a length $B=B_v$ with $\beta v\le B\le v$ for fixed $\beta>0$. Assume the following two conditions.

1. For all sufficiently large $v$, for every $0\le h\le v$ and $B/2\le L\le B$, the residue of $u+h$ modulo $2^L$ is outside $E_L$.
2. As $R\to\infty$, the upper limiting fraction of $1\le h\le v$ for which $u+h\bmod2^L\in E_L$ for some $R\le L\le B$ tends to zero.

Only the low $B$ bits are used. [The application](endpoint_order.md) checks these conditions on many consecutive shifts. Let $\pi_v$ be probability laws supported on odd frequencies $a\bmod 2^v$ such that
$$
 \mathbb E_{\pi_v} C([1,v])-\mathsf H(\pi_v)=o(v). \tag{1}
$$
Here $\mathsf H$ is Shannon entropy in bits. In particular only finite-cost frequencies are used.

**Local cost lemma.** There is $\tau>0$, independent of the laws, such that for a uniformly chosen $h\in[1,v]$ independent of $a\sim\pi_v$,
$$
 \lim_{R\to\infty}\limsup_{v\to\infty}
 \mathbb P\big(h\ge R,\ C([h-R+1,h])\le\tau R\big)=0. \tag{2}
$$
The same conclusion holds for the information of this block given its earlier bits, with a possibly smaller threshold. We take limits along the specified sequence.

## 3. Comparing information with cost on many intervals

Let $I_j$ be minus the logarithm of the conditional probability of the observed bit given all preceding bits, and $I(J)=\sum_{j\in J} I_j$. Its expectation on the whole word is $\mathsf H(\pi_v)$. For any interval $J$ of length $l$, conditional on any prefix preceding it, we have
$$
 \mathbb E\left(2^{I(J)-C(J)}\mid\text{prefix}\right)\le U(l),\qquad
 \log U(l)=o(l). \tag{3}
$$
Indeed the probabilities cancel and the remaining sum of products of cosine squares over the block completions is at most the unshifted sum. The translated block inequality and uniform subexponential bound are proved in [Section 1 of the dilation note](dilation.md). This also shows that $\mathbb E(I(J)-C(J))_+\le \log U(l)+O(1)$, by the exponential tail. We take $U(l)\ge1$.

Here is a useful maximal form. For any fixed $\eta>0$, outside an event of upper limiting probability tending to zero as $R\to\infty$, for **every** $R\le L\le v$ and every subinterval $J\subset[\max(1,h-2L+1),h]$,
$$
 C(J)\le I(J)+\eta L. \tag{4}
$$
To see this partition $[1,v]$ into blocks of fixed length $r$ with a possible last shorter block. At the final position of each block $Q$ place mass
$$
 (C(Q)-I(Q))_++(I(Q)-r)_+.
$$
The expected total mass divided by $v$ has upper limit $o_{r\to\infty}(1)$ by (1), (3) and $\mathbb P(I(Q)>r+s)\le2^{-s}$, since at most $2^r$ words are possible. For the first term use that the sum of the signed differences has expectation $o(v)$ and the negative parts have the bound from (3).

For any given realization, the fraction of $h$ with mass greater than $\eta L/2$ on $[h-2L,h+r]$ for some $L\ge R\ge r$ is $O(1/\eta)$ times the total mass divided by $v$. Indeed select a longest such interval, delete all intersecting intervals and repeat. The selected intervals are disjoint, and the tripled intervals cover every deleted one. Their total length is bounded by a constant times the total mass divided by $\eta$. Intervals may extend outside $[1,v]$, with mass zero there. For each remaining $h$ cover $J$ by the blocks it meets. At most two boundary blocks cost an extra $2r$ in information beyond their placed masses. This proves (4) when $R\ge4r/\eta$, by first choosing $r$ large.

## 4. A low-cost block would extend back to the beginning

The second property of Section 1 implies a probability bound. For fixed $h,L,D$ satisfying its hypotheses, the event of cost at most $\theta L$ on the final $L$ positions and information greater than $\eta L$ on the immediately preceding $D$ positions has probability at most $2^{-\eta L}$. Conditional on the earlier prefix the latter $D$ positions have just one possible word on the event, and its conditional probability is below $2^{-\eta L}$.

Put $M=\lceil B/2\rceil$. For the random end $h$, we may assume that the preceding probability exception never occurs for any $R\le L\le M$ and any allowed $D$ at this end. The error is at most $\sum_{L\ge R}(L+1)2^{-\eta L}$. At length $M$ require the same simultaneously at **every** end through $v$, at additional cost $v(M+1)2^{-\eta M}$. By the offset conditions and (4), we can also require the following with total upper limiting error tending to zero as $R$ increases.

* The offset $u+h$ avoids $E_L$ for every $R\le L\le B$.
* Every end avoids its exceptional list at length $M$.
* Inequality (4) holds at $h$ for all indicated subintervals.

Suppose the last $R$ steps at $h$ cost at most $\theta R/4$. Grow their length $L$ towards $\min(h,M)$, increasing by $D=\min(\lfloor L/8\rfloor,h-L,M-L)$ each time. At each step with current cost at most $\theta L$ the added information is at most $\eta L$, so by (4) the added cost is at most $2\eta L$. The sum of the earlier lengths up to any current length is at most 12 times the current length for sufficiently large $R$, by geometric growth before the last truncated step. Choose $\eta$ so small that throughout this construction the cost is at most $\theta L/2$. If the start is reached, the first property of Section 1 is contradicted since $a$ is odd.

Otherwise we have a block of length $M$ ending at $h$ with cost at most $\theta M/2$. Slide this block back by $D=\min(\lfloor M/8\rfloor,h'-M)$ from each current end $h'$ until the first $M$ positions are covered. At each slide the preceding information is at most $\eta M$ while the current cost is at most $\theta M$. Use (4) at the original end with $L=v$ to bound the added cost by $\eta(M+v)$. There are at most $10v/M+1$ slides for large $M$. As $M\ge\beta v/2$, we can choose $\eta$ in advance small enough in terms of $\beta,\theta$ that all these additions cost at most $\theta M/2$ together. Discarding positions at the right never increases cost. The first property at end $M$ now gives the same contradiction.

This proves (2) with $\tau=\theta/4$. Applying (4) once more gives the information version, for example with $\tau=\theta/8$. The estimates hold for arbitrary laws subject to (1). They concern Fourier frequencies, independently of any proposed digits in a finite representation.
