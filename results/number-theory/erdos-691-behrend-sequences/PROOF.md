# An arithmetic series for Behrend sequences

A Behrend sequence is a set of positive integers whose multiples have natural density one. The series below uses the rank of each member to limit the size of the quotients that enter the calculation. Every fixed positive power of the rank suffices. For nondecreasing cutoffs the power condition is also necessary for the test to work for all sets.

## 1. The test

Write $A=\{a_1<a_2<\cdots\}$. If $1\in A$, the answer is yes. Otherwise form two finite sets at each index $j$,

$$
 B_j=\{a_i:i<j\},\qquad
 Q_j=\left\{\frac{a_i}{\gcd(a_i,a_j)}:i<j\right\}.
$$

For any finite set $B$ of positive integers define

$$
 H_L(B)=\sum_{\substack{1\le m\le L\\ b\nmid m\ \text{for all }b\in B}}\frac1m,
 \qquad h_L=H_L(\varnothing).
$$

Only entries of $B$ at most $L$ matter. The denominator $H_L(B_j)$ includes the term $1$. A redundant generator, divisible by a previous one, gives $H_L(Q_j)=0$.

**Theorem 1.** Suppose $L_j$ are positive integers and $L_j\ge j^\epsilon$ eventually for some fixed $\epsilon>0$. For $1\notin A$, the set $A$ is Behrend if and only if

$$
 \boxed{\displaystyle\sum_j \frac{H_{L_j}(Q_j)}{a_j H_{L_j}(B_j)}=\infty.}
$$

For example, one can take $L_j=\lceil\sqrt j\rceil$. One can also take $L_j=j$. The test applies to a finite set or the empty set, with the series then finite. It uses no least common multiple of a family of generators.

**Theorem 2.** Suppose $L_j$ is nondecreasing and

$$
 \liminf_{j\to\infty}\frac{\log L_j}{\log j}=0.
$$

Then there is a set consisting only of numbers $2p$, with $p$ an odd prime, for which the displayed series diverges. Its multiples are all even. Thus the power condition of Theorem 1 is sharp among nondecreasing cutoffs for this series.

## 2. Finite avoidance probabilities

For a finite $B$, let $D(B)$ be the natural density of integers divisible by no member of $B$. It exists by periodicity. To calculate this density probabilistically, take independent nonnegative integer variables $V_p$ for the primes with

$$
 \Pr(V_p\ge k)=p^{-k}\quad(k\ge0).
$$

Say that $b$ divides the random prime powers when $V_p\ge v_p(b)$ for each $p\mid b$. The Chinese remainder theorem gives exactly $D(B)$ for the probability of avoiding $B$. Indeed, it suffices to truncate each exponent at its largest required value and use uniform residues modulo the corresponding prime powers.

Two events decreasing in the coordinates of a finite independent family have intersection probability at least the product of their probabilities. For one coordinate, two bounded decreasing functions $f,g$ have nonnegative covariance, since

$$
 2\operatorname{Cov}(f(V),g(V))=
 \mathbb E[(f(V)-f(V'))(g(V)-g(V'))]\ge0
$$

for an independent copy $V'$. Conditioning on the last coordinate and applying induction proves the assertion for several coordinates. The conditional means are again decreasing.

Here is an elementary estimate for the normalizing product

$$
 Z_Y=\prod_{p\le Y}(1-1/p)^{-1}
 \quad\text{for integers }Y\ge2.
$$

We have $\log Y\le Z_Y\le C_0\log Y$ for an absolute $C_0$. The lower bound follows by expanding the product and keeping all integers through $Y$. For the upper bound put $\sigma=1+1/\log Y$. Then

$$
 \sum_{p\le Y}\frac{\log p}{p}
 \le\frac{2}{Y}\sum_{p\le Y}\lfloor Y/p\rfloor\log p
 \le\frac{2\log(Y!)}Y\le 2\log Y.
$$

Also $1-p^{1-\sigma}\le(\sigma-1)\log p$. Thus

$$
 \log\prod_{p\le Y}\frac{1-p^{-\sigma}}{1-1/p}
 \le\frac1{\log Y}\sum_{p\le Y}\frac{\log p}{p-1}\le4.
$$

The remaining factor $\prod_{p\le Y}(1-p^{-\sigma})^{-1}$ is at most $\zeta(\sigma)\le1+\log Y$. This proves the estimate.

## 3. A relative estimate with a short cutoff

**Lemma.** Let $|B|\le j$ with $j\ge1$. For any positive integer $L$, put $Y=\max(2j,L)$. Then

$$
 \frac{H_L(B)}{2Z_Y}\le D(B)\le\frac{H_L(B)}{h_L}.
$$

In particular, when $L\ge j^\epsilon$, the lower bound is at least $c_\epsilon H_L(B)/h_L$ for some $c_\epsilon>0$, uniformly in both $j$ and the sizes of the elements of $B$.

**Proof.** Let $B'=B\cap[1,Y]$ and $U=\prod_{p\le Y}p^{V_p}$. If all prime factors of $m$ are at most $Y$, then $\Pr(U=m)=1/(mZ_Y)$. This applies to every $m\le L$. Therefore

