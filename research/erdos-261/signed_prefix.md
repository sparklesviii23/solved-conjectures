# Making many signed prefixes at the same level

This supplies the initial data for [finite signed expansions](signed.md). Write $w_j=j2^{-j}$. Fix $n\ge1$ and $1\le a\le n+1$. Suppose there is no finite signed solution
$$
 a2^{-n}=\sum_{j>n} d_j w_j,\qquad d_j\in\{-1,0,1\}.
$$
For any finite signed prefix ending at $J$ denote its integer remainder by $r_J=2^J(a2^{-n}-\sum_{n<j\le J}d_jw_j)$.

**Lemma.** Put $N=2^m$. For all sufficiently large $m$, at a proportion at least $\rho>0$ of the integral levels $K\in[N,2N)$ one can find a family of signed prefixes whose remainders include
$$
 \Gamma=\left\{r+\sum_{l\in I}\epsilon_l2^l:\epsilon_l\in\{0,1\}\right\},
 \qquad I\subset\{0,\ldots,m-1\}.
$$
All its elements lie in $[1,(1-\delta)K]$ for a fixed $\delta>0$. The sets $I$ can be chosen so the upper limiting fraction of length-$R$ subintervals of $[0,m)$ disjoint from $I$ tends to zero as $R\to\infty$, uniformly among these choices of $K$.

## 1. Single changes at an earlier level

Start with the binary continuation $r_n=a$, $r_j=2r_{j-1}-jb_j$, taking a term whenever $2r_{j-1}\ge j$. An equality would solve the problem. Hence $1\le r_j\le j$ for $j>n$, by induction, including when $a=n+1$. The argument in [the empirical entropy estimate](empirical.md) applies from any fixed level with these strict bounds. It uses only integrality, the tail identity and strict positivity of the remainder and its complement. In particular at least $0.05N$ positions in $[N,2N)$ begin the pair 01 for large $m$. Indeed the lower limiting density of changes is at least $0.1100$, and the two directions of change differ in count by at most one.

At any such pair $i,i+1$, changing $(0,1)$ to $(1,-1)$ reduces the sum by $2^{-i}$ since $2w_{i+1}-w_i=2^{-i}$. This increases the remainder at $J\ge i+1$ by $2^{J-i}$.

Fix a large integer $D$. Take $J\in[N,2N-2m)$, and consider positions
$$
 i=J-m+d,\qquad 6\le d\le D+5 .
$$
For fixed $D$ and all sufficiently large $m$, at least $cN$ levels $J$ have at least $cD$ such pairs, for an absolute $c>0$. This follows by summing the counts over $J$ for each $d$, losing $O(m+D)$ boundary positions, then using the upper bound $D$ per level.

At one such $J$, single changes produce $r_J+2^{m-d}$. Keep at least half the indices on the same side of the test $r_J+2^{m-d}\le J$. In the case where this test fails for the retained indices, first increase the binary prefix integer ending at $J$ by one. If its trailing run of ones has length $h$, this increases the sum in units of $2^{-J}$ by
$$
 (J-h)2^h-\sum_{p=0}^{h-1}(J-p)2^p=J-2^{h+1}+2.
$$
There is a zero available since we have pairs 01. The complement $J+2-r_J$ doubles on each trailing one, so $2^h\le J+2-r_J<2^{m-d}+2$. Therefore $h\le m-d$ for large $m$. Discard the at most one $d$ for which $h=m-d$. No remaining pair overlaps the changed digits. In fact $h=m-d-1$ would make position $i+1$ the last zero, contradicting its digit 1. After the increment and the single change the remainder is positive and at most $3\cdot2^{m-d}+4<J$ for large $m$.

Thus in both cases a set of at least $c'D$ variants for some absolute $c'>0$ has remainders
$$
 b(J)+2^{-d}N\in[1,J]
$$
with the same integer $b(J)$. The variants indexed by $d$ each use just one change of a pair, and possibly the common prefix increment.

## 2. Continuing two variants

