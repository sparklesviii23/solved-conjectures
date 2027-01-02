# A one-sided arithmetic criterion for Erdős 261(ii)

**Status.** This is an equivalence with a sharp gap. The inequality on the successful side of the gap has not been proved for every start.

Let $F(x)=\sum_{i\ge1} i b_i2^{-i}$ for $x=0.b_1b_2\cdots$ in binary. Throughout the note use nondyadic $x\in(0,1)$, so there is no expansion convention to choose. For $n\ge2$ define
$$
 S_n=\{x:nx+F(x)=n\}.
$$
Each $x\in S_n$ encodes an expansion of $n/2^n$ using the indices $n+i$ with $b_i=1$. Both chosen and omitted indices are infinite. These sets are nonempty independently of any finite solution. Start with $R_n=n$ and use $R_j=1+((2R_{j-1}-1)\bmod j)$, as in [the contact rule](contacts.md). The digits of this rule have both properties because neither $R_j$ nor $j+2-R_j$ can double forever.

Write $x_k=\{2^{k-n}x\}$ for $k\ge n$. Define
$$
 \lambda_-(x;n)=\liminf_{\substack{k\to\infty,\ k\ \mathrm{odd}\\ x_k<1/2}}
 k(1/2-x_k),
$$
with value $+\infty$ when there are only finitely many eligible indices.

**Theorem.** The following are equivalent.

1. For every $n\ge1$, the desired finite representation with at least two distinct positive indices exists.
2. For every $n\ge2$ there is $x\in S_n$ with $\lambda_-(x;n)<2$.
3. For every $n\ge2$ there is $x\in S_n$ with $\lambda_-(x;n)=1$.

For each $x\in S_n$ the only possible finite values of $\lambda_-$ are positive integers. If one $n$ fails the finite representation problem, then **every** $x\in S_n$ has $\lambda_-(x;n)\ge2$. The strict inequality in item 2 is thus enough. For an individual $n$, one left hit at the scale below suffices. Infinitely many hits are deduced from the universal hypothesis, not assumed necessary for that individual $n$.

## 1. Quantization at the midpoint

The scaled remainder $r_k=kx_k+F(x_k)$ is integral, because it starts at $n$ and obeys $r_{k+1}=2r_k-(k+1)b_{k+1-n}$. Strict positivity and the complementary identity give $0<r_k<k+2$. Define
$$
 z_k=2r_k-(k+2),\quad h_k=|z_k|,\quad y_k=|x_k-1/2|.
$$
If $x_k>1/2$, its next digit is one, so $2r_k>k+1$ and $z_k\ge0$. If $x_k<1/2$, the next digit is zero, so $2r_k<k+3$ and $z_k\le0$. These inequalities use strictness after the digit. By removing the first digit or by taking complementary digits, respectively,
$$
 F(1/2+y)=1/2+F(y),\qquad F(1/2-y)=3/2-F(y).
$$
Hence in either case we have an exact identity
$$
 \boxed{k y_k+F(y_k)=(h_k+1)/2.} \tag{1}
$$
This takes integer values at odd $k$ and half-integer values at even $k$. If $y<2^{-m}$, then $F(y)\le(m+2)2^{-m}$ by summing the remaining tail. Therefore on any subsequence with $k y_k$ bounded we have $F(y_k)\to0$. This proves the claimed quantization of finite lower limits at odd indices.

At $k\ge16$, if $k y_k<1$, then $F(y_k)\le6/16$, so the right side of (1) is less than $3/2$. Conversely $h_k\le1$ implies $k y_k<1$, since $F(y_k)>0$. In particular, at odd $k\ge16$,
$$
 \boxed{\quad 0<k(1/2-x_k)<1\quad\Longleftrightarrow\quad z_k=-1.\quad} \tag{2}
$$
The forward implication uses $z_k$ odd and nonpositive. The reverse implication actually holds at all odd $k\ge n$. At even $k\ge16$, $k y_k<1$ is equivalent to $z_k=0$. On the right side of the midpoint at odd $k$, the analogue of (2) detects $z_k=+1$, which allows a cofinite ending instead of a finite one.

## 2. Passing between the test and finite representations