$$
 \Pr(U\le L)=h_L/Z_Y,\qquad
 \Pr(U\le L,\ U\text{ avoids }B')=H_L(B)/Z_Y.
$$

Both events in the intersection are decreasing. Their positive correlation gives $D(B')\le H_L(B)/h_L$. The intersection alone gives $D(B')\ge H_L(B)/Z_Y$.

The probability of avoiding $B\setminus B'$ is at least $1-j/Y\ge1/2$ by the union bound. This avoidance event is also decreasing in the full finite list of relevant prime coordinates. Thus

$$
 D(B')/2\le D(B)\le D(B').
$$

This proves the lemma, since $Z_Y\ll\log Y\ll_\epsilon 1+\log L\ll h_L$ when $L\ge j^\epsilon$.

## 4. Proof of Theorem 1

Assume $1\notin A$. Each finite $D(B_j)>0$ because the residue $1$ avoids all previous generators. Among the multiples $a_j m$ of $a_j$, the condition $a_i\mid a_j m$ is exactly $a_i/\gcd(a_i,a_j)\mid m$. Hence the density lost on adding $a_j$ is $D(Q_j)/a_j$. The fraction lost is

$$
 t_j=\frac{D(Q_j)}{a_j D(B_j)},\qquad
 D(B_{j+1})=D(B_j)(1-t_j),\qquad 0\le t_j<1.
$$

For an infinite sequence the limit of these avoidance densities is zero exactly when $\sum_j t_j$ diverges. This follows from $1-t\le e^{-t}$ in one direction and $-\log(1-t)\le2t$ for $0\le t\le1/2$ in the other.

For completeness, the limit is zero exactly when $A$ is Behrend. This is the density-one case of the finite approximation theorem of Davenport and Erdős. If the limit is zero, every finite collection of generators gives a lower bound for the lower density of all the multiples, and the bounds approach one.

Conversely, suppose the limit is $d>0$. For $s>1$, give each positive integer $m$ probability $m^{-s}/\zeta(s)$. By the Euler product, the prime exponents are independent with tails $p^{-sk}$, which are at most $p^{-k}$. Coupling each coordinate by a common uniform variable shows that every finite avoidance event has probability at least $d$ under this law. By continuity from above the same holds for avoiding all of $A$.

A set of natural density zero has probability tending to zero under this law as $s\downarrow1$. Indeed, if its counting function $F(x)$ is at most $\eta x$ for $x\ge T$, its unnormalized mass is

$$
 s\int_1^\infty F(x)x^{-s-1}\,dx
 \le O_T(1)+\eta s/(s-1)\qquad(1<s\le2).
$$

Divide by $\zeta(s)\ge1/(s-1)$ and let $\eta$ decrease to zero. Thus the complement of the multiples cannot have density zero when $d>0$.

Finally apply the lemma to $Q_j$ and $B_j$ with the same $L=L_j$. For all sufficiently large $j$,

$$
 c_\epsilon\frac{H_{L_j}(Q_j)}{a_jH_{L_j}(B_j)}
 \le t_j\le
 c_\epsilon^{-1}\frac{H_{L_j}(Q_j)}{a_jH_{L_j}(B_j)}.
$$

These inequalities include zero numerators. They give the claimed equivalence. A finite set without $1$ always leaves a positive density uncovered.

## 5. Proof of Theorem 2

We use the consequence

$$
 \sum_{p\le x}\frac1p=\log\log x+O(1)\qquad(x\ge 3)
$$

of the bounds for $Z_{\lfloor x\rfloor}$. Indeed the terms of order two and higher in the logarithm of that product have bounded total sum.

Build an increasing list of odd primes in finite blocks. Use $a_i=2p_i$ for the primes on the list. At every stage let $P$ be the finite set of primes already chosen and put

$$
 \rho=\prod_{p\in P}(1-1/p)>0.
$$

For any positive integer $L$ one has

$$
 H_L(P)\ge \rho h_L.
$$

To see this, write each integer through $L$ as $uv$, where $u$ has all its prime factors in $P$ and $v$ avoids $P$. The unrestricted sum of $1/u$ is $1/\rho$, so $h_L\le H_L(P)/\rho$.

For an integer $N$, put $T=\max(\{2,L_N\}\cup P)$. Along a subsequence $N\to\infty$ the ratio $\log T/\log N$ tends to zero, with the current $P$ fixed. The reciprocal sum of the primes in $(T,N]$ is therefore unbounded. Choose $N$ so that this sum is at least $2/\rho$. Append all the primes in $(T,N]$ as the next block.

For a new prime $p_j$, its index satisfies $j\le N$ because all chosen primes so far are distinct and at most $N$. Thus $L_j\le L_N\le T$. For this sequence $Q_j$ consists of the previous primes. No prime in the current block affects $H_{L_j}(Q_j)$, since each exceeds $T$. Consequently

$$
 \frac{H_{L_j}(Q_j)}{2p_jH_{L_j}(B_j)}
 \ge\frac{H_{L_j}(P)}{2p_j h_{L_j}}
 \ge\frac{\rho}{2p_j}.
$$

Each block contributes at least one to the series. Repeating the construction proves divergence, although no odd integer is covered.

## 6. Interpretation

For pairwise coprime generators $Q_j=B_j$, so the test reduces to divergence of $\sum_j1/a_j$. In general, the two harmonic sums measure the effect of common factors. At rank $j$ only earlier generators at most $L_j$ and earlier quotients at most $L_j$ enter the two sums. This gives a relative estimate for each loss even when the remaining density is very small.

The classical approximation result used for comparison appears as equation (1.3) in R. R. Hall and G. Tenenbaum, [*On Behrend sequences*](https://tenenb.perso.math.cnrs.fr/PPP/Behrend.pdf), Math. Proc. Cambridge Philos. Soc. **112** (1992), 467–482. Sections 2–5 include the arguments needed here.
