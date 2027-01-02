# A subexponential bound on the large values of a Fourier sum

Use the notation and the two offset conditions from [the local cost lemma](local_cost.md). Define
$$
 f_{v,u}(z)=\sum_{a\text{ odd}\bmod 2^v} w_v(u,a)e(az/2^v),\qquad
 e(x)=\exp(2\pi i x).
$$
All logarithms are binary.

**Theorem.** Along any sequence of offsets satisfying those conditions, and for every $\epsilon_v\to0$ with $\epsilon_v\ge0$,
$$
 \#\{z\bmod 2^v: |f_{v,u}(z)|\ge 2^{-\epsilon_v v}\}\le 2^{o(v)}. \tag{1}
$$
This is used for the **carry** at an internal cut of a pair of words. No restriction is needed on the earlier or later digits of the words at this stage.

## 1. A weighted relation among frequencies

Suppose (1) fails. Along a subsequence at least $2^{2\xi v}$ such $z$ occur, for fixed $0<\xi<1/2$. Choose positive integers $p\to\infty$ slowly enough that $p\epsilon_v\to0$. Then $\sum_z |f_{v,u}(z)|^{2p}\ge 2^{\xi v}$. Since $w_v(u,-a)=w_v(u,a)$, this Fourier sum is real. By orthogonality the sum of the $2p$-th powers is $2^v$ times
$$
 W=\sum_{a_1+\cdots+a_{2p}=0\bmod2^v}\ \prod_{l=1}^{2p} w_v(u,a_l),
$$
with all frequencies odd. Thus $W\ge2^{-(1-\xi)v}$. Use these products divided by $W$ as the joint law of $(a_1,\ldots,a_{2p})$. It is exchangeable. Define cost to be $C(a)=-\log w_v(u,a)$. We have
$$
 \sum_l\mathbb E C(a_l)-\mathsf H(a_1,\ldots,a_{2p})=-\log W\le(1-\xi)v. \tag{2}
$$

We must control errors when the number of frequencies grows. The uniform estimate $\sum_a w_v(u,a)\le 2^{o(v)}$ follows from [the block sum estimate](dilation.md). By slowing $p$ further choose it so $p\log^+(\sum_a w_v(u,a))=o(v)$. The entropy bound against these weights gives, for any law on odd frequencies,
$$
 \mathbb E C(a)-\mathsf H(a)\ge-\log\sum_a w_v(u,a).
$$
Thus the sum of the marginal cost deficits in (2) is bounded below by $-o(v)$. Subadditivity and exchangeability give $\mathbb E C(a_1)-\mathsf H(a_1)=o(v)$, so [the local cost lemma](local_cost.md) applies to each identical marginal.

For each **fixed** $q$, the first $q$ coordinates have
$$
 D_q=\sum_{l\le q}\mathsf H(a_l)-\mathsf H(a_1,\ldots,a_q)=o(v).
$$
Indeed the corresponding difference on all $2p$ coordinates is at most $(1-\xi)v+o(v)$ by (2). It dominates $\lfloor2p/q\rfloor D_q$ by grouping disjoint sets of $q$ coordinates. On the other hand for $S_q=\sum_{l\le q}a_l\bmod 2^v$,
$$
 \mathsf H(S_q)\le (1-\xi)v+o(v). \tag{3}
$$
This follows because $S_q$ is a function both of the first $q$ coordinates and of the others, so its entropy is bounded by the mutual information between the groups. This mutual information is at most the full difference just bounded.

## 2. Sums of sufficiently many coordinates

We show that for a suitable **fixed** $q$, $\mathsf H(S_q)\ge(1-\xi/2)v$ for large $v$, a contradiction. Read the digits of the $q$ frequencies from low to high. For a fixed integer $s$ and random block start, consider the conditional distribution of the next $s$ bits of one coordinate given its own earlier digits. For large enough fixed $s$, the probability that this distribution has an atom larger than $1/2$ is arbitrarily small in the upper limit as $v\to\infty$. Indeed on this event the observed information is less than one with conditional probability at least $1/2$. Apply the information statement of [the local cost lemma](local_cost.md), choosing $s$ with $\tau s>1$ and ignoring boundary blocks.

Choose $s$ so the preceding probability has upper limit below $\xi/100$. Choose a fixed block length $r>s$ with $(s+1)/r<\xi/16$. Partition the digits into full blocks of length $r$ with an initial shift uniform among $0,\ldots,r-1$, allowing shorter boundary pieces. For each full block and joint past, form the product of the $q$ individual conditional laws on this block given each coordinate's **own** past. The expected fraction of marginals of this product with an atom exceeding $1/2$ in their low $s$ bits is at most $\xi/100+o(1)$ in the upper limit, averaging the shift, full blocks and pasts. Each admissible full block start occurs once across the $r$ shifts, and boundary omissions have asymptotically zero proportion. Hence the fraction of cases with fewer than half the marginals satisfying the desired atom bound is at most $\xi/50+o(1)$.

For the other products, form the sum modulo $2^r$. Each character nontrivial on the subgroup $2^s\mathbb Z/2^r$ has expectation of modulus at most some fixed $\rho_{r,s}<1$ under each of at least $q/2$ marginals. In fact modulus one would require the support to lie in a coset of the kernel of that character, hence in one class modulo $2^s$. The uniform gap follows by compactness, since the low-bit atom bound is closed and the group finite. Independence gives modulus at most $\rho_{r,s}^{q/2}$ for the sum at each such character. For a sufficiently large fixed $q$ Fourier inversion makes this sum law as close as desired to its average under translation by the subgroup, uniformly in the chosen product. By continuity its entropy is at least $r-s-1$, since the subgroup average is uniform inside each occupied coset.

Finally, the actual joint conditional law of the block given the joint past can be substituted for the product at an average entropy cost $o(1)$ per block. Indeed the expected relative entropies of these laws against those products sum over the partition to $D_q=o(v)$ by the chain rule, including the boundary pieces. Thus their average distance in total variation tends to zero by the relative entropy inequality, and entropy of the sum is uniformly continuous for these fixed finite groups. The carry into the block is fixed by the joint past and only translates the sum law. Conditioning on the full joint past instead of just the sum's past can only lower entropy. Summing over blocks and averaging the partition gives
$$
 \liminf \mathsf H(S_q)/v\ge (1-\xi/50)(r-s-1)/r>1-\xi/2.
$$
This contradicts (3) and proves (1).
