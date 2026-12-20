# Equality of ordinary and restricted orders of an additive basis

Write $o(A)$ for the least $h$ such that sums of at most $h$ elements of $A$ cover all sufficiently large integers. Repetitions are allowed. Write $o_*(A)$ for the analogous order with distinct summands. Use infinity when an order does not exist. Take $A\subseteq\mathbb N=\{1,2,\ldots\}$. An optional zero does not change either order.

## An ordinary order criterion

Fix $h\ge 2$. There are fixed sets $D_0,D_1,D_2,\ldots$ of positive integers, depending only on $h$, such that the following holds for every $A$. Form

$$
B_h(A)=D_0\ \cup\ \bigcup_{a\in A} D_a.
$$

Here the subscript on the left indicates the parameter of the construction. On the right each set is indexed by one input integer or by zero. No test on pairs or larger subsets of $A$ is used to form the union.

* The lower and upper asymptotic densities of $B_h(A)$ are $1/h$ and $1$.
* Its ordinary order is either $h$ or $h+1$.
* If $o(A)=h$, the answer to the equality question in Erdős Problem #338 is given by

$$
o_*(A)=h \quad\Longleftrightarrow\quad o(B_h(A))=h.
$$

For $h=1$ the orders always agree. A more precise assertion underlies the criterion. There is a fixed injection $n\mapsto y_n$ on a tail of the positive integers with

$$
y_n=n(\log n)^{1+o(1)}.
$$

Outside fixed initial segments, the integers missed by ordinary sums of at most $h$ terms of $B_h(A)$ are **exactly** the images of the integers missed by sums of at most $h$ distinct terms of $A$. This assertion requires no basis assumption on $A$.

A simpler version uses only ordinary sumsets of periodic sections of $A$. It is proved first. The last section gives sharp bounds for this version. All constants may depend on $h$.

## 1. Ordinary sums of periodic sections

For each $N\ge 2$ fix a list of $R=O_h(\log N)$ maps

$$
c_\ell:\mathbb N\longrightarrow\{1,\ldots,h\}
$$

of periods $O_h(\log N)$ such that each set of at most $h$ elements of $[1,N]$ receives different colors under some map. Intervals in this proof contain integers. The list is independent of $A$. It may be padded so that $R\ge2$.

Put $A_{\ell i}=\{0\}\cup\{a\in A\cap[1,N]:c_\ell(a)=i\}$. For any interval $I\subseteq[1,N]$, the test is

$$
I\ \subseteq\ \bigcup_{\ell=1}^{R}
  (A_{\ell 1}+\cdots+A_{\ell h}).
\tag{1}
$$

Indeed, one of the maps separates the summands of any distinct representation in $I$. Conversely, positive summands taken from different color classes cannot agree. Zeros fill unused positions. Thus for $o(A)=h$, equality of orders is equivalent to (1) on every sufficiently late dyadic interval $I=(2^{j-1},2^j]$ with $N=2^j$.

### Construction of the maps

Let $\psi(x)=\log\operatorname{lcm}(1,\ldots,\lfloor x\rfloor)$ and $\theta(x)=\sum_{p\le x}\log p$, with $p$ prime. The bounds $\psi(x)\asymp x$ and $\theta(x)\asymp x$ follow from

$$
\psi(2m)-\psi(m)\le \log\binom{2m}{m}\le\psi(2m).
$$

For each prime power $p^i\le 2m$, its contribution to the middle expression is $\log p$ times $\lfloor 2m/p^i\rfloor-2\lfloor m/p^i\rfloor$. This factor is zero or one and is one on $(m,2m]$. Sum the left inequality over powers of two for the upper bound. Use $\binom{2m}{m}\ge 4^m/(2m+1)$ for the lower bound. Finally $\psi(x)-\theta(x)=O(\sqrt x(\log x)^2)$ by counting powers of primes at most $\sqrt x$.

Choose $p\le C_h\log N$ with probability proportional to $\log p$. For a given set of at most $h$ integers in $[1,N]$, the product of its positive pairwise differences is at most $N^{\binom h2}$. The total log weight of primes dividing the product is at most $\binom h2\log N$. With $C_h$ large enough, the residues are therefore distinct with probability at least $1/2$. Color the residue classes independently and uniformly. Conditional on distinct residues, separation has probability at least $h!/h^h$.

At each step choose a map separating the largest number of sets still left, breaking ties in a fixed order. Averaging shows that each step removes at least a fixed positive fraction. The initial number is $O_h(N^h)$, which proves the list bound.

