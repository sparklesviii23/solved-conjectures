# Two entropy inequalities for signed digits

This is part of the [signed expansion argument](signed.md). It uses the [two-coordinate entropy bound](signed_projection.md) and the [local exceptional lists](local_cost.md). All logarithms are binary. Put
$$
 U(B)=\cos^2(\pi B),\quad P_d(B)=U(B)-d(1-U(B)),\quad
 C_d(B)=-\log |P_d(B)|.
$$
Here $0\le d\le 1/100$, with a smaller upper bound used later. The cost at a zero is infinite. Say that a position is active when $\|B\|_{\mathbb T}\ge1/100$. There is an absolute $c_0>0$ such that $C_d(B)\ge c_0$ at every active position, since $|P_d|\le\max(U,d)$.

Take $N=2^m$, $N\le K\le 2N$ and consecutive blocks of $m$ steps starting at step 1 with $K+j\le 3N$. Use the coordinates of [Section 4 of the entropy bound](signed_projection.md). The law of $\theta$ is arbitrary on integers plus **one fixed fractional part**. In the application the law is on a finite set and supported on words of finite cost. Write
$$
 a_i=\lfloor N A_{im}\rfloor,\quad x_i=m^{-1}\mathsf H(a_i)\qquad(i\ge0).
$$
Thus $a_0$ records the first $m$ fractional bits and $a_i$, $i\ge1$, records exactly the new integer bits of block $i$.

We will also need laws allowing a random fractional part $\{\theta\}=(a_0+s)/N$ for one fixed $0\le s<1$. In every entropy given the past, include $a_0$ among the earlier bits. This makes the fractional part known. The finite-block bound (6) in the entropy note holds verbatim, since the argument uses only that this part is known from the past. The definition of $x_0$ then allows positive values.

Choose one parameter $d_i$ per block $i\ge1$. For that block put
$$
 f_i=m^{-1}\mathsf H(a_i\mid a_0,\ldots,a_{i-1}),\qquad
 c_i=m^{-1}\mathbb E\sum_{j\text{ in block }i} C_{d_i}(B_j),\qquad
 D_i=c_i-f_i .
$$
We state inequalities on subsequential limits as $m\to\infty$ with finite limiting costs. Block indices may vary, subject to the level bounds above. For limits we keep the same notation. A lower bound on the number of active positions is always a condition on every word in the support.

## 1. Forward inequality

For a sufficiently small absolute $d_*>0$ the following hold.

1. If $0\le d_i\le d_*$ then $D_i\ge0$ in the limit.
2. If the limiting $d_i=d>0$ and at least $\eta m$ positions are active, then $D_i\ge\kappa(d,\eta)>0$ in the limit.
3. If $d_i\to0$ and $D_i\to0$, then every limiting torus law at a uniformly chosen step is a mixture of the point mass at $(0,0)$ and a particular invariant probability whose $B$-coordinate has density $2U(B)$.

**Proof.** Pass to a weak limit as in the entropy bound, including the compatible residues. Let $\nu$ be the torus marginal. Then $f_i$ is bounded above in the limit by $\int(h_*-1)_+\,d\nu$. The limiting cost is bounded below by the integral of $C_d$ for the limiting parameter $d$, by first truncating the costs at a fixed height.

We need an estimate for the restriction of $\nu$ to the invariant set $h_*>1$, normalized to a probability if it has positive mass. Denote the entropy of one preimage conditional on its image by $h$. By Section 1 of the entropy bound this is the restricted mean of $h_*$. The entropy of an $r$-step preimage conditional on its image is $rh$ by the chain rule, since each intermediate point is a function of its predecessor.

