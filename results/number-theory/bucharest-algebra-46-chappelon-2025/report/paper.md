# Localizing the peak and counting stable types

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-algebra-46-chappelon-2025/report) · Partial result

## Abstract

Write $n(g,t)$ for the number of numerical semigroups of genus $g$ and type $t$. Put $d=g-t$. A binary encoding and estimates for missing differences give $n(g,g-d)=C2^d+O(\beta^d)$ in the stable range $g\geq3d-1$, with $C>0$ and $\beta<2$. The leading term implies eventual strict growth in $d$. A separate estimate bounds the location of the maximum. Unimodality of every full row remains open.

## Introduction

### The problem

Numerical semigroups with the same number of missing integers can be grouped by the kinds of gaps they have. Do the group sizes rise to a single peak and then fall? An asymptotic estimate establishes the direction of change along part of each sufficiently large row and narrows the possible location of the peak. The full single-peak assertion remains open.

### Method

Increasing the type by one decreases the defect by one. The stable asymptotic therefore describes the right end of the row in reverse order. A uniform error estimate permits comparison of neighboring entries.

## Statement of the problem

[Chappelon et al., Conjecture 4.2](https://arxiv.org/pdf/2507.15006) asks for unimodality of the number $n(g,t)$ of cofinite additive submonoids $H\subseteq\mathbb N$ with genus $g$ and type $t$, over **all** $1\le t\le g$ for every $g\ge1$. Here type is the number of gaps $x$ for which $x+(H\setminus\{0\})\subset H$.

The argument gives the following asymptotic results. Write $d=g-t$ and $\phi=(1+\sqrt5)/2$.

1. For the stable counts there is a constant $C>0$ and some $\beta<2$ such that
   \[
        n(g,g-d)=C\,2^d+O(\beta^d)\qquad(g\ge3d-1).
   \]
   In particular the stable counts are eventually strictly increasing in $d$. The constant is an explicit expectation given below.
2. There is an absolute $d_0$ such that for every sufficiently large $g$, the row restricted to
   \[
          \lceil 7g/27\rceil\le t\le g-d_0
   \]
   is unimodal. Every global mode lies in this interval, at
   \[
                 t=\frac{5-\sqrt5}{10}g+O(\log g).
   \]
   There can be at most two global modes, necessarily consecutive. In fact there is strict log-concavity around the peak. The discarded lower types have uniformly exponentially smaller counts than the peak.

Neither the inequalities between neighboring lower types nor all bounded cases follow. In particular these results do not prove the conjecture. The argument below uses one external growth estimate and elementary counting.

## 1. Binary word description

Let $m$ be the multiplicity and write $H=\{0\}\cup(m+T)$, where $T$ contains zero and is cofinite. If $T=\mathbb N$, the semigroup is ordinary of type $g$. Otherwise put $F=\max(\mathbb N\setminus T)$ and use the indicator word $w_0,\ldots,w_F$ of the gaps of $T$, so $w_0=0,w_F=1$. Write $s$ for the number of ones at internal positions. Then $g=m+s$.

A positive integer $k$ is a gap which is not pseudo-Frobenius precisely if $k+T\not\subseteq T$. Indeed the latter means $k+(H\setminus\{0\})\not\subseteq H$ and also implies $k\notin H$. Thus $d$ counts the distances of occurrences of 0 followed by 1. Write $Z$ for the number of missing distances among $1,\ldots,F$. Then
\[
           F=d+Z,\qquad m=g-s,\qquad a:=F-m=s+Z-t .
\]
A missing distance $k$ requires $w_k=0,\ w_{F-k}=1$, so $Z\le(F-1)/2$ and $d\le F\le2d-1$. The correspondence is one-to-one subject to $m\ge1$ and the closure condition $m+T+T\subseteq T$. For $a<0$ this is automatic. For $a\ge0$ it says
\[
 \text{there is no }i+j+k=a\text{ with }i,j\in A,\ k\in B,\qquad
 A=\{i:w_i=0\},\quad B=\{k:w_{F-k}=1\}.                         \tag{1}
\]
Both sets include zero. If $2a<F$, this only uses disjoint fringes of the word. Otherwise $F\ge2m$ and the semigroup has depth at least four, since the conductor is $F+m+1$. Each gap of $T$ is an attained distance from 0, so $s\le d-1$, and $Z\le d-1$. Thus $a\le2d-2-t$. In the stable range $t\ge2d-1$ every word of cotype $d$ therefore works.

The argument will use [Zhu, *Sub-Fibonacci behavior in numerical semigroup enumeration*, Theorem 1.5, p. 2](https://arxiv.org/pdf/2202.05755#page=2): the number of genus-$g$ semigroups of depth at least four is $O(1.56^g)$, by the stated limsup bound $<1.55$. The arguments only need this estimate away from the stable range.

## 2. Two estimates on independent random bits

Give the internal bits independently probability $p$ of one, $q=1-p$ of zero. All bounds below are uniform for $7/20\le p\le1/2$. Natural exponentials $e^{-c n}$ allow changing positive constants $c$.

**A graph observation.** For graphs on $O(n)$ vertices of maximum degree at most $L=\lfloor\sqrt n\rfloor$, all independent sets are covered by $\exp(o(n))$ vertex sets each spanning $o(nL)$ edges. Use a fixed tie-breaking order, repeatedly taking a maximum-degree vertex while that degree is at least $\sqrt L$. If it is outside the independent set, discard it. If inside, record it and discard it and all its neighbors. The recorded list as an unordered set determines the procedure. Its size is $O(n/\sqrt L)$, hence there are $\exp(o(n))$ choices. The remaining vertices together with the recorded ones give the desired cover, since the latter have no neighbors left.

### Missing distances

Let $R=\max\{F-k:k\text{ is missing}\}$, zero if none. Then
\[
      \mathbb E_p[2.01^Z\,\mathbf1_{R\ge b}]=O(e^{-c b})\quad(b\ge1).
                                                                    \tag{2}
\]
Fix a positive value $R=n$, so the least missing distance is $m'=F-n$. Only internal bit positions in $[1,n]\cup[F-n,F-1]$ matter. There are at most $2n$. At distance $m'$ the $n-1$ internal edges are a union of paths, hence include a matching of at least $(n-1)/2$ edges. Thus the event has probability at most $(1-pq)^{(n-1)/2}$.

If there are fewer than $L=\lfloor\sqrt n\rfloor$ missing distances or the $L$-th smallest, $k$, has $F-k<n/100$, then $Z\le L+n/100$. The matching bound absorbs $2.01^{L+n/100}$ exponentially. Otherwise choose the $L$ smallest missing distances in $\exp(o(n))$ ways. On the two possible bit values at each relevant position form a graph of forbidden pairs, joining value 0 at $i$ to value 1 at $i+j$ for each chosen distance $j$, using internal positions only. It has maximum degree $\le L$ and at least $L(F-k-1)$ edges. A compatible word chooses an independent set. By the graph observation, in each covering set with any compatible word at least $F-k-o(n)$ bit positions must be fixed, since deleting one possible value removes at most $L$ edges.

For the other possible missing distances, bound the weight $2.01^Z$ by charging the chosen ones $2.01^L$ and allowing all further candidates $j>k$ meeting the necessary test $w_j=0,w_{F-j}=1$. Group positions into reflected pairs. The central singleton cannot pass the test. For a pair with $u\in\{0,1,2\}$ candidate orientations and $f\in\{0,1,2\}$ fixed bits, its total probability mass times this upper weight is at most
\[
                            2^{0.34u-0.4f}.
\]
Indeed for $f=0$ the mass is $1+1.01u\,pq$. With one bit fixed it is at most $q$ when $u=0$ and at most $q+1.01pq$ otherwise, as the two opposite orientations cannot both occur. With two fixed it is at most $q^2$ when $u=0$ and at most $\max(q^2,2.01pq)$ otherwise. These estimates give the displayed inequality throughout the indicated range. A fixed central singleton also satisfies the bound. The sum of the $u$ is at most $F-k$, while the sum of the $f$ is at least $F-k-o(n)$. This gives a factor $2^{-0.06(F-k)+o(n)}$, exponentially small because $F-k\ge n/100$. Summation over $n\ge b$ proves (2).

### Closure at depth three

For $0\le 2a<F$ let $E_a$ be the event (1). It follows that
\[
                         \mathbb P_p(E_a)\le e^{o(a)}M^{a/2},           \tag{3}
\]
with
\[
 M=\begin{cases}
       0.286& .35\le p\le .36,\\
       0.307& .36<p<.382,\\
       0.375& .382\le p\le .5 .
    \end{cases}
\]
Here the notation means a uniform upper logarithmic error $o(a)$ as $a\to\infty$.

On $1,\ldots,a-1$ the membership bits of $A$ and $B$ are independent, with probabilities $q,p$ respectively. Choose the first $L=\lfloor\sqrt a\rfloor$ members of $B$ in this interval, or all if fewer. Write $l$ for the largest chosen if there are $L$, otherwise $l=a$. This costs $\exp(o(a))$ choices and forces at least $l-O(L)$ positions outside $B$. For $L$ chosen values $j$, the forbidden edges $i+i'=a-j$ for distinct $i,i'\in[1,a-1]$ form a graph of degree $\le L$ and at least $L(a-l-2)/2$ edges. By the observation, $A$ lies in one of $\exp(o(a))$ sets permitting at most $(a+l)/2+o(a)$ positions. For $l=a$ this last constraint is automatic.

For each reflected pair $\{i,a-i\}$ in this interval keep the constraints that both positions cannot belong to $A$, and that membership in $A$ excludes the opposite position from $B$. These follow from (1) with a zero summand. Let $u$ be the number of positions permitted for $A$, and $v$ the number forbidden for $B$. An upper bound for the mass in that pair is the corresponding entry of the following matrix (rows and columns indexed $0,1,2$):
\[
 \begin{pmatrix}
 p^2&p^2q&p^2q^2\\
 p^2+pq^2&pq&pq^2\\
 p^2+2pq^2&p^2q+pq^2(1+q)&pq^2(2-p)
 \end{pmatrix}.
\]
These entries follow by allowing either no $A$ member or exactly one and summing. The argument ignores any required memberships in $B$. Each entry is $\le M(3/2)^{u-v/2-1}$. The rational interval check in [check.py](check.py) verifies this by splitting $[.35,.5]$ into subintervals of width $10^{-4}$ and squaring to avoid radicals. In total $\sum u\le(a+l)/2+o(a)$, $\sum v\ge l-o(a)$. The number of pairs is $a/2+O(1)$ and the possible unpaired central index costs only a bounded factor. Multiplication proves (3).
## 3. Weighted truncation

For $p\in[.35,.5]$ set
\[
 \lambda=q/p,\qquad \kappa=p/q^2,\qquad B_p=q^{-d}\lambda^t,\qquad
 p_*=(3-\sqrt5)/2.
\]
If $F=d+z$ and $a=s+z-t$, the reciprocal of the probability of a word is exactly
\[
                    q B_p\,\lambda^a\kappa^z .                     \tag{4}
\]
The following bound holds for every fixed $a\ge0$ with $2a<F$, every $0\le z\le Z$ (including a word-dependent $z$) and $b\ge0$:
\[
 \mathbb E_p[\lambda^a\kappa^z\,\mathbf1_{E_a}\mathbf1_{R\ge b}]
                         \le C_1 e^{-c(a+b)}.                       \tag{5}
\]
For $p\le p_*$, $\kappa\le1$ and (3) gives exponential decay even if $\lambda$ is increased slightly: $(13/7)^2(.286)<1$ and $(16/9)^2(.307)<1$. Use Hölder with (2) to include the event $R\ge b$. For $p\ge p_*$, (3) gives exponential decay after multiplication by $(\phi+\epsilon)^a$ for some $\epsilon>0$, since $\phi^2(.375)<1$. To apply Hölder note that
\[
         \frac{\log\kappa}{\log 2}+\frac{\log\lambda}{\log\phi}\le1.
\]
The left side is a positive linear combination of $-\log p,-\log q$ and is convex with endpoint values 1 on $[p_*,1/2]$. Replacing $2,\phi$ by $2.01,\phi+\epsilon$ in the denominators leaves a uniform strict margin by compactness. Choose positive Hölder weights summing to one, bounded away from zero, at least as large as the two revised fractions. Apply (2) to the distance factor and (3) to the closure factor. This proves (5). For $a<0$, the same argument with the closure factor omitted gives the bound $C_1\lambda^a e^{-cb}$.

For $1\ll b<d/3$ fix both internal fringes of length $b$ and let $z=Z_b$ count missing distances $F-j$ with $1\le j\le b$. This is determined by the fringes: $F-j$ is missing exactly when $j\notin A+B$. Put $F=d+z$ using this truncated count and let $u$ count ones in the two fringes. Define the finite sum
\[
 M_b(g,t)=
 \sum_{\text{fringes}}\ \sum_{\substack{a\le b\\ a<0\text{ or (1) holds}}}
             \binom{d+z-1-2b}{t+a-z-u}.                             \tag{6}
\]
As usual the binomial coefficient is zero outside its natural range. This counts arbitrary fillings of the middle of the word. In this formula $a=F-m$, and when $a\le b$ the multiplicity is automatically positive. True words of depth at most three and truncated words coincide whenever $R\le b$ and $a\le b$. All discrepancies lie among words with $a>b$ satisfying (1) at depth three or with $R>b$ on one of the two sides. Formula (4) applies on both sides, since the truncated count is always $\le Z$. Summing (5) over $d\le F\le2d-1$ and the $O(d)$ possible nontrivial values of $a$ per $F$ gives
\[
       |n(g,t)-M_b(g,t)|\le O(d^2 B_p e^{-c b})+O(1.56^g).             \tag{7}
\]
The last summand can be omitted whenever $t\ge2d-1$. The number of possible negative $a$ for a fixed $F$ is still $O(d)$ even when $t\gg d$, since $s$ ranges from 0 to $F-1$. If $p\le .49$, (7) holds also for the version $M_b^\circ$ of (6) restricted to $-b\le a\le b$, since $\lambda>1$ uniformly there.

### Stable count

For $t\ge2d-1$ take $p=.5$ and $b=\lfloor d/5\rfloor$. Every filling in (6) has $a<0$ since $s\le F-1$ and $z\le b$. Summing the binomials gives
\[
                        M_b(g,t)=2^{d-1}\mathbb E_{1/2}2^{Z_b}.
\]
In the expectation take $A,B$ to be independent random subsets of the positive integers with inclusion probability $1/2$, and include zero in both. Put $Z_\infty=\#\{j>0:j\notin A+B\}$. This agrees with the fringe law on every finite interval. By (2), for $b'>b$ the difference of the expectations through $b'$ and $b$ is $O(e^{-c b})$, by using any word of length $F+1>2b'+1$ and observing that a change requires $R>b$. Monotone convergence and (7) prove assertion 1, with
\[
                        C=\tfrac12\mathbb E\,2^{Z_\infty}.
\]

## 4. Shape of the row

Uniformity is important here since a limiting bell curve alone would leave the adjacent-count question undecided.

Take $p=\min(t/d,1/2)$ when $t/d\ge.35$. Choose $b=\lceil K\log d\rceil$ with $K$ a sufficiently large absolute constant. In comparisons at up to three consecutive indices use the **same** $b$, which may differ by $O(1)$ from this prescription. Then (7) has error $O(B_p d^{-5})$. Indeed, if $t<2d-1$ and $t/d\ge1/2$, $B_p=2^d$ and $g<3d$. In this case depth four can only occur if $F\ge2m$ and $s\le d-1$, giving $2(t+1)\le F\le2d-1$. Thus it is absent for $t\ge d-1$. For the intermediate region $d/2\le t<d-1$ use the following sharper observation. If $F\ge2m$ then $m$ itself is a missing distance only when $m+T\subseteq T$, which indeed holds by closure. Hence $R\ge F-m\ge F/2$. Consequently all such words at $p=.5$ have total count $O(d\,2^d e^{-c d})$ by (2) and (4), without invoking Zhu there. For $.35\le t/d\le .5$, the rate
\[
 \frac{\log B_p}{g}=\frac{-p\log p-q\log q}{1+p}
\]
is minimized at one of the two endpoints (the derivative changes sign from positive to negative at $p_*$). Both endpoint exponentials exceed 1.56. Thus Zhu's estimate is exponentially smaller as claimed.

A second estimate is $M_b(g,t)\gg B_p/\sqrt d$, and the same for $M_b^\circ$ when it is used. To see this, give the fringes their Bernoulli probabilities. By (2) a fixed positive fraction of the probability has $z$ bounded by an absolute constant. When $t/d\le1/2$ use $a=-1$. Otherwise choose $s=\lfloor d/2\rfloor-z-1$, giving $a<0$. In both cases the number of ones needed in the middle differs from its mean by $O(b)$ and the middle has length $d+O(b)$. The binomial point probability is $\gg d^{-1/2}$ uniformly, by Stirling's formula and $b=O(\log d)$. The factor $\lambda^a\kappa^z$ in (4) stays bounded below on these choices. This proves the claimed lower bound, so the approximation is accurate to relative error $O(d^{-4})$.

**Central range.** Suppose three consecutive types have $.35\le t/d\le .49$. Use $M_b^\circ$ with common $b$. Each term in the mixture has numerator parameter $N=d+z-1-2b$ and lower parameter $k=t+a-z-u$. All these terms are positive since $k=t+O(b)$ and $N=d+O(b)$. Its successive ratio as $t$ increases by one and $d$ decreases by one is
\[
          \rho(N,k)=\frac{(N-k)(N-k-1)}{N(k+1)}
                       =\frac{(1-p)^2}{p}+O(b/d).                  \tag{8}
\]
Moreover $\rho(N-1,k+1)\le \rho(N,k)(1-c_2/d)$ for some absolute $c_2>0$. Indeed the first two numerator factors decrease by two each and the denominator increases, as $(N-1)(k+2)>N(k+1)$ for these parameters. Let $\mathbb E$ average over terms with weights proportional to their values at the first index. The first total ratio is $\mathbb E\rho$, and the next is at most
\[
   (1-c_2/d)\frac{\mathbb E\rho^2}{\mathbb E\rho}
     =(1-c_2/d)\left(\mathbb E\rho+O(b^2/d^2)\right),
\]
since all ratios lie in the same interval of width $O(b/d)$ and are bounded away from zero. The difference dominates the relative errors in (7), giving strict log-concavity of the actual counts. Equation (8) changes from greater than one to less than one within $O(\log g)$ indices of $t/g=p_*/(1+p_*)=(5-\sqrt5)/10$.

**Upper range.** When $t/d\ge.48$, use $M_b$ without the lower cutoff. In the comparison with the next type, terms with $k\ge .44N$ at the first type have ratio at most $.56^2/.44<.72$ by (8)'s exact formula. Terms disappearing cause no difficulty. At the second type, all other contributions, including new terms at $k+1=0$, have lower parameter at most $.45(N-1)$ for large $d$. Their total is at most
\[
                d^{O(1)}\exp(d\,h(.45)),
 \qquad h(x)=-x\log x-(1-x)\log(1-x).
\]
There are only polynomially many fringe assignments and at most $O(d)$ nonzero terms per assignment. Since $B_p\ge\exp(d\,h(.48))$ and $h(.48)>h(.45)$ this is negligible. Hence counts strictly decrease in this range whenever $d$ exceeds an absolute threshold. It overlaps the central range.

**Excluded lower types.** For $t/d<.35$ evaluate the upper bound directly at $p=.35$. Summing (4) with (5) and the negative-$a$ bound gives $O(d^2 B_{.35}+1.56^g)$. At fixed $g$,
\[
               B_{.35}=q^{-g}(q^2/p)^t
\]
is increasing in $t$, and at $t/d=.35$ has rate $\exp(h(.35)/1.35)<\phi$ by the strict maximum at $p_*$. At the central index nearest $p_*g/(1+p_*)$ the earlier lower bound gives $\gg\phi^g/\sqrt g$. Thus no lower type can be a global mode for large $g$. Fixed bounded $d$ are eventually constant by the word description, so cannot be modes either. This proves assertion 2.

## Verification and open questions

Run `python3 check.py` from the directory containing the source files. [The log](check.log) records the rational probability bounds and a separate word-to-semigroup check through genus ten. Earlier [finite enumeration](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/number-theory/bucharest-algebra-46-chappelon-2025/README.md) covered the row conjecture through genus 47. The previous [exponential lower bound](background-399-research.md) counted only words with every distance attained. Here the missing distances are retained, and the proof explains their contribution to the leading constant.

The tilted count fails to compare low types because the factor $\lambda^a$ can overwhelm the bound on depth-three closures, and Zhu's bound eventually exceeds the binomial contribution. Also the unspecified threshold $d_0$ is too large to close by the existing finite check. A further problem is to prove a monotonicity injection on the words satisfying (1) for $t/d<.35$, and separately on the stable word counts in $d$. These are explicit proof gaps.

## References and supporting material

Jonathan Chappelon, Jorge L. Ramírez Alfonsín, Dumitru I. Stamate, *Numerical semigroup tree: type-representation* (2025), [arXiv:2507.15006](https://arxiv.org/abs/2507.15006).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)

[check.log](check.log) · [check.py](check.py)