## 2. One ordinary sumset in a cyclic group

The next step encodes (1) by ordinary addition in a single group. There will be one possible missing residue per integer in $I$. All other residues will be present.

First choose $R$ different integers $s_\ell\in[0,Z]$ so that

$$
s_{\ell_1}+\cdots+s_{\ell_{h-1}}=(h-1)s_{\ell_h}
\quad\Longrightarrow\quad
\ell_1=\cdots=\ell_h,
\qquad
Z\le R\exp(O_h(\sqrt{\log R})).
\tag{2}
$$

Here is the sphere construction of Behrend type. Set $d=\max(3,\lceil\sqrt{\log R}\rceil)$ and $m=\lceil(dR)^{1/(d-2)}\rceil$. Among the $m^d$ vectors in $\{0,\ldots,m-1\}^d$, at least $m^{d-2}/d\ge R$ have the same squared length. There are at most $dm^2$ possible squared lengths. Encode $R$ such vectors in base $hm$. Neither side of the equation in (2) has a carry. Averages of vectors of equal length have that length only when the vectors coincide. This proves the implication. With $Z=(hm)^d$ the claimed estimate follows from

$$
\log Z\le d\log(2h)+\frac{d}{d-2}\log(dR).
$$

Fix distinct primes $p_1,\ldots,p_h>h$ and put $U=h!\prod_i p_i$. Let $Q$ be the first integer congruent to $1$ modulo $U$ above $(h-1)Z$. Let $P$ be the first integer congruent to $1$ modulo $UQ$ above $hN$. Write $\mathbb Z_b=\mathbb Z/b\mathbb Z$. The group

$$
G=\left(\prod_{i=1}^h\mathbb Z_{p_i}\right)
   \times\mathbb Z_h\times\mathbb Z_Q\times\mathbb Z_P
$$

is cyclic by pairwise coprimality. Its order $M$ satisfies, for large $N$,

$$
M\le N\log N\exp(O_h(\sqrt{\log\log N})).
\tag{3}
$$

Indeed $Q=O_h(Z+1)$, $P\le hN+UQ$, and $R=O_h(\log N)$.

Write coordinates as $(u,\lambda,z,x)$. The vector $e_i$ in the first factor has one in position $i$ and zeros elsewhere. Put $\mathbf 1=\sum_i e_i$, $w_i=1$ for $i<h$ and $w_h=-(h-1)$. Define $C\subseteq G$ by the following list.

1. For every $i,\ell$ and $x\in A_{\ell i}$ include $(e_i,0,w_i s_\ell,x)$.
2. Include $(e_1,1,z,x)$ for every pair $(z,x)$ except $(0,n)$ with $n\in I$. For $2\le i\le h$ include $(e_i,1,0,0)$.
3. For $u=0$ or $u=v e_i$ with $v\notin\{0,1\}$ in $\mathbb Z_{p_i}$, include all $(u,\lambda,z,x)$.

In particular $0\in C$. Here and below $hC$ means a sum of $h$ copies of $C$, with repetitions allowed.

**Claim.** The complement of $hC$ in $G$ consists of the elements $(\mathbf 1,0,0,n)$ for $n\in I$ missing from the union in (1).

Each term affects at most one position of $u$. If $u\ne\mathbf 1$, use one term per nonzero position and fill the remaining positions in the sum with terms having first coordinate zero. There is at least one term from item 3, either for an entry different from both zero and one or for padding. It can supply any required last three coordinates.

For $u=\mathbf 1$ there must be exactly one term with first coordinate $e_i$ for each $i$. To obtain $\lambda=0$ either all terms come from item 1 or all come from item 2. The second choice covers every pair $(z,x)$ except the listed exclusions. For the first choice to produce $z=0$, the equation in (2) must hold modulo $Q$. Both sides lie in $[0,(h-1)Z]$, so it holds over the integers. All terms must use one map. Since $P>hN$, the last coordinate is an ordinary sum with no reduction. This proves the claim at $\lambda=0$.

For $\lambda=r$ with $1\le r<h$, use $r$ terms from item 2, including the first position, and use zero values of $x$ from item 1 elsewhere. There is at least one position of the latter kind. Changing its index from $1$ to $2$ changes the selector coordinate $w_i s_\ell$ modulo $Q$, by (2) and the size of $Q$. Thus the selector needed in the first position can be made nonzero. Any last coordinate is then available. This completes the proof of the claim.

## 3. Passage to a single set of positive integers