If $\lambda_-<2$, take a subsequence realizing this lower limit. Equation (1) implies $(h_k+1)/2$ is eventually 1 on that subsequence. Thus $z_k=-1$ there. Taking the term at $k+1$ instead of skipping it makes the remainder zero. This gives a finite representation. No single index above $n$ has weight $n/2^n$ for $n\ge2$, and the $n=1$ case is $1/2=3/8+6/64+8/256$.

Conversely, suppose every start has a finite solution. Choose one for $n$, let its largest index be $j$, retain the terms below $j$ and replace $j$ by a finite solution for $j$. Continue recursively. Each replacement uses only larger indices because of positivity and monotonicity of the weights. Each stage retains at least one new term and omits the former largest index. The unmatched single weight tends to zero as the largest indices increase. Thus the retained terms define $x\in S_n$. At each replacement, $r_{j-1}2^{-(j-1)}=j2^{-j}$, so $j$ is even and $z_{j-1}=-1$. By (1), $(j-1)(1/2-x_{j-1})$ tends to 1 along these indices. The quantization already proved gives $\lambda_-=1$. This proves all implications.

## 3. What the argument excludes

A failure forces a one-sided gap for every expansion in $S_n$. On odd indices with $x_k<1/2$ one must have $h_k\ge3$, so $k(1/2-x_k)\ge2-o(1)$. In contrast, proving even a bound of $1.99$ for the lower limit for some strict expansion for each start would settle the problem. A theorem asserting a lower limit of zero, as one might try to obtain by random digit heuristics, would contradict (1) for every strict expansion, even at starts with known solutions.

There is an exact restriction on using generic real numbers here. For Lebesgue-almost every $x$ the left lower limit is zero. To see it fix $t\ge1$. In each range $2^m\le k<2^{m+1}$ choose odd $k$ with disjoint digit blocks beginning at position $k+1-n$ of length $m+t+2$, keeping all blocks inside that range of shifted positions. There are at least a constant times $2^m/(m+t+2)$ such blocks for all large $m$. Requiring a zero followed by all ones in a block puts $x_k$ within $2^{-m-t-2}$ of $1/2$ on the left. Each event has probability $2^{-m-t-2}$, and the sum over all selected blocks and all $m$ diverges. Disjoint blocks are independent, so the probability of avoiding all of them after any fixed point is at most the exponential of minus a divergent sum. Take all integer $t$ in turn. This argument proves the generic statement and also explains its inapplicability to $S_n$.

The open arithmetic step is to force the first permitted left-hand accumulation value rather than the second one or higher. Neither the [frequency lower bound](empirical.md) nor the [upper bound on how often contacts occur](quadratic.md) does this.

## 4. A finite pattern test, including small starts

For each individual $n\ge2$ an equivalent test uses just the **position** of a consecutive digit block. Index the digits by absolute exponents, so the digit at $j$ is $b_{j-n}$. A finite solution exists if and only if some $x\in S_n$ has a zero at an even $j>n$, followed by $m\ge1$ consecutive ones, satisfying
$$
 \boxed{\quad 2^{m+1}\le j+m+1<2^{m+2}.\quad} \tag{3}
$$
In the forward direction one can use the actual terminal exponent as $j$. For any strict expansion put $D_i=i+2-r_i$. At an even $j>n$ with digit zero, $D_j$ is a positive even integer. Each subsequent one doubles it. Consequently $2^mD_j=D_{j+m}\le j+m+1$. The upper inequality in (3) forces $D_j=2$. This gives $r_j=j$, so replacing the zero by a one and deleting the rest finishes the representation.

Conversely, given a finite solution ending at $j$, the equality $2r_{j-1}=j$ makes $j$ even. Keep its earlier digits, skip $j$, and from $r_j=j$ use the positive-residue rule to continue. This continuation exists without the universal assumption. Choose the largest $m\ge1$ satisfying $2^{m+1}\le j+m+1$. This exists since $j\ge4$ and the exponential eventually exceeds the linear expression. For each $1\le s\le m$, $2^{s+1}\le j+s+1$, so taking the next one leaves positive residual $j+s+2-2^{s+1}$ and is exactly the positive-residue choice. Maximality gives $2^{m+2}>j+m+2$. This supplies (3).

For example, $n=2$ admits indices $4,5,6$. Keep 4 and 5, skip 6, then take 7 and 8. This gives $j=6,m=2$ and $8\le9<16$. The existence of the short test at this start does not force such a pattern for every start.
