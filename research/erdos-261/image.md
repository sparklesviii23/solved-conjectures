# A uniform bound on images of the digit sum

This partial result gives an explicit rate for loss of distinct states over long binary blocks. It applies uniformly in the level, including exceptional levels. All logarithms are binary. Write $D(q)=\sum i2^i e_i(q)$ with $e_i$ the binary digits of $q$.

For integers $c$, $t\ge0$ (allowing negative $c$), define
$$
 F_c(x)=D(x)-cx,\qquad
 S_t(c)=\{F_c(x)\bmod 2^t:0\le x<2^t\},\qquad
 P_t(c)=2^{-t}|S_t(c)|.
$$
**Theorem.** For every odd $b\ge3$ and every $t\ge b2^b$,
$$
 \sup_c P_t(c)\le \frac{2}{b}+\exp(-2^{\lfloor b/2\rfloor}).
 \tag{1}
$$
In particular this supremum is at most $(2+o(1))/\log t$. The proof uses collisions of unrelated words, including ones whose individual bits do not disappear modulo the block size.

## 1. Collision count in one block

Let $M=2^b$. Write $a_c(r)$ for the number of $x$ in $[0,M)$ with $F_c(x)\equiv r\pmod M$. Each value satisfies
$$
 a_c(r)\le 2^{\lceil b/2\rceil}.
$$
Indeed, once the lower $i$ bits are fixed, bit $i$ is forced by the congruence modulo $2^{i+1}$ whenever $i-c$ is odd. At most $\lceil b/2\rceil$ bits can remain free along any branch.

There is an exact identity
$$
 \frac1{M^2}\sum_{c=0}^{M-1}\sum_{r=0}^{M-1}a_c(r)^2=1+b/2. \tag{2}
$$
Fix $x$ and count its partners $y$, averaging over $c$ modulo $M$. The partner $x$ always contributes 1. For $0\le i<b$ there are $2^{b-i-1}$ choices with $v_2(x-y)=i$. Their lower $i$ bits agree, hence $2^i\mid D(x)-D(y)$. The congruence $c(x-y)\equiv D(x)-D(y)\pmod M$ has exactly $2^i$ solutions. The contribution for each $i$ is $1/2$. This gives (2) upon averaging over $x$.

Put $B=b/2$ and let $g_c$ be the fraction of inputs $x$ whose residue has multiplicity at least $B$. For uniform $x$ the mean multiplicity is at most $B+2^{\lceil b/2\rceil}g_c$. Averaging over $c$ in (2) gives
$$
 \sum_{c=0}^{M-1}g_c\ge 2^{\lfloor b/2\rfloor}. \tag{3}
$$

## 2. Passing through all offsets in one long word

The shift formula for $0\le x<M$ is
$$
 F_c(x+My)=F_c(x)+M F_{c-b}(y).
$$
For each low residue $r$ the higher digits attainable modulo $2^t$ belong to a union of $a_c(r)$ translates of $S_{t-b}(c-b)$. For residues of multiplicity below $B$, count all these translates with multiplicities. For the other residues use the entire higher residue space as an upper bound. There are at most $Mg_c/B$ such residues, so
$$
 P_t(c)\le(1-g_c)P_{t-b}(c-b)+g_c/B. \tag{4}
$$
Subtract $1/B$ on both sides and iterate (4) for $M$ blocks. As $b$ is odd, $c,c-b,\ldots,c-(M-1)b$ run through all residues modulo $M$. Using (3) and $P_{t-Mb}\le1$ gives
$$
 P_t(c)-1/B\le\prod_{i=0}^{M-1}(1-g_{c-ib})
 \le\exp(-2^{\lfloor b/2\rfloor}).
$$
This proves (1). The largest admissible odd $b$ is $\log t-O(\log\log t)$.

## 3. What the bound says about the recurrence

After $t$ steps ending at $H$ one has
$$
 r_H=2^t r_{H-t}+F_H(q),
$$
where $q$ is the $t$-bit word. This holds for any choices. If $1\le r_H\le H+1$, the number of possible distinct values, even over all integer initial remainders, is at most
$$
 \big\lceil(H+1)/2^t\big\rceil\,2^t P_t(H).
$$
For $t=\lfloor\log H\rfloor$ with $H-t\ge1$, this is $O(H/\log\log H)$. For $H=2^t$ the number is at most $(2+o(1))H/\log\log H$ since $H+1$ is odd and $r_H$ is even. This improves the rate in [the sparse descent](termination.md) to $|E_N|=O(N/\log\log N)$, allowing both flags.

## 4. A quantitative bound on possible final indices

Let $m\ge2$. A final index $H$ from a span of at least $m$ requires
$$
 H\equiv D(q)/q\pmod{2^m}
$$
for an odd $q<2^m$. Division here and below is by an odd unit. Put $a=\lceil m/2\rceil$, $t=m-a$. For a fixed odd $x<2^a$ put $h_x=D(x)/x$ modulo $2^m$. For $q=x+2^a y$, reducing the product with the inverse of $q$ gives
$$
 D(q)/q\equiv h_x+2^a x^{-1} F_{h_x-a}(y)\pmod{2^m}.
$$
The discarded quadratic term vanishes because $2a\ge m$. For each of $2^{a-1}$ choices of $x$ there are at most $2^t\sup_c P_t(c)$ output residues. Thus the proportion of allowed $H$ is at most
$$
 \tfrac12\sup_c P_t(c)\le (1+o(1))/\log m. \tag{5}
$$
In particular, in any interval of $X$ consecutive positive integers the number of distinct possible final exponents, allowing all starts, is at most
$$
 (1+o(1))X/\log\log X.
$$
Indeed take $m=\lfloor\tfrac12\log X\rfloor$. Spans shorter than $m$ require $H+2\le2^{s+1}\le2^m$ by summing every available term. The remaining cases follow by covering the interval with complete periods of length $2^m$ plus at most two partial periods. The errors $O(2^m)$ are negligible.

## 5. Limitation

An upper bound on the number of distinct states does not force the remaining states to agree or reach a particular target. An upper bound on the number of possible endpoints does not establish a lower bound for any fixed start. The computation in [the synchronization note](synchronization.md) supplies a common endpoint over an explicit finite range. This proof supplies no infinite sequence of such endpoints.
