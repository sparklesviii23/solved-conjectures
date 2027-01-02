# A power of the logarithm in the endpoint bound

This note uses [the second and third moment estimates](collision_moments.md). Let
$$
 \gamma=\tfrac12\log_2(4/3)=0.2075187\ldots
$$
and take any $\eta>0$. For any interval of $X$ consecutive integers the number that can be the largest exponent of a finite representation as in Erdős 261(ii), **even as the starting integer varies**, is
$$
 \ll_\eta X/(\log_2 X)^{\gamma-\eta}. \tag{1}
$$
This strengthens [the elementary image bound](image.md). It is an upper bound on the number of possible levels, not an upper bound for the waiting time from a fixed start. The computation for a given start must still use its own actual digits.

## 1. Good offsets

With $a_t,S_t,M_3$ as in [the moment proof](collision_moments.md), write
$$
 P_t(c)=2^{-t}\#\{y\bmod 2^t : a_t(c,y)>0\}.
$$
For each $b$ call $c$ good at length $b$ if $S_b(c)\ge b/8$ and $M_3(b,c)\le2 S_b(c)^2$. Equations (1) and (2) of the moment proof imply that the fraction of bad offsets is $O_\eta(b^{-\gamma+\eta})$. Indeed if $S_b\ge b/8$ and the other inequality fails, then $|M_3-\tfrac32 S_b^2|>b^2/128$. Markov's inequality gives $O(1/b)$ for that event.

Choose $x$ uniformly modulo $2^b$. The variable $Y=a_b(c,F_c(x))$ has mean $S_b(c)$ and second moment $M_3(b,c)$. On good offsets, $g=\mathbb P(Y\ge b/16)\ge1/8$ by Cauchy–Schwarz applied to $Y\mathbf1_{Y\ge b/16}$. Split $t\ge b$ at the low $b$ bits. Low outputs with multiplicity below $b/16$ have at most a union of that many translates of the remaining image, and all others have total proportion at most $16g/b$ even allowing every high continuation. Consequently
$$
 P_t(c)\le (1-g)P_{t-b}(c-b)+16g/b\le(7/8)P_{t-b}(c-b)+16/b. \tag{2}
$$

For large $t$ let $J=\lceil16\log_2 t\rceil$, $b_j=\lfloor t/(2j^2)\rfloor$ for $1\le j\le J$. These widths are positive, sum to less than $t$ and have minimum $\gg t/(\log t)^2$. The probability that any shifted offset $c-\sum_{i<j} b_i$ fails its length-$b_j$ test is $O_\eta(t^{-\gamma+\eta})$ by a union bound, using a smaller positive loss for the individual tests. Otherwise (2) gives
$$
 P_t(c)\le (7/8)^J+16\sum_{j=1}^J(7/8)^{j-1}/b_j\ll1/t.
$$
Thus except for at most $O_\eta(2^t t^{-\gamma+\eta})$ residues, the image of the carry map has proportion $O(1/t)$.

## 2. Passing to allowable endpoint residues

Let $m\ge2$, $a=\lceil m/2\rceil$, $t=m-a$. For odd $x<2^a$ and $0\le y<2^t$, set $z=x+2^a y$, $h_x=D(x)/x\bmod2^m$. As in [the elementary estimate](image.md),
$$
 D(z)/z\equiv h_x+2^a x^{-1} F_{h_x-a}(y)\pmod {2^m}. \tag{3}
$$
Each $x$ with the good image bound at offset $h_x-a$ contributes $O(2^t/t)$ possibilities. The others cannot be counted by assuming $h_x$ uniformly distributed. Instead, **the output itself** reduces to $h_x\bmod 2^t$, so every exceptional output lies in one of the exceptional residue classes shifted by $a$. Counting the larger set of all their lifts gives
$$
 \#\mathcal H_m=\#\{D(z)/z\bmod2^m : z\text{ odd}\}
 \ll_\eta 2^m m^{-\gamma+\eta}. \tag{4}
$$
For an actual solution of span $s=H-n\ge m$, the endpoint $H$ must be a member of $\mathcal H_m$ modulo $2^m$ by the exact identity $Hq-D(q)=n2^s$ for the odd word $q$. For $s<m$ the full sum bound gives $H+2\le2^{s+1}\le2^m$. Take $m=\lfloor\tfrac12\log_2 X\rfloor$. Cover the long-span candidates by whole periods of length $2^m$ and add $O(2^m)$ shorter candidates. This proves (1).

## 3. Other consequences and limitations

For the uniform measure on offsets, the mean image proportion is $O_\eta(t^{-\gamma+\eta})$. For every offset it is at least $2^{-o(t)}$ by [the fiber theorem](fibers.md). Uniformly over offsets the elementary bound $O(1/\log t)$ remains available. The [exact local constructions](local_exact.md) show that the full set $\mathcal H_m$ cannot be reduced using only the final $m$ bits and allowing arbitrary large starts.

In particular, (4) can be combined with the lower bound $2^{m-o(m)}$ for $\#\mathcal H_m$. The savings in (1) and (4) concern proportions. The results here do not force an admissible endpoint to be reached from any single prescribed start.

## 4. A test set of size $O(X/\log X)$

There is a decidable set $E^*$ of positive integers such that universal termination is equivalent to termination for every $n\in E^*$, with
$$
 |E^*\cap[1,X]|\ll X/\log(2X).
$$
The set uses the same merge rule as [the sparse descent](termination.md), with a choice of checkpoint. For $K=2^t$, start all $n\in[K,2K)$, $n\ge2$, and use the exact two-state stopping rule. Choose an integer $c\in[3K,4K)$ minimizing $P_t(c)$, breaking ties by taking the smallest. This finite search covers every residue class modulo $2^t$. By Section 1 the minimum is $O(1/t)$, enlarging the constant for bounded $t$. At level $c$ retain the smallest surviving start from each pair consisting of the remainder and the split flag. Include just these representatives in $E^*$ for this block.

Indeed, unrolling the last $t$ steps gives $r_c\equiv F_c(x)\pmod {2^t}$ for the $t$-bit choice word $x$. Every start in the block has at least $t$ steps before $c$. Since $0\le r_c<c<4K$, there are at most four lifts per residue and two flags per lift. Hence at most $8K P_t(c)=O(K/t)$ representatives are needed. Summing the dyadic block estimates proves the bound, by splitting below and above $\sqrt X$. All merges preserve the future. If a failure exists, the smallest failure in its block survives to the checkpoint and is retained. The test set can be constructed without knowing whether any surviving trajectory ever ends.

This count concerns representatives. There is no bound here on the proportion of starts merging into a given representative.