Take the strict binary continuation of each retained variant after $J$. No such continuation can hit zero by the hypothesis. Its fractional word $Y_d=\sum_{k\ge1} b^{(d)}_{J+k}2^{-k}$ satisfies
$$
 JY_d+\sum_{k\ge1}k b^{(d)}_{J+k}2^{-k}=b(J)+2^{-d}N.
$$
There are no ambiguous expansions because a constant tail would double a positive remainder or complement forever. In particular
$$
 Y_d-Y_e=pN/J+O(1/N),\qquad p=2^{-d}-2^{-e}\ne0 \tag{1}
$$
for two distinct retained indices. The absolute constant is uniform. Crucially, the principal term does not involve the digits selected earlier.

Choose an integer $b_0$ large and a small constant $\delta_0>0$, both independent of $D$. Set $k=m-b_0$, $K=J+k$. If the two corresponding remainders at $K$ both exceed $(1-\delta_0)K$, their fractional tails there both lie above $1-\delta_0-2/K$. Applying (1) at shift $k$ gives
$$
 \|2^k p N/J\|_{\mathbb T}\le\delta_0+C2^{-b_0}. \tag{2}
$$
For each fixed pair the fraction of $J$ in $[N,2N)$ meeting (2) is at most $C'(\delta_0+2^{-b_0})+o_D(1)$ with an absolute $C'$. Indeed the absolute derivative of $2^k p N/J$ lies between $|p|2^{-b_0}/4$ and $|p|2^{-b_0}$. There are $O(1+|p|2^k)$ intervals mapping within the indicated tolerance of an integer. Sum their lengths and add at most one grid point per interval beyond those lengths. This proves the bound, with the vanishing error allowed to depend on a fixed $p$.

Sum over all pairs among the original $D$ indices. If at least $c'D/2$ variants exceed the threshold at $K$, they supply $\gg D^2$ such pairs. Taking $b_0$ sufficiently large and $\delta_0$ sufficiently small therefore leaves at least $cN/2$ levels $J$ with at least $c'D/2$ retained variants satisfying $r^{(d)}_K\le(1-\delta_0)K$. This choice is uniform for all large fixed $D$ as $m$ increases.

## 3. Finding a variant with few gaps

Fix two distinct indices and an integer $R\ge2$. If both variants have no 01 in the $R$ bits starting at shift $u$ after $J$, both words are of the form $1^s0^{R-s}$. Thus $\{2^u(Y_d-Y_e)\}$ is in a union of at most $(R+1)^2$ intervals on the circle of length $2^{1-R}$. By (1), except for the last $o(m)$ shifts, the same statement with lengths $O(2^{-R})$ holds for $\{2^u p N/J\}$, using any fixed enlargement by $2^{-R}$ on either side. For instance omit the last $\lceil\sqrt m\rceil$ shifts.

For fixed $p,R$, outside $o(N)$ choices of $J$ the proportion of shifts $0\le u<k$ in this enlarged union is at most $C(R+1)^2 2^{-R}+o(1)$, with an absolute $C$. Here are details of this sampling step. For a real $x$ uniform in $[1,2)$, $p/x\bmod1$ has a bounded density, with bound allowed to depend on $p$. Under the uniform law on the circle the mean of the indicators of membership after $u$ doublings tends in probability to the length of any fixed finite union of intervals. For a union of dyadic cells of fixed width this follows from the variance bound, since tests on disjoint digit blocks are independent. Approximate the intervals from above by such unions to get the required upper bound. Bounded density preserves the convergence in probability for the upper test. Couple $x$ with $J=\lfloor Nx\rfloor$. For $u\le m-\lceil\sqrt m\rceil$ the difference of the arguments is uniformly $o(1)$ on the circle. An additional fixed enlargement of size $2^{-R}$ handles this difference. The conclusions hold for every fixed positive tolerance, which permits the $o(1)$ bound by a diagonal choice. No assertion is needed about unobserved variants at a particular $J$.

