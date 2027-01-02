# Finite carry patterns on live diagonal paths

The estimates below vary the starting integer $n$. They do **not** make a claim about the limiting digits of any one orbit. They explain a difficulty for approaches that use only local congruences and high entropy. Even if one requires the exact diagonal initial condition, arbitrarily late finite patterns of fair binary digits and independent time residues already occur before the first opportunity to stop.

Write $r_n=n$, then $r_h=2r_{h-1}-hb_h$ where $b_h\in\{0,1\}$ gives $0\le r_h<h$. Continue with zeros after $r_h=0$ for counting purposes. A special step is one with $2r_{h-1}\in\{h,h+1,h+2\}$. This includes every possible stop or split of the [two-state rule](proof.md). A path preceding its first special step has exactly one viable remainder.

## 1. Quantitative realization with prescribed residues

Put $B=2^\ell$ and take $K$ uniformly from the integers in $[B,2B)$. The diagonal start is $n=K-\ell+1$. Here and below $\ell$ is sufficiently large, and binary logarithms are used.

For integers $s\ge0$, $L,d\ge1$, set $J=1+s+L$ and $H=K+1+s$. Look at the pair
$$
 (H\bmod d,\ b_{H+1}\cdots b_{H+L}).
$$
Replace the result by a failure symbol if a special step occurs at or before $H+L$. Its law is within
$$
 O\big(2^{-s}+d\,2^J/B\big)
$$
in total variation of the product of a uniform residue and $L$ independent fair bits. The estimate also holds for the conditional word law in any prescribed residue class when $d\le B$, with the same bound.

**Proof.** The first $\ell-1$ bits after $n$ are ones, with $r_{n+i}=n+i+2-2^{i+1}$ for $0\le i\le \ell-1$. Indeed the proposed remainders decrease to $r_K=K+2-B\ge2$ and are less than their level after the first step. Put $x=1-B/K\in[0,1/2)$. If
$$
 \operatorname{dist}(x,2^{-J}\mathbb Z)>4/B, \tag{1}
$$
then the next $J$ bits are the first $J$ bits of $x$ and there has been no special step. To see this, tentatively use those digits $c_i$ for the next $j\le J$ steps. Unrolling gives
$$
 r_{K+j}=K\{2^j x\}+2^j\left(2-\sum_{i=1}^{j}i c_i 2^{-i}\right).
$$
The correction lies in $[0,2^{j+1}]$. By (1) the main term lies between $4\cdot2^j$ and $K-4\cdot2^j$. This proves that the tentative bits are the actual greedy choices, with all these remainders strictly above 2. At $j=0$ the same conclusion covers the preceding decreasing run.

For each binary cell of length $2^{-J}$ in $x$, the corresponding $K$ values lie in one interval. The continuous change of variables $x=1-B/K$ has $dK/dx\le4B$. Thus the fraction violating (1) is $O(d\,2^J/B)$ even in a prescribed progression modulo $d$, by counting points within $4/B$ in $x$ of each cell boundary. On every interval in $K$, the count in one residue differs from its length divided by $d$ by at most two. Summing over the cells gives a further error $O(d\,2^J/B)$ in total variation compared with the continuous uniform law for $K/B$ on $[1,2)$.

Under that continuous law $u=2x$ has density $2/(2-u)^2$ on $[0,1)$. The density of $\{2^s u\}$ is a Riemann sum on $2^s$ equal cells for the original density, evaluated at one common relative offset. Its difference from 1 is uniformly $O(2^{-s})$ by the bounded derivative. The first $L$ bits of $\{2^s u\}$ are exactly the requested word. This proves the estimate, using the additional $O(d/B)$ bound for the nonuniformity of $K\bmod d$. $\square$

There is also a direct existence statement for any **individual** word $W$ of length $L$ and any prescribed residue of $H=K+1$ modulo $d$. Take $J=L+1$. Require $x$ to lie in the middle half of the cell with prefix $0W$. This interval in $x$ has length $2^{-J-1}$, so its preimage has length at least $B2^{-J-1}$ in $K$. For $B>16d\,2^J$ the interval contains the requested residue and satisfies (1). Thus all words are possible even when $L$ is within a fixed additive constant of $\log(B/d)$, provided that constant is large enough.