Define on continuous functions on the torus
$$
 Q_d g(z)=\tfrac12\sum_{Tz'=z}|P_d(B')|g(z'),\qquad z'=(A',B').
$$
The entropy inequality against the weights of the $r$-step preimages gives
$$
 h-1-\mathbb E C_d(B)\le r^{-1}\log\sup_z Q_d^r 1(z). \tag{1}
$$
In detail the total weight at the conditioning point is $Q_d^r1$, and the negative logarithm of the weight of an individual preimage is $r$ plus the sum of its costs. Apply the inequality that entropy minus expected negative log weight is at most the log of the sum of weights.

If $z=(A,B)$, the four preimages are given by
$$
 A'=(A+e)/2,\qquad B'=(B+A+u)/2\bmod1,\qquad e,u\in\{0,1\}.
$$
At $d=0$ the row sum is 1. The operator $Q_0$ is the kernel in [Section 2 of the decorrelation proof](dilation.md). That section proves uniform convergence of the iterates on characters to constants and computes the limiting marginal density $2U$ for $B$. Thus the kernel has at most one stationary law and it has that marginal. Existence also follows by taking a weak limit of Cesàro averages, since the operator preserves continuity.

For $d>0$ the row sum $R_d=Q_d1$ lies in $[1-d,1+d]$. It equals $1-d$ unless one of the two values $U(B')$ is below $d/(1+d)$. At these exceptional rows $B+A$ is close to an integer, in a neighborhood shrinking to zero with $d$. For any preimage of such a row $B'$ is close to 0 or $1/2$. Choose a continuous function $\psi$ on the circle, valued in $[0,1]$, equal to 1 near 0 and $1/2$, of integral below $1/16$ against $2U$. For all sufficiently small $d$, at such a row $Q_0\psi(z)=1$, viewing $\psi$ as a function of $B'$. Hence
$$
 R_d-1\le -d+2d\,Q_0\psi .
$$
For a fixed sufficiently large $r$, uniform convergence gives $\sum_{l=0}^{r-1} Q_0^{l+1}\psi\le r/8$. The telescoping identity
$$
 Q_d^r1-1=\sum_{l=0}^{r-1}Q_d^l(R_d-1)
$$
and continuity in operator norm for fixed $r$ give $\sup Q_d^r1\le1-rd/2$ for all sufficiently small positive $d$. In (1) this bounds the right side by $-c_1d$ for an absolute $c_1>0$.

On the set $h_*\le1$ the forward entropy bound contributes zero, leaving the full cost as deficit. The active set is closed, so its limiting mass is at least $\eta$ under the assumed activity bound. Splitting between the two restrictions proves the first two claims, for instance with $\kappa(d,\eta)=\eta\min(c_0,c_1d)$. At $d=0$ equality on the lower-entropy restriction requires $B=0$ almost surely. Invariance then gives $2A=0$ and hence $A=0$ almost surely. On the higher-entropy restriction equality in (1) for $r=1$ requires exactly the preimage probabilities of $Q_0$, by the equality case of the entropy inequality. This proves the third claim.

## 2. Inverse inequality

For a block $i\ge1$ write $l=(i-1)m$ and $h=im$. At level $h$, $B_h=(K+h)A_h\bmod1$. Given $a_i$ and $\lfloor N B_h\rfloor$, the possible values of $a_{i-1}$ are bounded in number by an absolute constant. In fact $A_h$ lies in an interval of length $1/N$ on which $(K+h)A_h$ varies by at most 3. Imposing the $B_h$ cell leaves at most five intervals of length at most $1/N^2$. The next $m$ bits of $A_h$ are precisely $a_{i-1}$.

Conditional on $a_i$, the bits $e_j$ in $A_j=(A_{j-1}+e_j)/2$ are known throughout the block. Use a real lift of the second coordinate initialized at $B_l\in[0,1)$, with subsequent lifts
$$
 B_j^\#=(B_{j-1}^\#+A_{j-1}+u_j)/2,\qquad u_j\in\{0,1\}.
$$
There is exactly one choice giving the observed $B_j$ modulo one. Reconstruct the same steps from initial values 0 for both coordinates, with the same bits. At step $l+k$ the errors in $A$ and the lift of $B$ are at most $2^{-k}$ and $(k+1)2^{-k}$. Thus the bits $u_j$ together with $a_i$ determine the terminal $B_h$ cell up to $O(m+1)$ choices.

Apply the conditional entropy inequality one bit at a time to $u_j$ given $a_i$ and preceding $u$ bits, using weights $|P_{d_i}|+\tau$ for the two reconstructed possibilities, with $\tau>0$. For fixed $\tau$ the accumulated error from using the true coordinates in the logarithms is $O_\tau(1)$ by the preceding bounds. Replacing the smoothed cost by the true cost increases the upper bound. The sum of the two weights before smoothing is $R_{d_i}(Z_{j-1})$. Letting $m\to\infty$ then $\tau\downarrow0$, one obtains
$$
 \limsup\left(m^{-1}\mathsf H(a_{i-1}\mid a_i)-c_i\right)
 \le\limsup m^{-1}\mathbb E\sum_{j\text{ in block }i}
                 \log R_{d_i}(Z_{j-1}). \tag{2}
$$
Here the row sums are uniformly at least $1-d_*$. The $O(\log(m+1))$ ambiguity at the end contributes zero in the limit.

Since $m f_i\le \mathsf H(a_i\mid a_{i-1})$, the entropy chain rule gives the inverse inequality
$$
 x_{i-1}-x_i\le D_i+\ell_i,\qquad \ell_i\le \log(1+d_i)\le 2d_i, \tag{3}
$$
where $\ell_i$ may be taken to be the limiting upper bound on the right of (2). In particular one may take $\ell_i=0$ for an untilted block.

## 3. When the loss in (3) can be removed

Let $E_r$ be the exceptional sets in [Section 1 of the local cost lemma](local_cost.md). Fix an absolute sufficiently large $r_0$ so $|E_r|\le 2^{3r/4}$ for $r\ge r_0$. Use the following condition on each of the two blocks $i-1,i$, with $i\ge2$.
$$
 \#\{j\text{ in block}: K+j\bmod2^r\in E_r\}
 \le4m\,2^{-r/8}\qquad(r_0\le r\le m/2). \tag{4}
$$
**Claim.** For every $\eta>0$ there is $b=b(\eta)>0$ such that the following holds for limiting inequalities, uniformly in the indices. Suppose that block $i-1$ has at least $\eta m$ active positions in every word, the two parameters are at most $b$ and the two limiting deficits are at most $b$. Then one can use $\ell_i=0$ in (3).

We first verify an exclusion needed for this claim. Consider any sequence of two such blocks obeying (4), with parameters tending to zero and both deficits tending to zero. The limiting torus law at a uniform step in the **second** block has no atom at $(0,0)$.

To prove this, use costs on the two blocks together, with their respective parameters. Denote by $I(J)$ the information of the observed bits of any interval $J$ given all their earlier bits, including $a_0$. The quantity is additive over successive intervals. The total expected cost minus expected information is $o(m)$. For every fixed width $r$, conditional on any earlier bits,
$$
 \mathbb E(2^{I(J)-C(J)}\mid\text{past})\le U_r+o(1),\qquad
 \log U_r=o_{r\to\infty}(r),\quad U_r\ge1. \tag{5}
$$
In this formula $C(J)$ is the total cost. The probabilities cancel in the conditional expectation. For zero parameters the translated sum is bounded by the unshifted one by nonnegativity of the Fourier coefficients of $U$. The translation from the fixed past can be real. The uniform bound for the unshifted sum is [inequality (2) of the decorrelation proof](dilation.md) at multiplier 1. For fixed $r$ the total perturbation is $O(2^r r\max(d_{i-1},d_i))$. This proves (5).

For any fixed $\xi>0$, with probability tending to one as first $m\to\infty$ and then $R\to\infty$, a uniform end $h$ in the second block has
$$
 C(J)\le I(J)+\xi L \tag{6}
$$
simultaneously for $R\le L\le 2m$ and all subintervals $J$ of the two blocks in $[h-2L+1,h]$. This is precisely the maximal argument of [Section 3 of the local cost lemma](local_cost.md). To spell out its limit order, tile the two blocks by pieces of fixed length $r$ plus a possible shorter final piece. At the end of each piece $Q$ put mass $(C(Q)-I(Q))_++(I(Q)-r)_+$. The expected total mass divided by $m$ has upper limit $O((1+\log U_r)/r)$ by (5), the total deficit and the tail bound $\mathbb P(I(Q)>r+s)\le2^{-s}$. A longest-interval disjoint selection and tripling bound the fraction of $h$ with mass over $\xi L/2$ in $[h-2L,h+r]$ for some $L\ge R\ge r$ by a constant times total mass divided by $\xi m$. Two boundary pieces cost at most an extra $2r$ beyond those masses. Choose $r$ large, then $R\ge4r/\xi$.

There is an absolute $\sigma>0$ such that cost at most $\sigma L$ at the last $L$ steps of a block ending at $h'$ allows at most one word for the immediately preceding $D\le L/8$ bits given their earlier past, provided $K+h'\bmod2^L\notin E_L$. Both portions must lie within the two blocks. Indeed the lists in Section 1 of the local cost lemma were made from a bound on the number of active positions. By $C_d\ge c_0$ there, a sufficiently small $\sigma$ gives the same lists. Two candidate frequencies have identical fractional parts and earlier bits, so their difference is an integer multiple of the relevant power of two. The discarded fractional parts of the two scaled coordinates agree in each comparison. The proof with differences of the top $L+D$ bits applies without change. More explicitly, on multiplying both coordinates at the end by $2^{L+D}$ before taking floors, their pairwise differences $X,Y$ are integers satisfying $Y\equiv(K+h')X\bmod 2^{L+D}$. If the earlier $D$ bits differ, $\nu_2(X)<D$ and the exceptional list would contain $K+h'$.

Consequently, except with probability at most $2^{-\xi L}$, a low-cost last $L$ steps at this end imply information at most $\xi L$ on the preceding $D$ steps. Use this at the random end for all $R\le L\le M=\lfloor m/4\rfloor$ and permitted $D$, and at every end at width $M$. The total probability exception is at most
$$
 \sum_{L\ge R}(L+1)2^{-\xi L}+2m(M+1)2^{-\xi M}.
$$
By (4) the random end avoids the exceptional lists in these widths outside probability $O(\sum_{L\ge R}2^{-L/8})$. At width $M$ there are no exceptional ends for large $m$.

Suppose cost over the last $R$ steps at the random end is at most $\sigma' R$, where $\sigma'>0$ will be small. Grow the length to $M$ by adding $\lfloor L/8\rfloor$ preceding steps each time, truncating only the last addition. While the cost is at most $\sigma L$ the added cost is at most $2\xi L$ by (6) and the information bound. The sum of the previous lengths up to any current length is at most 12 times the current length for large $R$. Thus the cost stays at most $(\sigma'+24\xi)L$. Next slide the window of width $M$ to the start of the first block in steps of $\lfloor M/8\rfloor$ or a final shorter distance. There are fewer than 100 slides for large $m$. Use (6) at the original end with $L=2m$. While the window costs at most $\sigma M$, each addition costs at most $\xi(M+2m)$. Choose $\sigma'$ then $\xi$ small enough in terms of $\sigma,\eta,c_0$ that
$$
 (\sigma'+24\xi)M+100\xi(M+2m)<\min(\sigma M,c_0\eta m).
$$
This bounds the total cost of **all** positions seen, including the entire first block, which contradicts its activity. We conclude that such a last $R$ steps has probability tending to zero in the successive limits. An atom at $(0,0)$ at the random end would give a fixed positive lower bound for each fixed $R$. Indeed the previous $R-1$ points are the successive images under the continuous map $T$, and costs are uniformly small in a neighborhood of the origin when the parameters tend to zero. This proves the exclusion.

To finish the claim, if it failed for arbitrarily small $b$, choose a diagonal sequence with the two parameters and deficits tending to zero and positive average log row sum in (2) for the second block. A positive average requires at least a fraction $1/2$ in expectation of rows with $R_d>1-d$, since $\log(1-d)+\log(1+d)\le0$. Here $d>0$ for such a failure. Their observed $B_j$ are within a distance tending to zero of 0 or $1/2$. This gives mass at least $1/2$ on those two coordinates in a subsequential limit. By Section 1 and the exclusion this limit has the continuous density $2U(B)$ in that coordinate. The contradiction proves the claim. In the diagonal choice a failure of a limiting inequality gives a strictly positive upper limit in (2), so one may choose actual blocks with positive average before passing to the diagonal sequence.

The role of (4) is confined to this last refinement. All constants in the claim are independent of the total number of blocks.