Apply these bounds for all pairs and $2\le R\le R_D=\lfloor D^{1/4}\rfloor$, still with $D$ fixed. At each remaining $J$, use the variants retained through Section 2. Write $q_u$ for the fraction of them with no 01 in the indicated $R$ bits. Counting ordered pairs gives
$$
 \frac1k\sum_{u<k} q_u^2\le C(R+1)^2 2^{-R}+O(1/D)+o_D(1).
$$
The diagonal pairs account for $O(1/D)$. By Cauchy–Schwarz the average, over retained variants, of their bad proportions at length $R$ is at most $C_1(R+1)2^{-R/2}+C_2/\sqrt D+o_D(1)$. Summing through $R_D$ gives an absolute bound on the average of these sums. Choose one variant with sum bounded by that same constant. Its bad proportion is nonincreasing with $R$ because the starting shifts used here are always $0,\ldots,k-1$, allowing the infinite continuation. Hence its bad proportion at each such $R$ is $O(1/(R-1))$.

Let $D=D(m)\to\infty$ sufficiently slowly. Explicitly, one can take successive fixed $D$ after thresholds at which all the finite requirements above hold, with bounded total error in the summed estimate and at least $cN/3$ available levels $J$. The map $J\mapsto K$ is injective. This supplies one chosen variant at each of a fixed positive proportion of the $K$.

## 4. Independent changes and a Fourier consequence

In the chosen variant take every pair 01 wholly inside $[J+1,K]$ except positions $i$ with $K-i>m-c_2$, where $c_2$ is a fixed integer large enough that $2^{1-c_2}\le\delta_0/2$. Such pairs are disjoint, so any subset can be changed independently. Put $I=\{K-i\}$ for the retained positions. The sum of the possible increments is at most $2^{m-c_2+1}\le\delta_0 K/2$. This gives the lemma with $\delta=\delta_0/2$. Reversal of the order of the positions preserves the count of intervals missing the selected positions. The omitted boundary positions change the fraction by $o(1)$ for fixed $R$. To translate the preceding bound, a length-$R$ interval of candidate starting positions with no selected pair in the interior in particular has no 01 in the corresponding $R$ digits away from the boundary.

Give $\Gamma$ its uniform law and put $\widehat\Gamma(\theta)=\mathbb E_{r\in\Gamma}e^{2\pi i r\theta}$. Then
$$
 |\widehat\Gamma(\theta)|=\prod_{l\in I}|\cos(\pi2^l\theta)|.
$$
For any sequence of frequencies with $-\log|\widehat\Gamma(\theta)|=o(m)$, the first $m$ fractional bits of $\theta$ have $o(m)$ changes of digit. Indeed for each fixed $R$ all but $o(m)$ selected $l$ have $\|2^l\theta\|<2^{-R-3}$. They force the first two bits after every shift $l,\ldots,l+R-1$ to be equal. The upper limiting fraction missed tends to zero with $R$ by the lemma.

Two uniform consequences will be used. For each $\alpha>0$ there is $g_\alpha>0$ such that cost at most $g_\alpha m$ forces at most $\alpha m$ changes for large $m$, by contradiction with the sequence assertion. For arbitrary frequency laws put
$$
 x_0=m^{-1}\mathsf H(\lfloor N\{\theta\}\rfloor),\qquad
 g=m^{-1}\mathbb E[-\log|\widehat\Gamma(\theta)|].
$$
For each fixed $y>0$, $x_0\ge y$ in the limit forces $g\ge g(y)>0$ in the limit. Otherwise a sequence with $g\to0$ would have at most $\alpha m$ changes with probability tending to one for every fixed $\alpha>0$, by Markov's inequality. Such words number at most $2\sum_{u\le\alpha m}\binom{m-1}u$, whose exponential rate tends to zero with $\alpha$. The entropy of the complement contributes at most its probability times $m$, plus one bit to specify membership. This contradicts the positive entropy assumption. The constants are independent of any later block counts or parameters.
