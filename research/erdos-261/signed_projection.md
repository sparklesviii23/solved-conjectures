# An entropy bound for the two coordinates of a frequency

This lemma is used for [signed digits](signed.md). All logarithms are binary. Entropy is written $\mathsf H$. The relative entropy and conditioning inequalities below follow from the chain rule and concavity of the logarithm.

Write $\mathbb T=\mathbb R/\mathbb Z$ and use representatives in $[0,1)$ for floors. Consider the map
$$
 T(A,B)=(2A,2B-2A)\bmod1.
$$
Let $(Z,\lambda)$ be any law invariant under $(Z,\lambda)\mapsto(TZ,\lambda-1)$, where $Z=(A,B)\in\mathbb T^2$ and $\lambda$ is a compatible sequence of residues modulo all powers of two. In particular every $\lambda_r=\lambda\bmod 2^r$ is uniform. Set
$$
 W_r=(X_r,Y_r)=(\lfloor2^r A\rfloor,\lfloor2^r B\rfloor),\qquad
 V_r=Y_r-\lambda_r X_r\bmod 2^r .
$$

**Lemma.** There is an invariant function $h_*(Z)\in[0,2]$ with the following properties. On conditioning on any positive-probability invariant event defined by $h_*$, the mean of $h_*$ is the entropy of the choice of a preimage $Z$ given $TZ$ under the restricted law. Moreover
$$
 \limsup_{r\to\infty}\frac1r\mathsf H(W_r\mid V_r,\lambda_r)
 \le \mathbb E (h_*-1)_+. \tag{1}
$$
This allows dependence of the multiplier on the torus coordinates.

## 1. Information in the grid cells

Write $M=\left(\begin{smallmatrix}2&0\\-2&2\end{smallmatrix}\right)$. Use the finite alphabet of vectors $d(Z)=MZ-TZ$ in the indicated representatives, and let $D_r$ be the word $d(Z),d(TZ),\ldots,d(T^{r-1}Z)$. A word determines a translate of $M^{-r}[0,1)^2$ containing $Z$. Its coordinate widths are at most $(r+1)2^{-r}$. Hence $D_r$ leaves at most a polynomial in $r+1$ possible values of $W_r$.

Conversely, inside a single square of $W_r$ the floors of the two coordinates of $M^i Z$, $1\le i\le r$, determine $D_r$. The lines of discontinuity there number $O((r+1)^2)$, since $M^i=2^i\left(\begin{smallmatrix}1&0\\-i&1\end{smallmatrix}\right)$. Their arrangement has only polynomially many regions, edges and vertices. Thus a cell of $W_r$ leaves polynomially many words. These two observations give an entropy difference $O(\log(r+1))$ even with any common conditioning. The infinite word determines $Z$.

We include the information argument to specify how nonergodic laws are handled. For the stationary torus process let
$$
 I_s=-\log\mathbb P(d(Z)\mid d(TZ),\ldots,d(T^s Z)),
$$
evaluated on the observed symbol. The conditional probabilities of each symbol converge in $L^2$ to the probabilities given the entire future. Indeed the orthogonal projections onto increasing closed subspaces converge to projection onto the closure of their union, by the Pythagorean identity. The information variables converge in $L^2$ to $I_\infty$, since the probability of information larger than $t$ is at most the alphabet size times $2^{-t}$, including for the limit. The limit conditions on $TZ$.

By the chain rule,
$$
 -r^{-1}\log\mathbb P(D_r)
 =r^{-1}\sum_{i=0}^{r-1} I_{r-1-i}(T^i Z).
$$
Replacing each $I_s$ by $I_\infty$ changes this by $o(1)$ in $L^2$. The new averages converge in $L^2$ to the projection $h_*$ of $I_\infty$ onto the invariant functions. For completeness, with $U f=f\circ T$ an isometry, the averages converge to zero on the range of $1-U$ by telescoping and on its closure by approximation. The orthogonal complement consists of the fixed vectors of $U^*$, which are exactly those of $U$ by equality in Cauchy–Schwarz. This proves the claimed convergence. Invariant events are determined by $TZ$ up to null sets. Conditioning on any such event preserves the conditional preimage probabilities there. The conditional mean of $I_\infty$ given $TZ$ is bounded by 2, since there are four preimages. These facts give the stated properties of $h_*$ and the same information convergence on each restriction. In the latter assertion one can repeat the argument under the restricted law, since the invariant projection there is the restriction of $h_*$.

The information of the grid cell $W_r$ divided by $r$ also converges to $h_*$ in $L^1$. Indeed the expected absolute difference of the two unnormalized informations is at most the sum of the two conditional entropies, hence $O(\log(r+1))$.

## 2. Dependence on the multiplier

Work throughout this section under any of those restricted laws, which are still invariant. Write $h=\mathbb E h_*$. We have
$$
 \mathsf H(W_r)=rh+o(r),\qquad \mathsf I(W_r\,;\lambda_r)=o(r). \tag{2}
$$
To prove the second assertion, first condition the word $D_r$ on a **fixed** $\lambda_s$. Its total entropy drops by at most $s$. Expanding from the last symbol back to the first, the conditional entropies are the entropies of the first symbol given successively longer futures and $\lambda_s$. This uses the bijective translation on $\lambda_s$ under each step. Their Cesàro limit is therefore $h$. By monotone convergence of the conditioning subspaces the entropy of the first symbol given the entire future and $\lambda_s$ is $h$, for every $s$. In particular one may take $s=r$ for the word of length $r$. Each conditional entropy in that expansion is at least $h$. Thus $\mathsf H(D_r\mid\lambda_r)\ge rh$. The polynomial comparison gives (2).

