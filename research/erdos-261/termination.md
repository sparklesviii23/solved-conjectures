# A sparse descent for Erdős 261(ii)

This is a partial result. The exact two-state rule from [the first note](proof.md) determines the first possible endpoint of a finite expansion. Here we prove that only a computable set of starts of natural density zero needs to be considered. We also give a necessary restriction on the digits of a hypothetical infinite orbit.

## 1. The descent

A live state at level $k$ consists of the greedy remainder $r_k$ and one bit indicating whether the complementary remainder is also available. From a start $n\ge2$ initialise $(r_n,f_n)=(n,0)$. At step $k>n$, let $y=2r_{k-1}$. Stop if $y=k$ or if $f_{k-1}=1$ and $y=k+2$. Otherwise set
$$
r_k=y\bmod k,\qquad f_k=f_{k-1}\lor [y=k+1].
$$
Equality of two live states **at the same level** implies identical futures.

Partition starts into blocks $[N,2N)$ with $N=2,4,8,\ldots$. Set $K=2N$.

1. At level $K$ take all live starts from $2$ through $K-1$. For each state keep its smallest start. Take only the retained starts in $[N,2N)$ for the next step.
2. Advance this group to $2K$, discard terminated paths, and again keep just the smallest start per state. Call the resulting set $E_N$ and put $E=\bigcup_N E_N$.

**Theorem.** Universal termination is equivalent to termination for every $n\in E$, and $E$ has natural density zero.

For equivalence, a least nonterminating start cannot stop or be discarded at either checkpoint. Whenever it is discarded by a merge, a strictly smaller start has the same nonterminating future, a contradiction. Both checkpoints take a finite amount of time, so membership in $E$ is decidable without assuming termination.

### The density bound

Let $H=2K=4N=2^m$. Every survivor from the block has at least $m$ steps before $H$. Write $b_k$ for the bit indicating subtraction at step $k$. Unrolling the last $m$ steps gives
$$
r_H=2^m r_{H-m}-\sum_{j=0}^{m-1}(H-j)2^j b_{H-j}
\equiv\sum_{j=0}^{m-1} j2^j b_{H-j}\pmod {2^m}.
$$
As $0\le r_H<H$, this residue determines the entire remainder.

Define $L_1=1$ and $L_{t+1}=2^{L_t}+L_t$. Among the coefficients $j2^j$ with $0\le j<L_t$, at least $t$ vanish modulo $2^{L_t}$. For the base case use $j=0$. Given the $t$ old positions $j$, shift them to $j'=2^{L_t}+j$. Then
$$
j'2^{j'}=2^{2^{L_t}}(2^{L_t+j}+j2^j)
$$
is divisible by $2^{L_{t+1}}$. Include the new position $0$ as well.

For $m\ge L_t$, reduction modulo $2^{L_t}$ therefore gives at most $2^{L_t-t}$ possible low parts of $r_H$. The other $m-L_t$ bits contribute at most $2^{m-L_t}$ choices. Including both flags gives
$$
 |E_N|\le 2^{m+1-t}=8N\,2^{-t}.
$$
For each fixed $t$ the bound holds for every sufficiently large block. Sending $t$ to infinity proves $|E_N|/N\to0$. Summing the dyadic blocks up to the block containing $X$ gives $|E\cap[1,X]|=o(X)$, since their total length is at most $2X$ and any finite initial segment is negligible. $\square$

The rate is weak. The first four thresholds are $1,3,11,2059$. The proof does not give a constant upper bound on the number of survivors. Density zero of the test set also does **not** imply density zero of failures. A single surviving path might have many later starts merging into it.

## 2. A hypothetical infinite orbit cannot be eventually periodic

More precisely, suppose the subtraction bits after level $a\ge n$ have a segment of length $p+L$ with period $p\ge1$. Thus the first $L$ bits of that segment match those starting $p$ places later. On a nonterminating path,
$$
 2^L\le 2(2^p-1)(a+p+L+2).
$$

To prove this, take the infinite pattern obtained by extending the first $p$ bits periodically forever to the right, and let $d\le p$ be its least positive period. Write $X$ for the binary fraction with this periodic expansion, allowing $X=1$ for all ones. It has denominator dividing $2^d-1$. The original segment agrees with it throughout, so there are at least $L$ matching bits at distance $d$. Subtract the recurrences over these $L$ steps. With $X_L$ the first $L$ bits of $X$ as a binary fraction, this gives
$$
 (r_{a+d}-r_a)-dX_L=2^{-L}(r_{a+d+L}-r_{a+L}).
$$
Hence $|(r_{a+d}-r_a)-dX|\le 2(a+p+L+2)2^{-L}$. If the displayed bound were violated, this difference would be smaller than $1/(2^d-1)$ and must vanish. Thus $dX$ would be an integer.

For a nonconstant pattern let $q>1$ be the reduced denominator of $X$. It is odd, and $d$ is the multiplicative order of $2$ modulo $q$, since repeating after $s$ places is equivalent to $(2^s-1)X$ being integral. Thus $d\le q-1$, which contradicts $q\mid d$. For a constant pattern, a run of $L$ zeros doubles $r_a\ge1$ at every step. A run of ones doubles $a+2-r_a\ge1$ in the corresponding complementary recurrence. Either way $2^L\le a+L+2$. This proves the bound. Taking $L$ arbitrarily large rules out an eventually periodic tail.

This restriction leaves aperiodic paths possible. Neither this argument nor the descent proves their impossibility.

## 3. Finite check

Run in this directory.

```sh
clang++ -O3 -std=c++17 descent.cpp -o descent
clang++ -O3 -std=c++17 extend.cpp -o extend
./descent > first.tsv
./extend < first.tsv > final.tsv
cmp first.tsv descent.tsv
cmp final.tsv survivors.tsv
```

The first table has columns $K,n,r_K,f_K$. The second has $2K,n,r_{2K},f_{2K}$ and the stopping level. Files contain integers with no header. The programs use unsigned 32-bit arithmetic, with the final search bounded at two billion levels and maximum doubled remainder below four billion. A surviving path at the cutoff makes the second program exit with an error.

Across the 23 blocks ending at $2^{24}-1$, 28,203 representatives remained after the first checkpoint and 121 after the second. All 121 stopped, the latest at 753,950,542. Thus the finite descent verifies all $2\le n\le16,777,215$, plus $n=1$ by the explicit identity in the first note. No inference about untested blocks follows from the numerical counts.