## 2. A later window via reciprocal exponential sums

Fix $0<\varepsilon<1$ and a fixed $d\ge1$. Uniformly for integer
$$
 \ell/2\le j\le(2-\varepsilon)\ell,
$$
the fractional remainder $r_{K+j}/K$ modulo one has discrepancy $O_{d,\varepsilon}(B^{-\varepsilon/32})$ on each prescribed residue class of $K$ modulo $d$. Here discrepancy means the supremum, over arcs of the unit circle, of the absolute difference between the observed fraction and the arc length.

In particular, except for $O_{d,\varepsilon}(\ell B^{-\varepsilon/32})$ of starts in any prescribed class, **no special step occurs through level $K+\lfloor(2-\varepsilon)\ell\rfloor$**. Applied to the successive dyadic slabs, this implies that for every fixed $\delta>0$ the least possible span of a finite expansion exceeds $(3-\delta)\log n$ for a set of starts of natural density one, allowing infinite span if no expansion exists. The slabs of $n$ have endpoints $[2^\ell-\ell+1,2^{\ell+1}-\ell]$, with just one common point in adjacent slabs.

**Proof of the discrepancy estimate.** Take
$$
 m=\max(1,\lceil j-\ell+\varepsilon\ell/8\rceil),\qquad
 U_m=\sum_{i=1}^m i c_i2^{-i},
$$
where $c_i$ are the binary digits of $x=1-B/K$. Here $m\le j$ and $2^m/B\ll B^{-7\varepsilon/8}$. Except on a fraction $O_d(2^m/B)$ the true first $m$ bits after $K$ equal these digits by (1). Unroll the recurrence and drop its integer part to get
$$
 \frac{r_{K+j}}{K}\equiv \frac{2^j(2-B-U_m)}{K}+E_K\pmod1,
 \qquad |E_K|\le \frac{2^j(m+2)}{B2^m}
 \ll \ell B^{-\varepsilon/8}.
$$
The right hand side without the error is a reciprocal phase on each of at most $2^m$ intervals, as $U_m$ is constant on each cell.

For completeness the exponential-sum estimate used here follows from the second derivative test. For a real function $f$ on an interval of length $T$ with $\lambda\le |f''|\le C\lambda$, the sum of $e^{2\pi i f(t)}$ over the integers there is $O_C((T+1)\sqrt\lambda+1/\sqrt\lambda)$. When $\lambda\ge 1/16$ use the trivial bound. Otherwise split where the derivative is within $\sqrt\lambda$ of an integer and on the intervening intervals. There are $O_C(1+\lambda T)$ pieces of each kind. Each near-integer piece has length at most $2/\sqrt\lambda$. On an intervening piece the successive differences $f(t+1)-f(t)$ are monotone and stay within one unit interval at distance at least $\sqrt\lambda$ from its endpoints. Summation by parts using $1/(1-e^{2\pi i(f(t+1)-f(t))})$ gives $O(1/\sqrt\lambda)$ there, since this factor has size and total variation $O(1/\sqrt\lambda)$ by the cotangent formula. The partition endpoints cost at most a constant per piece.

Apply this estimate to harmonic $h\ge1$ of the reciprocal phase in the variable $t$ with $K=dt+a$ in the prescribed residue. Here $|f''|\asymp d^2h2^j/B^2$. The total number of nonempty cells is at most $2^m$ and the total length in $t$ is at most $B/d$. Divide by the progression count $\asymp B/d$ to bound the absolute normalized harmonic sum by
$$
 O_d\left(\sqrt h\,2^{j/2}/B+2^m2^{-j/2}/\sqrt h\right)
 \ll_d \sqrt h\, B^{-\varepsilon/2}+ B^{-\varepsilon/4}/\sqrt h.
$$
Indeed $2^m2^{-j/2}\ll 2^{-j/2}+2^{j/2}B^{-1+\varepsilon/8}$. The small errors and exceptions above add at most $O_d(h\ell B^{-\varepsilon/8}+B^{-7\varepsilon/8})$ for the actual remainder sum.