## 3. Projection onto one residue

Restrict to a bin where $h_*\ge b$ for some $0\le b\le2$. Put $b'=\min(1,b)$. We claim
$$
 \liminf r^{-1}\mathsf H(V_r\mid\lambda_r)\ge b'. \tag{3}
$$
Only $b'>0$ requires proof.

Fix $\delta>0$. Outside a set of grid cells of total probability $o(1)$, the mass of the class of $W_r$ modulo $2^k$ in both coordinates is at most
$$
 2^{-bk+\delta r}\qquad(0\le k\le r). \tag{4}
$$
Here the mass refers to the current torus marginal. To see this first take $k$ a fixed positive fraction of $r$, up to rounding. Reading those low bits of $W_r$ amounts to taking the $k$-grid cell of $2^{r-k}Z\bmod1$. Apply the integer shear $(x,y)\mapsto(x,y-(r-k)x)$ to obtain $T^{r-k}Z$. The $k$-grid cells before and after the shear have polynomial mutual ambiguity. Their informations differ by $o(r)$ in $L^1$, by the same conditional entropy argument as before. Invariance and Section 1 show that the information after shearing is at least $bk-\delta r/2$ with probability tending to one. Use a fixed finite mesh of such $k$ including 0 and $r$, with increments at most $\delta r/5$ for large $r$. Monotonicity of the information on refinement gives (4).

Retain just the cells satisfying (4), with their original masses. Under the product of the torus marginal and an **independent** uniform multiplier, the projected subprobabilities $p_l(v)$ at multiplier $l$ satisfy
$$
 2^{-r}\sum_l\sum_v p_l(v)^2\le
 \sum_{k=0}^r 2^{k-r} 2^{-bk+\delta r}
 \le (r+1)2^{-b'r+\delta r}. \tag{5}
$$
In fact two distinct cells whose first entries differ with valuation $k<r$ collide with probability $2^{k-r}$ only if their second entries agree modulo $2^k$, and with probability zero otherwise. Equal first entries can collide only for identical cells. Use (4) for the other cell at each $k$.

For arbitrary sets $S_l$ of at most $2^{(b'-3\delta)r}$ projected residues per multiplier, (5) and Cauchy–Schwarz bound the product probability of the event that the cell was retained and $V_r\in S_{\lambda_r}$ by $\sqrt{r+1}\,2^{-\delta r}$. In the actual joining this event has probability $o(1)$ by (2). Indeed if an event has probabilities $p,q$ under the joining and product, relative entropy is at least $p\log(1/q)-1$ by grouping the event and its complement. The discarded mass is still $o(1)$ since it depends only on the cell. Take $S_l$ to be the residues of conditional probability greater than $2^{-(b'-3\delta)r}$ in the joining. The conditional information is at least $(b'-3\delta)r$ except with probability $o(1)$. Sending $\delta$ to zero proves (3).

Finally divide $[0,2]$ into finitely many bins of width at most $\eta$. Conditioning on this bin lowers the entropy of $V_r$ given $\lambda_r$. Apply (3) in each nonempty bin and let $\eta\downarrow0$. This gives a lower rate $\mathbb E\min(1,h_*)$. Subtract from the upper rate $\mathbb E h_*$ for $W_r$ given $\lambda_r$. As $V_r$ is determined by $W_r,\lambda_r$, the resulting bound is (1).

## 4. A finite-block consequence

Let $K$ be integral and let a real frequency $\theta$ have any probability law on integers plus one fixed fractional part. Put
$$
 A_j=\theta/2^j\bmod1,\qquad
 B_j=(K+j)\theta/2^j\bmod1,\qquad Z_j=(A_j,B_j).
$$
Expose the integer bits starting from the low end. In any consecutive block of $m$ steps starting at $j\ge1$, let $F$ be the entropy of its new bits conditional on the earlier bits. The index of a step is the number of bits exposed through it. Choose a step uniformly within the block independently of the frequency. Along any sequence $m\to\infty$ on which the law of $(Z_j,K+j)$ at this random step converges weakly on the torus times the compatible residues, its limit is invariant as above. Indeed one backward step takes $(Z_j,K+j)$ to $(Z_{j-1},K+j-1)$, changing the averaged law by at most two endpoints. We have
$$
 \limsup F/m\le\mathbb E(h_*-1)_+ . \tag{6}
$$

To see this take a fixed $r$. Split the block into full groups of $r$ and boundary pieces, averaging all $r$ starting shifts. For a group ending at $j$, the new bits form $X_r$ of $Z_j$, while
$$
 V_r=\lfloor(K+j)A_{j-r}\rfloor\bmod 2^r
$$
is known from the earlier bits, the common fractional part and the index. Thus the group entropy given the past is at most that of $W_r$ given $V_r$ and the index. After averaging, retain only the index information $\lambda_r=K+j\bmod 2^r$. Concavity of conditional entropy gives the bound $r^{-1}\mathsf H(W_r\mid V_r,\lambda_r)+o(1)$ for $F/m$ at the random step. The $O(r)$ boundary steps have no effect for fixed $r$.

On passage to the weak limit, cells touching their boundaries can be handled by passing jointly to a limit of the finite labels and points. The resulting label differs in each coordinate by at most one modulo $2^r$ from the floor label of the limiting point. The two errors determine the change in $V_r$ given $\lambda_r$. Adjoining those errors costs at most $\log 9$ bits in the entropy bound. Hence after taking the upper limit one can use the labels of the limiting law with an extra $\log(9)/r$. Now let $r$ increase and apply (1).
