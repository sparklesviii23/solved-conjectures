# Erdős 261(ii) — finite representations

The universal assertion remains unresolved in this work. The results below give an exact criterion, a finite verification, and a lower bound for an infinite family.

## 1. An exact termination criterion

Write $w_j=j/2^j$. The only repeated value is $w_1=w_2$ and the sequence decreases thereafter. Every representation of $w_n$ with at least two distinct positive indices uses only indices greater than $n$. For $n=1$ use $w_3+w_6+w_8=1/2$.

For $n\ge2$ start at $r_n=n$. For $k>n$ set
$$
 b_k=\mathbf1_{2r_{k-1}\ge k},\qquad r_k=2r_{k-1}-kb_k.
$$
Since $0\le r_{k-1}\le k-1$, we have $0\le r_k<k$ and this is reduction modulo $k$. The identity
$$
 2^{-k}r_k=w_n-\sum_{n<j\le k} b_jw_j
$$
proves that hitting zero suffices. The first step takes $w_{n+1}$ and leaves $r_{n+1}=n-1>0$, so at least two terms are used.

Conversely, follow any finite representation until its first disagreement with greedy. Taking a term that greedy skips would overshoot. Skipping a term that greedy takes requires
$$
 k\le 2r_{k-1}<2^k\sum_{j>k}w_j=k+2.
$$
The strict inequality uses finiteness and positivity, and the geometric tail formula follows by telescoping $w_j=(j+1)2^{1-j}-(j+2)2^{-j}$. Thus the only possible first split before a greedy success has $2r_{k-1}=k+1$. The two residuals then equal $1$ and $k+1$. For example, at $n=2$ greedy uses $3,6,8$, while $4,5,6$ finishes earlier.

**Exact rule.** Initialise a Boolean flag to false. At step $k$, put $y=2r_{k-1}$.

* Stop successfully if $y=k$, or if the flag is true and $y=k+2$.
* Otherwise set the flag to true if $y=k+1$, retaining its old value in every other case. Update $r_k=y\bmod k$.

The first stop gives the smallest possible largest exponent. If there is no stop, no finite representation exists.

**Proof.** Retain prefixes with nonnegative scaled remainder strictly below the full remaining tail, which at level $j$ is $j+2$. This discards no finite solution. Until a stop, the reachable retained remainders at level $k-1$ are exactly $r=r_{k-1}$ alone when the flag is false, and $r,k+1-r$ when true. This holds initially. From $r$ the possible updates are $y$ and $y-k$, retaining values in $[0,k+2)$. From its complement the updates are $2k+2-y$ and $k+2-y$, precisely the complements at level $k$ of those two updates, in reverse order. A zero is available exactly under the stated stopping conditions. Away from a stop, a single input gives two retained outputs only at $y=k+1$, when the pair is $1,k+1$. For the other cases with both inputs present, the two retained outputs are complements, since a boundary value $k+2$ would have a zero counterpart. This proves the invariant by induction. Every retained output comes from a concrete prefix, proving both directions. $\square$

## 2. A lower bound for long forced prefixes

Let $q,m,T$ be positive integers, $n\ge2$, $h=qn-2^m\ge0$, and $B=h+qTm+2$. If
$$
 2 B^T < n,
$$
then **every finite representation must use an exponent greater than $n+Tm$**.

To prove this, assume a finite representation and continue its binary choices with zeros after the end. Write $R_j$ for its scaled remainder at level $j$ and $D_j=j+2-R_j$ for the scaled unused tail. Both are nonnegative, and $D_n=2$. Each evolves by doubling and optionally subtracting the new level, with opposite choices.

At the start of block $i$ ($0\le i<T$), track $D$ for even $i$ and $R$ for odd $i$. Its value $d$ satisfies $1\le d\le 2B^i$, initially by $D_n=2$. Over the next $m$ steps its final value is
$$
 z=2^m d-nx-E=n(qd-x)-hd-E,
$$
where $x$ is the binary integer formed by the subtraction choices, and $E$ is the same weighted sum with each bit additionally multiplied by its offset from $n$. Thus $x\le qd$ by nonnegativity and $x\le E\le Tm x$. Equality $x=qd$ would make $z<0$, so $x\le qd-1$. If $x\le qd-2$, then $E\le Tm(qd-2)$, so
$$
 z\ge 2n-d(h+qTm)+2Tm>n+2d+2Tm\ge n+Tm+2,
$$
where $dB\le 2B^T<n$. This exceeds the full tail. Hence $x=qd-1$. At the final level $j=n+(i+1)m$ of this block,
$$
 z=n-hd-E>0,\qquad 0< j+2-z=(i+1)m+2+hd+E\le dB.
$$
This proves the induction after switching to the opposite quantity. Both quantities are positive at the last boundary, so the representation has not ended. $\square$

For example take $n=2^m$, $q=1$ and $T=\lfloor m/(4\log_2 m)\rfloor$. For sufficiently large $m$, $B\le m^2$ and $2B^T\le2^{1+m/2}<n$. Thus any solution on this family needs span at least of order $(\log n)^2/\log\log n$. This gives no upper bound or existence proof.

## 3. Reproduction

Run in this directory with a C++17 compiler.

```sh
clang++ -O3 -std=c++17 sweep.cpp -o sweep
./sweep 10000000
clang++ -O3 -std=c++17 independent.cpp -o independent
./independent
clang++ -O3 -std=c++17 shortest.cpp -o shortest
./shortest
clang++ -O3 -std=c++17 direct.cpp -o direct
./direct
```

The first two programs verified all starts from 2 through 10,000,000. Both ended at exponent 1,449,322,158. They merge equal states only at equal levels, where the future depends solely on the state. The second program uses $d=k+2-r_k$ instead of the direct greedy residual. Its next update at level $k+1$ is $2d$ if $2d\le k+3$ and $2d-(k+1)$ otherwise. The third program implements the exact rule in Section 1, retaining the smallest starting index when identical states merge. The maximum of the minimum final exponents was 753,950,542, first attained at start 1,743,073. The fourth program directly enumerates all viable remainders for that start, testing both digit choices at every level. These are finite computations with unsigned arithmetic bounded by the explicit loop limits.

## Sources and scope

* [Erdős Problems 261](https://www.erdosproblems.com/261) gives the questions and the Borwein–Loring infinite family.
* [Tengely, Ulas and Zygadło](https://arxiv.org/abs/2008.01501) report verification through 10,000.
* [Erdős Problem a Day](https://www.erdosproblemaday.com/report/261) reports greedy verification through 100,000.
* Related work includes [omission counts](https://hexagonmath.org/2612.02455v1) and [span bounds](https://zenodo.org/records/24701458). No priority claim is made.

The missing step is to show that every start eventually triggers the stopping rule, or prove that one specific start avoids it forever. The separate question about continuum many infinite expansions of a rational is outside this calculation.