Use $N_0=1$ and

$$
N_j=\prod_{i=1}^j(2+\lceil\log_2(i+1)\rceil),\qquad
I_j=(N_{j-1},N_j].
$$

Apply Section 2 to $N=N_j$ and $I=I_j$. Identify $C_j$ with a subset of $\mathbb Z_{M_j}$ by the Chinese remainder theorem. Write $r(n)\in[0,M_j-1]$ for the representative of $(\mathbf 1,0,0,n)$ when $n\in I_j$. All choices of lists, primes and vectors are fixed in advance.

Set $u_j=\lceil\log_2(N_j+1)\rceil$, $v_j=\lceil\log_2(u_j+1)\rceil$ and

$$
T_j=N_j u_j\,2^{\lceil v_j^{3/4}\rceil}.
$$

By (3), $M_j=o(T_j)$. Also $T_{j-1}=o(T_j)$ since the ratios $N_j/N_{j-1}$ tend to infinity. At stage $j$ abbreviate $T=T_j$, $M=M_j$, and define

$$
\begin{aligned}
Y_j&=hT+(h-1)M,& b_j&=hT+hM-1,\\
F_j&=T-(h-1)^2M-1,& Z_j&=T+hM.
\end{aligned}
$$

Start at a sufficiently large fixed index. Include all positive integers up to the preceding endpoint. In $[l,b_j]$, where $l=b_{j-1}+1$, include exactly

$$
[l,F_j]\quad\text{and}\quad
\{T+c:0\le c\le hM,\ c\bmod M\in C_j\}.
\tag{4}
$$

This defines $B_h(A)$. The point $Z_j$ belongs to the set since $0\in C_j$. Only the positive values in item 1 of Section 2 depend on $A$. Take $D_0$ to consist of all fixed entries of (4) and the initial segment. For each $a>0$, take $D_a$ to consist of entries contributed by item 1 with $x=a$, in all stages where $a\le N_j$. This gives the asserted union.

For readability drop the stage index on $F,Z,Y,b$. Since $l=o(T)$, $M=o(T)$, the starting index can be chosen so that always

$$
l\le hl\le F<T\le Z<Y\le b,\quad
(h-1)Z+l\le hF,\quad
(h+1)l\le Y,\quad (h+1)F\ge b.
$$

Ordinary sums of at most $h$ terms cover $[l,Y-1]$. The single terms in $[l,F]$, the $h$-term sums in $[hl,hF]$, and $h-1$ copies of $Z$ plus $[l,F]$ give overlapping intervals. Their last endpoint is $(h-1)Z+F=Y-1$. Sums of $h+1$ low terms cover $[Y,b]$.

A sum of at most $h$ terms in $[Y,b]$ must consist of exactly $h$ terms from the second set of (4). A later term exceeds $b$. With fewer terms or a term at most $F$, the sum is at most $(h-1)Z+F$. Hence for $0\le r<M$, a necessary condition to obtain $Y+r$ is $r\in hC_j$. It suffices as well. If the least nonnegative representatives of the $h$ residues sum to $r+qM$, then $0\le q\le h-1$. Add $(h-1-q)M$ to one representative. It stays below $hM$ and the $h$ shifts by $T$ now give exactly $Y+r$.

By Section 2, the only missing integers at this stage are $y_n=Y_j+r(n)$ for the missing $n$ in $I_j$. These images are distinct both within and between stages. As $n\to\infty$ in $I_j$,

$$
1\le N_j/n\le 2+\lceil\log_2(j+1)\rceil
       =(\log n)^{o(1)}.
$$

This follows from $N_{j-1}\ge 3^{j-1}$. The formula for $T_j$ now gives the claimed scale of $y_n$.

Every stage has a nonempty interval $[Y,b]$ inaccessible to $h-1$ terms. Thus the ordinary order is exactly $h$ if the set of missing integers is finite, and $h+1$ otherwise. For an original basis of order $h$, the restricted order cannot be less than $h$. This proves the equivalence.

Finally, at $F$ the proportion of occupied integers tends to one since $l=o(T)$. At $b$ it tends to $1/h$ since the second part of (4) has size $O_h(M)$. On $[l,F]$ the proportion is nondecreasing. On $[F,b]$ it is at least $(F-l+1)/b$. These estimates prove both density assertions.

## 4. Sharp bounds for the periodic section test