To pass to arcs put $P=\lfloor B^{\varepsilon/16}\rfloor$ and smooth the arc indicator by the Fejér kernel $P^{-1}|\sum_{v=0}^{P-1}e^{2\pi i v t}|^2$. At distance at least $P^{-1/2}$ from zero the kernel has integral $O(P^{-1/2})$ by the bound $1/(4P\|t\|^2)$, where $\|t\|$ denotes distance to the nearest integer. Enlarge the arc by $P^{-1/2}$ at each end before smoothing for an upper bound, and shrink for a lower bound, allowing an additive $O(P^{-1/2})$ error. Its nonzero Fourier coefficients are $O(1/h)$ for $1\le h<P$ and vanish for $h\ge P$. Thus the discrepancy is
$$
 O_d\left(P^{-1/2}+\sqrt P B^{-\varepsilon/2}
 + B^{-\varepsilon/4}+P\ell B^{-\varepsilon/8}
 +B^{-7\varepsilon/8}\log P\right)
 =O_{d,\varepsilon}(B^{-\varepsilon/32}).
$$

A special step at $K+j$ would give $r_{K+j}\in\{0,1,2\}$ and is covered by the arc $[0,2/B]$. Sum the estimates over $j$, using (1) with $J=\lceil\ell/2\rceil$ for earlier times. For the density conclusion take $\varepsilon<\delta$ and note that $K-n=\ell-1$ and $\log n\le\ell+1$. The sum of the exceptional counts up through any slab is little-oh of its left endpoint, by the geometric growth of $B$. $\square$

## 3. What the local limits test

For fixed $L$ and $j$ as in Section 2, the $L$ bits following $K+j$ approach the fair binary law, even conditional on the level modulo $d$. Indeed, if $z=r_{K+j}/K\pmod1$ lies farther than $O_L(\ell/B)$ from the boundaries of its depth-$L$ binary cell, then the greedy choices are exactly that cell's digits. To see this, unroll $i\le L$ further steps with the proposed digits. The leading term is $K\{2^i z\}$ and the correction has magnitude at most $2^i(j+2)$ from the offsets $j+t$ of the subtracted indices. The assumed distance makes each remainder strictly between zero and $K$. The discrepancy estimate controls all boundary exceptions.

For any fixed $a$, the residue at level $h$ is already determined by its preceding $a$ bits and the level modulo $2^a$ through
$$
 r_h\equiv\sum_{v=0}^{a-1}(v-h)2^v b_{h-v}\pmod {2^a}.
$$
Thus any fixed window of digits, with a fixed number of low carry bits and time residues, has the limiting law obtained by first taking independent fair digits and an independent uniform time residue and then using this congruence. This statement concerns the tested windows in the ensemble of diagonal starts.

Equivalently the finite 2-adic carry equations admit a stationary model of entropy one in the digits. Use independent two-sided fair bits $(b_i)_{i\in\mathbb Z}$ and an independent uniform 2-adic integer $T$ (independent fair binary digits). The 2-adic carry $R=\sum_{v\ge0}(v-T)2^v b_{-v}$ satisfies $R'=2R-(T+1)b_1$ after shifting the digits and replacing $T$ by $T+1$. The joint law is preserved. The real tail $x=\sum_{i\ge1}b_i2^{-i}$ and $y=-\sum_{i\ge1}i b_i2^{-i}$ obey $x'=2x-b_1$ and $y'=2y+2x$ on the same shift. These local equations do not impose that a single ordinary integer equals both arithmetically constrained remainders at every scale. The model supplies neither an infinite counterexample nor a proof that every path stops.

## 4. Finite checks

Run `python3 check_local.py` from this directory. The script tests the initial run, condition (1), the reciprocal phase identity and its tail estimate, and every individual pattern in a prescribed range in each residue modulo 3. It uses exact integer arithmetic on the four slabs with $\ell=8,10,12,14$. The discrepancy and density estimates are asymptotic arguments, independent of these checks.
