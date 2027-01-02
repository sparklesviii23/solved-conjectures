# Positive residues and exact contact counts for Erdős 261(ii)

The next construction separates two issues. Arithmetic tail identities and high empirical entropy hold along explicit infinite digit sequences for **every** start. The open question concerns particular boundary contacts on those sequences.

## 1. An unconditional family of arithmetic orbits

Fix an integer $n\ge2$. Define
$$
 R_n=n,\qquad R_j=1+((2R_{j-1}-1)\bmod j)\quad(j>n).
$$
Here $\bmod j$ takes values from $0$ through $j-1$. Then $1\le R_j\le j$ and
$$
 R_j=2R_{j-1}-j b_j,\qquad b_j=\mathbf 1_{2R_{j-1}>j}.
$$
At a greedy equality this path skips the term and keeps the positive representative $j$. For any $k\ge n$ let $x_k=\sum_{i\ge1} b_{k+i}2^{-i}$ and $F(x_k)=\sum_{i\ge1}i b_{k+i}2^{-i}$. Unrolling the recurrence gives
$$
 R_k=kx_k+F(x_k)\in\mathbb Z,\qquad
 \frac{n}{2^n}=\sum_{j>n} b_j\frac{j}{2^j}.
$$
Both $R_k$ and $k+2-R_k$ stay positive and grow at most linearly. This precludes eventually constant digits by doubling the corresponding remainder. The rational separation and entropy proofs in [endpoints.md](endpoints.md) and [empirical.md](empirical.md) therefore apply without any nontermination hypothesis to this family. They only need the integer recurrence and these bounds. In particular these positive-residue words have lower limiting empirical conditional entropy at least $1/2$ bit per digit on prefixes for each fixed memory length. The identities and the entropy bound by themselves cannot contradict one another.

## 2. Counting finite representations at every possible end

Call a prefix strict when its scaled remaining target $r_k$ satisfies $0<r_k<k+2$. Every finite representation has strict prefixes up to its last term, since its remaining finite sum is positive and less than the entire available tail. As in [proof.md](proof.md), all indices must be larger than $n$. An infinite representation with both infinitely many chosen and infinitely many omitted terms has strict prefixes forever.

For a strict prefix define $z_k=2r_k-(k+2)$. At step $j$ the next scaled amount before taking the digit is $2r_{j-1}=j+1+z_{j-1}$. Strict continuation forces a skip when $z_{j-1}<0$, forces a take when $z_{j-1}>0$, and allows both when $z_{j-1}=0$. In the skip case $z_j=2z_{j-1}+j$ and in the take case $z_j=2z_{j-1}-j$. Thus every strict path has the same absolute coordinates
$$
 h_n=n-2,\qquad h_j=|2h_{j-1}-j|.
$$
An exact finite end at $j$ is possible precisely from a strict prefix with $z_{j-1}=-1$. A cofinite expansion obtained by skipping at $j$ and taking all later terms is possible precisely from $z_{j-1}=+1$.

Let $Z_k=2R_k-(k+2)$ for the canonical positive-residue path and put $s_j=\#\{i:n\le i<j-1,\ h_i=0\}$. This counts strict binary choices made before step $j$. The number of finite representations whose final exponent is $j$ is exactly
$$
 \begin{cases}
 0 & h_{j-1}\ne1,\\
 \mathbf1_{Z_{j-1}=-1} & h_{j-1}=1,\quad s_j=0,\\
 2^{s_j-1} & h_{j-1}=1,\quad s_j\ge1.
 \end{cases}
$$
Indeed at each zero every prefix produces two distinct next prefixes of opposite signs. Until the next zero the sign map is odd, so the two signs remain equally frequent whenever the absolute coordinate is nonzero. Prefixes that reach the same state are still different representations. The count of cofinite expansions whose last omission is $j$ is the same with $+1$ replacing $-1$.

In particular, infinitely many zero visits give continuum many infinite expansions of the rational $n/2^n$, by making independent choices at all zeros. Conversely, if only finitely many zeros occur then there are only finitely many forever-strict paths and at most countably many cofinite paths with all indices larger than $n$.

## 3. Exact obstruction

The universal assertion fails if and only if there is a start $n\ge2$ of one of these types.

* **No unit visit.** $h_k\ne1$ for every $k\ge n$.
* **One-sided visits.** There is at least one $k\ge n$ with $h_k=1$, and every such $k$ has $Z_k=+1$ and no earlier zero of $h$.

The proof is the finite count above, together with the direct identity for $n=1$. If a failing path has only finitely many unit visits, then either it had none at all or the last one triggers a fresh start with no unit visit. Indeed after $h_{j-1}=1$, the next absolute state is $h_j=j-2$, exactly that of start $j$. Consequently, to prove the universal assertion it is necessary and sufficient to prove **both** of the following.

