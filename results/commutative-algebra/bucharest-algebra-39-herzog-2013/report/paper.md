# Equations of a numerical semigroup tangent cone

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/commutative-algebra/bucharest-algebra-39-herzog-2013/report) · Proposed proof

## Abstract

Let $H$ be an additive submonoid of the nonnegative integers. Write $w$ for the difference between its extreme minimal generators. The proposed proof bounds the number of minimal equations of the tangent cone of $K[H]$ by $\binom{w+1}{2}$ over every field $K$. It counts minimal monomials in residue classes and compares their degrees with those for an interval of generators. The equality analysis singles out the full intervals beginning at $kw+1$ when there is more than one generator.

## Introduction

### The problem

A numerical semigroup is built by adding together numbers from a short list. How many equations describe the geometry of the resulting curve near its singular point? The proposed bound depends only on the distance between the smallest and largest generators. The argument also identifies exactly when equality occurs. A recent preprint by Sato also treats the bound.

### Method

The two endpoint generators determine residue classes. Within each class only the corners of a set of exponent pairs can contribute new minimal monomials. The equality case requires tracking when the resulting count is strict.

## Statement and source

For any field $K$ and additive submonoid $H\subseteq\mathbb N$ with minimal positive generators $m=n_0<\cdots<n_{e-1}=m+w$, write $\mathfrak m=(t^{n_i})\subset K[H]$. Let $I_H^*$ be the kernel of the map from the standard graded polynomial ring on the generators to $\operatorname{gr}_{\mathfrak m}K[H]$. Then
\[
 \mu(I_H^*)\le {w+1\choose2}.
\]
For $e\ge2$ equality holds precisely when the generators are all the integers from $kw+1$ to $(k+1)w+1$ for some integer $k\ge1$. This is [Herzog–Stamate, arXiv:1308.4644v3, Conjecture 2.1, p. 6](https://arxiv.org/pdf/1308.4644). The paper permits a common divisor. When $e\le1$ there are no equations, with width taken to be zero.

For $m>w$ the arguments also prove the sharper comparison with the interval completion in Conjecture 2.4. The proof uses integer arithmetic in a small set of bounded cases, with code [check.py](check.py) and [output](check.log).

## The two endpoint variables

Assume $e\ge2$. Put $g=\gcd(n_i-m:i>0)$, $W=w/g$, $A=\{(n_i-m)/g\}$. Thus $0,W\in A$ and $\gcd(A)=1$. Set
\[
 E=e-2,\qquad r=W-1-E.
\]
There are $E$ interior indices and $r$ missing indices in the normalized interval. Use a variable $x_i$ for $i\in A$. First impose the projective curve equations $P$, identifying monomials of equal degree $d$ and equal sum $s$ of indices. The ring $B=K[x_i]/P$ has basis the pairs
\[
 (s,dW-s),\qquad s\in dA,\qquad d\ge0
\]
with multiplication by addition. Denote $R=K[x_W,x_0]$.

Write $i=s\bmod W$, $0\le i<W$, and $\epsilon_i=[i>0]$. The pair has coordinates $(p,q)$ in column $i$ if
\[
 s=i+pW,\qquad dW-s=-i+(\epsilon_i+q)W,\qquad d=p+q+\epsilon_i.
\]
In each column the occurring pairs form an upward closed set $C_i\subseteq\mathbb N^2$, since the endpoint variables increment the coordinates. Every column occurs since $A$ generates $\mathbb Z/W$. Call the minimal pairs corners. The number of corners minus one is at most $p+q$ for **any** occurring pair $(p,q)$. Indeed, among the corners strictly before a corner below that pair, first coordinates are distinct and smaller, and afterwards second coordinates are distinct and smaller.

Put $L_0=0$ and $L_i=\min_{C_i}(p+q)$ for $i>0$. Write
\[
 D=\sum_i L_i,\qquad \Delta=\sum_i(\#\text{corners of } C_i-1).
\]
Then $\Delta\le D$. Exactly the $r$ missing indices have $L_i>0$. All corners have degree at most $r+1$. In fact, apart from the constant, a corner is a sum of interior generators. Every partial sum is a corner as well, since removing an endpoint from a partial sum would remove it from the whole sum. The successive positive partial sums have distinct residues, none zero, since a block summing to a multiple of $W$ can be replaced by endpoints. From length two on the partial sums must occupy missing indices because each present index has the corner $(0,0)$ in its column.

## Counting the projective equations

For each corner choose its lexicographically least monomial representative in the interior variables. These monomials form a set $T$ closed under division. Let $b_d$ count them in degree $d$, so $b_0=1$, $b_1=E$ and $\sum_{d\ge2}b_d=r+\Delta$. Let $c_{d+1}$ count degree $d+1$ monomials in the interior variables whose immediate divisors all belong to $T$. Then
\[
 \mu(P)\le {E+1\choose2}+X+\Delta,\qquad
 X=\sum_{d\ge2}(c_{d+1}-b_d).                                      \tag{1}
\]
Indeed, for each minimal nonmember of $T$ impose a relation reducing it to a corner representative times an endpoint monomial. It either reduces the number of interior factors or decreases lexicographic order. The count of these relations is $\sum_{d\ge1}(c_{d+1}-b_{d+1})=\binom{E+1}2+X$. Every monomial now reduces to an $R$-multiple of a corner. Within a column with corners $(p_j,q_j)$ listed by increasing $p_j$, equate the two representatives of the pair $(p_{j+1},q_j)$ coming from adjacent corners. This costs $\Delta$ further relations. At any pair the corners below it form a consecutive interval, so these adjacent relations suffice. This proves (1).

Two useful upper estimates are
\[
 c_{d+1}-b_d\le\frac{E-1}{d+1}b_d,\qquad
 c_{d+1}-b_d\le b_d^{\langle d\rangle}-b_d.                         \tag{2}
\]
For the first, count a possible extension $u x_i$ of a degree $d$ member $u$ with weight $1+\deg_{x_i}u$. The total is $(E+d)b_d$ and every counted child contributes $d+1$. The second is Macaulay's Hilbert function theorem applied to the monomial ideal generated by all degree $d$ nonmembers. In the greedy expansion $b=\sum_{j\le d}\binom{n_j}j$ in decreasing indices the excess is $\sum_j\binom{n_j}{j+1}$. See the [Macaulay expansion and theorem, Oberwolfach Report 27/2010, p. 36](https://publications.mfo.de/bitstream/handle/mfo/3185/OWR_2010_27.pdf?isAllowed=y&sequence=1#page=36).

## Counting the equations that vanish on the tangent cone

The degree $d$ class of the pair with offset $s$ vanishes precisely when $dm+gs$ is expressible with $d+c$ generators for some $c>0$. Distinct surviving offsets are independent by the monomial basis of $K[H]$. Set
\[
 h=g/\gcd(g,m),\qquad a=m/\gcd(g,m).
\]
The condition is that $s-ta\in(d+th)A$ for some integer $t\ge1$. In column $i$, let $j_t=(i-ta)\bmod W$, $u_t=(ta+j_t-i)/W$, $v_t=u_t+th+\epsilon_i-\epsilon_{j_t}$. The vanishing pairs in that column are exactly
\[
 C_i\cap U_i,\qquad
 U_i=\left(\bigcup_{t\ge1} \big(C_{j_t}+(u_t,-v_t)\big)\right)\cap\mathbb N^2.
\]
This follows by subtracting $ta$ in the first ambient coordinate and adding $ta+thW$ in the second. In particular $u_t=\lceil(ta-i)/W\rceil\ge0$ is nondecreasing and $v_t\ge1$. For the last assertion only $i=0$ needs care, and then $u_t\ge1$.

Write $N$ for the sum of the numbers of corners of $C_i\cap U_i$. These give $R$-generators of the vanishing ideal of $B$, hence $\mu(I_H^*)\le\mu(P)+N$. The number of corners of an intersection of two nonempty upward closed planar sets is at most the sum of their counts minus one. Their lower boundaries, viewed as functions of the first coordinate, are nonincreasing step functions. The intersection uses the larger value, with no new jump positions. For $U_i$, any pair $(p,q)$ of $C_{j_1}$ gives the point $(u_1+p,\max(0,q-v_1))$. All corners of $U_i$ have first coordinate at least $u_1$. Thus there are at most $L_{j_1}$ corners beyond the first. Since $i\mapsto j_1$ is a permutation,
\[
 N\le W+\Delta+D.                                                  \tag{3}
\]
If $a\ge W$ then $u_t\ge u_1+t-1$, $u_1\ge1$ and $v_1\ge2$ (when $i=0$ use $j_1=0$ or $u_1\ge2$). One may then replace $D$ in (3) by $\sum_j T_j$, where, writing $(p_0,q_0)$ for the corner in column $j$ of smallest first coordinate,
\[
 T_j=\min\left((p_0-1)_++(q_0-2)_+,\ \min_{(p,q)\in C_j}\{p+(q-2)_+\}\right).       \tag{4}
\]
Here $x_+=\max(x,0)$. For the first entry, all first coordinates of $U_i$ are at least $u_1+\min(p_0,1)$, by treating $t=1$ and $t\ge2$ separately.

## Estimating the sum of distances

Use $\bar A=A\bmod W$, a generating set of size $E+1$ containing zero. For $i>0$ the least length of a sum with residue $i$ is $1+L_i$. Consequently
\[
 D=\sum_{d\ge1}(W-|d\bar A|)\le S_k(r):=\sum_{j\ge0}(r-jk)_+,\qquad
 k=\lceil(E+1)/2\rceil.                                           \tag{5}
\]
Indeed, while $(d+1)\bar A$ is proper, with stabilizer $F$, [Kneser's addition theorem](https://arxiv.org/abs/1303.3539) gives growth by at least $|\bar A+F|-|F|$. The set $\bar A$ meets at least two cosets, so this is at least half of $|\bar A+F|$. If $E=3$ one may take $k=3$ unless $\bar A$ consists of two cosets of the subgroup of order two. This follows because growth at most two requires $|F|=2$ and $|\bar A+F|=4$.

## Main range

The target in this part is $\mu(I_H^*)\le\binom W2+1$. The available increment from $\binom{E+1}2$ to $\binom W2$ is
\[
 G=rE+r(r+1)/2.
\]
By (1) and (3), it suffices to have
\[
 2\Delta+D+X+E+r\le G.                                           \tag{6}
\]
Suppose first $E\ge6,\ r\ge4$ or $3\le E\le5,\ r\ge5$, excluding for the moment the two-coset case at $E=3$. Take $k$ from (5), using $3$ for $E=3$. The first inequality in (2) gives $X\le\beta(D+r)+\gamma r$ with $\beta=(E-1)/3,\ \gamma=0$, except that for $E=5$ use $\beta=1,\ \gamma=2/3$. In this exception only degree two needs the extra term. There are at most $2r$ corners of degree two, since each missing index has at most two pairs of that degree.

For clarity, let
\[
 F(r)=G-(2+\beta)S_k(r)-(\beta+\gamma)r-E-r .
\]
Then $F(r)\ge0$ suffices for (6). Since $S_k(r+k)=S_k(r)+r+k$,
\[
 F(r+k)-F(r)=(k-2-\beta)r+k(E+(k+1)/2-3-2\beta-\gamma)\ge0.
\]
For $E=3,4,5$, the triples $3(F(5),F(6),F(7))$ are respectively $(0,6,7),(0,6,6),(2,9,10)$. For $E\ge6$ it suffices to check $4\le r\le k+3$. For $r\le k$, $F(r)=r(\beta-2+(r+1)/2)-E$, positive already at four. For $k\le r\le k+3$, $F(r)=r^2/2-7r/2+(2+\beta)k-E$. This is at least $(2+\beta)k-E-6>0$, using $k\ge4$.

In the two-coset case write $W=2n$, $A=\{0,z,n,n+z,2n\}$, $0<z<n$, $\gcd(z,n)=1$. In the range under consideration $n\ge4$. Each degree-two product of $x_n$ with an interior variable reduces using an endpoint. The remaining corner representatives in degrees $d\ge2$ are exactly the $d+1$ products of the variables $x_z,x_{n+z}$ for $2\le d<n$. Indeed the number of such factors is fixed modulo $n$ by the offset. At degree $d<n$ no shorter product works, and $n$ factors have offset divisible by $n$ and can be replaced using endpoints. Thus $\Delta=(n-1)(n-2)/2$ and $D=2\Delta$, as each length $2,\ldots,n-1$ reaches two new residues. There are $3+(n+1)$ minimal nonmembers of $T$, so (1) in its counting form and (3) give
\[
 \mu(I_H^*)\le n+4+\Delta+2n+\Delta+D=2n^2-3n+8\le\binom{2n}2+1.
\]

## Two interior variables

Here $E=2$, $A=\{0,b,c,W\}$ with $0<b<c<W$. First, $\mu(P)\le W+2$. A direct proof follows. In each pair of degree and offset, join monomial representatives sharing a factor. Each connected component is already identified by equations of smaller degree, by cancellation and induction. Only links between components have to be added.

For each of $x_b,x_c$ at most one pure-power relation is needed, at the smallest exponent $\alpha_b,\alpha_c$ respectively admitting a representation without that variable. Any such alternative for a pure $x_b$ power contains $x_0$, and for a pure $x_c$ power contains $x_W$, by averages. Above the first exponent one can use the earlier relation times a positive power, connecting to all alternatives. Endpoint powers have no alternatives. If a fiber contains a pure power, its other representatives are connected by the same reasoning, since those with the power's variable share that variable.

With no pure power, distinct components require disjoint two-element supports. Equality of averages allows just the two types
\[
 x_b^i x_c^j \longleftrightarrow x_0^l x_W^k,\qquad
 x_b^i x_W^k \longleftrightarrow x_0^l x_c^j
\]
with positive exponents. Necessarily $i<\alpha_b$, $j<\alpha_c$, since replacing a smaller or equal pure power otherwise connects the sides. In particular $i< W$ and $j<o=W/\gcd(c,W)$.

Scan $i=1,\ldots,\alpha_b-1$. When $i b\equiv t c\pmod W$ has a solution $1\le t<o$ it is unique. The first type requires $j=o-t$ and a strict new high record in $t$, and the second requires $j=t$ and a strict new low. For the first type, an earlier $t'\ge t$ would give a proper subproduct of the left side with offset divisible by $W$, replaceable by endpoints. For the second, an earlier $i'<i$ with $0<j'=t'\le j$ would split $(i,j)$ into $(i',j')$ and $(i-i',j-j')$ satisfying the same congruence. A zero second entry in the latter pair would contradict $i<\alpha_b$. For either pair $(u,v)$ put $K=(cv-bu)/W,\ L=u+K-v$. Both are positive. If $K\le0$, the equality of degree and offset expresses $x_b^u$ using $x_c^v$ and endpoints, since then $u>v$ and $L>0$. If $L\le0$ it expresses $x_c^v$ using $x_b^u$ and endpoints. These contradict the first pure-power exponents. Thus the split gives two proper relations of the second type, connecting the two sides. There are at most $W-1$ record positions with at most one double record. Adding the two pure relations proves the claim. The two support patterns are also discussed in [Li–Roberts, Projective Monomial Curves in projective 3-space](https://www.math.unl.edu/~bharbourne1/slides/aggcaSS/roberts.pdf).

It follows that the sharpened estimate
\[
 N\le W+2D-r+1.                                                    \tag{7}
\]
For a missing column $j$ with $L=L_j$, its contributions to $\Delta$ and to the surplus corner count in the corresponding $U_i$ are each at most $L$. If some shortest pair has $q>0$ the latter is at most $L-1$ by $v_1\ge1$. Otherwise $(L,0)$ is a corner. To have surplus $L$ in $C_j$ requires a corner at every first coordinate $0,\ldots,L$. The first represents $j$ by at least two factors, so $j\ge2b$. The last represents $W-j$ as a sum of $L+1$ coindices in $\{W-b,W-c\}$, necessarily all $W-c$ since $j>b$. Thus $j=W-(L+1)(W-c)<c$. The first corner uses only $x_b$, say $j=u b$. If $L\ge2$ then $j+W<2c$, so a representation of the corner at first coordinate one uses at most one $x_c$. With one $x_c$ it needs more than $u$ copies of $x_b$ since $j+W-c>j$, and with no $x_c$ its length also exceeds $u+1$. The pair from the first corner times $x_W$ dominates it, a contradiction. Thus the only possible exception is $L=1$, $j=2c-W$. This proves (7).

For $r\ge11$, (5) gives $D\le(r+1)^2/4$ at $k=2$. Hence
\[
 \mu(I_H^*)\le 2W+3+(r+1)^2/2-r\le \binom W2+1,\qquad W=r+3 .
\]

## Remaining ranges and verification

For $E=1$ the interior index is a unit modulo $W$, and the constant and the interior powers of degrees $1,\ldots,W-1$ give exactly the corners. Thus $\Delta=0$, $D=r(r+1)/2$, and $\mu(P)=1$. For $a\ge W$, (4) saves at least one per missing column, giving $1+W+D-r\le\binom W2+1$ for $r\ge1$. For arbitrary $a$, (3) gives $1+W+D<\binom{W+1}2$ for $r\ge1$.

For $E=2,\ 3\le r\le10$ and $E=3,4,5,\ 3\le r\le4$, the finite certificate [check.py](check.py) verifies both
\[
 {E+1\choose2}+2\Delta+X+W+D<\binom{W+1}2,\qquad
 {E+1\choose2}+2\Delta+X+W+\sum_j T_j\le\binom W2+1 .
\]
It uses the second upper bound in (2). It enumerates each subset of interior indices with $\gcd(A)=1$ in the indicated ranges. The corners in degree $d$ are exactly $dA$ minus $(d-1)A$ and $W+(d-1)A$. The bound $d\le r+1$ proved above ensures termination with all corners. This check is independent of the multiplicity, the field and the common divisor. Replay from the directory containing the source files with

~~~sh
python3 check.py
~~~

For $1\le r\le3$ with $E\ge2$ in the ranges still needed, $D=r$ by (5) (for $r=3$ the arguments only need $E\ge6$). Thus $\Delta\le r$ and $\sum_{d\ge2}b_d\le2r$. From (2), maximizing over compositions of at most $2r$ beginning at degree two gives $X\le0,1,4$ respectively. The same script checks these three tiny bounds. For $r=3,\ E\ge6$, (6) follows at once.

For $r=2$, $\mu(P)\le\binom{E+1}2+3$. Estimate (3) gives $N\le W+4$ and (7) improves this to $W+3$ for $E=2$. This gives strict inequality in the width bound for all $E\ge2$. Suppose now $g=1$, $m>W$. Each $U_i$ is principal at height zero. Indeed $L_j\le1$ and the earliest corner has $q_0\le2$ by the degree bound, so (4) vanishes. The first coordinate of this generator is at least one. At most one column $C_i$ can have a corner of first coordinate two. Such a corner has degree three and $q=0$, and any two of its factors give a degree-two corner with $q=0$ at the other missing residue, precluding first coordinate two there. Thus $N\le W+1$, and $N\le W$ if $m$ is a multiple of $W$, since then $u_1\ge2$. Altogether the interval bound $\binom W2+W\lceil m/W\rceil-m+1$ follows (the constant term after $\binom W2$ is at least two unless $W\mid m$).

For $r=1$, $\mu(P)\le\binom{E+1}2+1$, $N\le W+2$ for arbitrary shifts. This gives the width bound, strictly if $E>2$. For $g=1$ this case forces $m>W$, since $e=W\le m$ by distinct generator residues modulo $m$, and $m=W$ would make $m+W$ redundant. For $m>W$, each $U_i$ is again principal at height zero, starting at first coordinate at least one. Every corner of $C_i$ has first coordinate at most one. Thus $N=W$, which gives the interval bound if $W\nmid m$. If $m=lW$ with $l\ge2$, all $U_i$ start at $(l,0)$. When $\Delta=0$ the estimate with $N=W$ suffices. When $\Delta=1$ the missing column has both $(0,1),(1,0)$. All vanishing monomials are generated over $B$ by $x_W^l$ and $x_W^{l-1}$ times the representative at $(1,0)$ in that column. Indeed only the missing column at $(l,0)$ cannot be obtained from $x_W^l$ and a member of its column. This gives the interval bound also in the divisible case.
## Full normalized interval and equality

If $r=0$ (including $E=0$), $D=\Delta=0$, so (1) and (3) give $\mu(I_H^*)\le\binom{W+1}2$. For $g=1$ the minimality assumption forces $m>W=w$. All sumsets $dA$ are full. The projective equations are generated by exactly $\binom W2$ independent quadrics (subtract $2W+1$ offsets from $\binom{W+2}2$, and use (1)). The vanishing monomials have exactly the offsets $s\ge m$, first occurring in degree $Q=\lceil m/W\rceil$. One equation per offset in $[m,QW]$ suffices by adding arbitrary offsets at later degrees, and each is necessary by independence in $B_Q$. This remains true for $Q=2$ because the projective quadrics are independent before imposing vanishing. Hence
\[
 \mu(I_H^*)=\binom W2+QW-m+1.
\]
Equality in the width bound holds precisely for $m\equiv1\bmod W$, also when $W=1$.

All cases proved $\mu(I_H^*)\le\binom{W+1}2$, strictly below $\binom{w+1}2$ for $g>1$. For $g=1$ and $r>0$ the only ranges above where the stated comparison alone might reach $\binom{W+1}2$ are the small $r$ cases. At $r=2$ strictness was already proved. At $r=1$, the bound $\binom{E+1}2+1+W$ for $m>W$ is strict for $E\ge2$ and $E=1$ was handled separately. This proves the claimed equality characterization. Moreover, if $m>w$ and $g>1$, then $W<w$ gives $\binom{W+1}2\le\binom w2$, so the interval comparison holds regardless of $g$.

## Checks and limitations

A tempting shortcut subtracts one from $L_j$ in (3) for every nonzero $L_j$ when $a\ge W$. This does not follow from the first-coordinate shift alone. A shortest corner can have $q=0$ while an earlier corner survives translation. Formula (4) retains the earliest corner separately. This is why the sparse-column arguments and the explicit finite checks are included.

The earlier [interior-gap proof](background-396-research.md) required a full two-fold sumset. Here no density assumption is made. A parallel result appears in [Sato, Theorem 1.1, p. 2](https://mathdb.com/pdf/2612.00004v1#page=2), a December 2026 preprint that gives the interval comparison for all Betti numbers of cofinite semigroups and therefore also the width inequality. See [398](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/commutative-algebra/bucharest-algebra-40-herzog-2013/report/paper.md) for its application including the common-divisor case. The argument here is independent and includes the required characterization of equality. A useful independent test is to recompute the finite inequalities using a separate implementation of the planar boundaries and to check the record argument against minimal generators of projective monomial curves.

## References and supporting material

Jürgen Herzog, Dumitru I. Stamate, *On the defining equations of the tangent cone of a numerical semigroup ring* (2013), [arXiv:1308.4644](https://arxiv.org/abs/1308.4644).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)

[check.log](check.log) · [check.py](check.py) · [column.py](column.py)