The number of maps and the largest period in Section 1 must each be of order at least $\log N$ in the worst case. More precisely, for each $h\ge2$ there is one basis $A$ of positive lower density with $o(A)=o_*(A)=h$ and arbitrarily large $N$ such that any list giving (1) on $[N/2,N]$ has the following properties.

* It contains $\gg_h\log N$ maps, even if they need not be periodic.
* If all maps are periodic, at least one has period $\gg_h\log N$, even if the list has no size bound.

The maps may depend on $A$. These lower bounds concern (1) only.

### An order two construction

Construct $U$ in stages. Let $L=2^{j^2}$, $W=\lfloor L^{3/4}\rfloor$, $b=2L+4W$. Write $a$ for one plus the preceding endpoint, so $a=o(L)$. Begin far enough out, with all earlier positive integers included. Put

$$
\Lambda=\operatorname{lcm}(1,\ldots,\lfloor c\log L\rfloor)
$$

for a fixed sufficiently small $c>0$. By the upper bound for $\psi$, $\Lambda\le W$. Choose $X\subseteq[L,L+W]$ of size $k=\lfloor L^{1/5}\rfloor$ containing $L,L+\Lambda$ such that sums of distinct unordered pairs in $X$ are all different. Starting with the two required elements, a new value $x$ must avoid existing elements and collisions $x+y=u+v$ with $y,u,v$ already present. At most $k+k^3<W$ values are excluded for large $L$. Two different new pairs cannot collide.

Let $S$ be the set of sums of distinct pairs in $X$ and set $z=3L/2$. On this stage use the rule

$$
U\cap[a,b]=\big([a,L-2W]\setminus\{s-z:s\in S\}\big)\ \cup\ X\ \cup\ \{z\}.
$$

In particular both $[a,L/2-1]$ and $[L/2+2W+1,L-2W]$ are intact. The first interval and the distinct pair sums within and between the two intervals cover $[a,2L-4W-1]$. Indeed the three sum intervals are

$$
[2a+1,L-3],\quad
[a+L/2+2W+1,3L/2-2W-1],\quad
[L+4W+3,2L-4W-1].
$$

They overlap for large $j$, and the first overlaps the first intact interval. For every $t\in[2L-4W,b]\setminus S$, $t-z$ lies in $[a,L-2W]$ and survives all deletions. The remaining targets $s\in S$ have their designated pairs in $X$.

For each $s\in S$ this is its unique representation by at most two distinct elements of $U$. A term at most $L-2W$ plus a term at most $L+W$ gives less than $2L$. A pair using $z$ would require the deleted $s-z$. There is no single term equal to $s$. In fact the distance from $S$ to $U$ tends to infinity since $z$ is the last term up to $b$ and $\max S\le b-2W$.

Thus $o(U)=o_*(U)=2$. Its lower density is $1/2$. At $b$ the proportion tends to $1/2$, and the initial interval of the stage up to $L-2W$ omits at most $k^2=o(L)$ terms, all above $L/2-1$. The same endpoint comparison as in Section 3 applies.

### Transfer to any order

Set $m=h-1$ and

$$
E=\{1+jm:0\le j\le m-2\},\qquad A=\{mu:u\in U\}\cup E.
$$

For $m=1$ the set $E$ is empty. The lower density is $1/(2m)$. For a large integer of residue $r\in[0,m-1]$ modulo $m$, subtract $r$ distinct terms of $E$. The remaining multiple of $m$ needs at most two distinct terms from the scaled copy of $U$. Thus $o_*(A)\le h$.

Write $\sigma=\sum_{e\in E}e$. For $s\in S$, any distinct representation of $ms+\sigma$ must use all $m-1$ terms of $E$, by the residue modulo $m$. With at most $h$ terms this forces the unique scaled pair for $s$. Even with repetitions, at most $m$ terms cannot suffice. For $m\ge2$ the number of terms from $E$ would have to be $m-1$, leaving at most one term $mu$ with $u=s+O_h(1)$. The distance estimate excludes it, and terms of $E$ alone give a bounded sum. For $m=1$ use the single-term exclusion above. Hence $o(A)=o_*(A)=h$.

Take $N=4mL$. All the targets $ms+\sigma$ lie in $[N/2,N]$ for large $j$. Their unique distinct representations force the list of maps to distinguish every pair of elements of $\{mx:x\in X\}$. The $k$ color vectors must be different, so a list of length $R$ satisfies $h^R\ge k$. Also $mL$ and $m(L+\Lambda)$ agree modulo every integer up to $\lfloor c\log L\rfloor$. A list with all periods in that range cannot distinguish them. This proves both lower bounds.