1. Every absolute path started at $h_n=n-2$ reaches 1 at least once.
2. There is no positive-residue path with infinitely many unit visits, all signed $+1$, and no zero visit.

The first would imply infinitely many unit visits for each start by the fresh-start observation. The second is required because a $+1$ visit by itself gives only a cofinite expansion. Neither requirement follows from the empirical entropy estimate.

## 4. Infinite subcases and finite checks

For a path with no unit visit, infinitely many zeros would establish the continuum claim of Erdős 261(iii) for that rational while disproving 261(ii). Finitely many zeros instead leave a tail with $h_k\ge2$ everywhere, with no possible choice of strict digit after the last split. In the other obstruction, infinitely many one-sided positive unit visits give countably many cofinite expansions and exactly one forever-strict expansion. An infinite path with both infinitely many zeros and infinitely many unit visits necessarily yields finite solutions at every unit visit following its first zero.

For $n=2$, the initial state $h_2=0$ gives a split. The first unit contact is $h_5=1$ with $Z_5=+1$. The opposite sign from the split yields the expansion $w_2=w_4+w_5+w_6$. The ordinary greedy expansion ends at 8. This illustrates why retaining the sign and the zero history matters.

Run `python3 check_contacts.py` from this directory. The script tests the count formulas against direct branching on both possible digits at each step, aggregating multiplicities but using no sign rules for those direct counts. For starts 2 through 256 and levels through 4096 it counted 375 finite expansions and 413 cofinite expansions with last omission after the start. These are counts with multiplicity over all starts and endpoints tested.

## 5. A uniform bound on contact frequency and the number of representations

All logarithms in this section are to base two. Define
$$
 C_n(X)=\#\{k:n\le k\le X,\ h_k\in\{0,1\}\}.
$$
Then, uniformly over $n\ge2$,
$$
 C_n(X)\le \left(\frac13+o(1)\right)\frac{X}{\log X}.
$$

**Proof.** Fix $0<\delta<1$. The quantitative estimate in [the local distribution argument, Section 2](local.md) with $d=1$ and $\varepsilon=\delta/2$ bounds the number of starts $m\le X$ with a special step within $(3-\delta)\log m$ steps of the start by
$$
 O_\delta\big((\log X) X^{1-\delta/64}\big)=o(X/\log X).
$$
Indeed in slab $2^\ell-\ell+1\le m\le 2^{\ell+1}-\ell$ the tested length is $\ell-1+\lfloor(2-\varepsilon)\ell\rfloor$, which exceeds $(3-\delta)\log m$ for sufficiently large $\ell$. Multiply the exceptional proportion by the slab size and sum the resulting geometric bounds. This uses the power saving, not just the density-one statement.

For each contact at $k\ge4$, define its reset index $m$ as follows.

* If $h_k=1$, then $m=k+1$ and $h_m=m-2$.
* If $h_k=0$, then $h_{k+1}=k+1$ is not a contact. Take $m=k+2$, for which $h_m=m-2$.

Thus a fresh absolute trajectory from $m$ agrees with the old one from that point onward. If the next contact is at $k'$, then $k'\ge m$ and the first special step of the fresh start is precisely $k'+1$. To check this, use $2R_{j-1}=j+1+Z_{j-1}$, so a special step occurs exactly when $h_{j-1}\in\{0,1\}$. The positive-residue and ordinary greedy paths agree until that step. Reset indices of different contacts are distinct because $k'\ge m$.

Now discard contacts below $X/(\log X)^2$, the last contact through $X$, and contacts whose reset index belongs to the exceptional set above. These account for $o(X/\log X)$ visits in total. For every other contact,
$$
 k'-k\ge k'+1-m>(3-\delta)\log m
 \ge (3-\delta)(\log X-2\log\log X).
$$
The successive gaps are disjoint and their sum is at most $X$. Taking the upper limit of $C_n(X)\log X/X$ and then letting $\delta$ decrease to zero proves the bound. $\square$

Let $M_n(X)$ count the finite representations of $w_n$ with largest index at most $X$. By Section 2, the number of choices of an endpoint is at most $X$, and the multiplicity at any endpoint is at most $2^{C_n(X)}$. Thus
$$
 M_n(X)\le X\,2^{C_n(X)}
 \le 2^{(1/3+o(1))X/\log X}.
$$
The same bound holds for cofinite expansions with last omission through $X$. Moreover the set of numbers $\sum_{j>n}b_j2^{-j}$ coding forever-strict expansions has Hausdorff dimension zero. Its prefixes through $X$ cover it by at most $2^{C_n(X)}$ intervals of length $2^{-X}$, whose total $s$-power length tends to zero for every $s>0$. Adding the countably many finite or cofinite expansions preserves dimension zero. This argument allows continuum many strict expansions. It is an upper bound and does not force any contact.
