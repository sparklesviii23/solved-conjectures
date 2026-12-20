# The binomial gcd bound after division by one prime

For a composite integer $m$ put

$$
 D(m)=\max_{2\le k\le m/2}\frac{m}{\gcd(m,\binom mk)}=\frac{m}{f(m)} .
$$

All logarithms are natural. Part (iii) asks whether $D(n)\gg_A(\log n)^A$ for every fixed $A>0$ and all composite $n$.

## 1. Results

**Theorem 1.** Fix $A>0$ and put $L=\log n$. Suppose $n$ is a sufficiently large composite integer with $D(n)<L^A$. Then

$$
 \prod_{\substack{q\mid n,\ q\ \mathrm{prime}\\ D(n/q)< L^A}} q\le L^{C_A}
$$

for some constant $C_A$ depending only on $A$. All the quotients $n/q$ are composite in this range. In fact, $n$ has at least $L/(A\log L)$ distinct prime divisors.

Thus division by just one prime gives the desired bound at the resulting row for all but $O_A(\log L/\log\log L)$ distinct prime divisors. For each fixed $\rho>0$, only $O_{A,\rho}(1)$ primes above $L^\rho$ can be exceptions. The count follows since the product of $r$ distinct primes is at least $r!$, and $r!\ge (r/2)^{r/2}$ for $r\ge2$.

The proof gives a more general statement. Let $A,B>0$. For any sufficiently large integer $n$, call a divisor $d\mid n$ with $1\le d\le L^B$ exceptional if there is at least one integer $a$ satisfying

$$
 1\le a\le L^B,\quad \gcd(a,d)=1,\quad
 m=an/d\ \text{composite},\quad D(m)<L^A. \tag{1}
$$

**Theorem 2.** Fix $A,B,\rho>0$. There is an integer $H\mid n$, with $H\le L^{C(A,B,\rho)}$, such that every exceptional $d$ satisfies

$$
 d/\gcd(d,H)\le L^\rho.
$$

In particular, for every fixed $\epsilon>0$ there are fewer than $L^\epsilon$ exceptional denominators for large $n$. Outside this set the bound holds simultaneously for all the indicated numerators, even when the numerator is chosen after the denominator. To obtain the count, take $\rho=\epsilon/2$. Each exceptional $d$ is the product of a divisor of $H$ and a number at most $L^\rho$. The divisor bound gives $\tau(H)=L^{o(1)}$.

**Limit of both results.** The denominator $1$ may be exceptional. These theorems do not prove or disprove the pointwise estimate in part (iii).

## 2. A lemma on small residues

The variable $X$ in this lemma will later be $L$. The height of a rational number is the larger of the absolute numerator and positive denominator in lowest terms.

**Lemma.** Fix $C\ge1$ and $\alpha,\delta,\eta>0$. There is an integer $S$ with the following property for all sufficiently large $X$.

Let $w_1,\ldots,w_S$ be rational numbers of height at most $X^C$. Write $b_i$ for their positive reduced denominators. Suppose

$$
 B_0=1,\quad B_i=\operatorname{lcm}(b_1,\ldots,b_i),\qquad
 B_i/B_{i-1}\ge X^\alpha\quad (1\le i\le S).
$$

Consider positive integers $d\le X^C$ coprime to $B_S$. Count a given $d$ if there exist an integer $1\le a\le X^C$ coprime to $d$ and integers $v_i$ such that

$$
 v_i\equiv a w_i\pmod d,\qquad |v_i|\le d X^{-\delta}
 \quad(1\le i\le S). \tag{2}
$$

Reduction of a fraction modulo $d$ uses the inverse of its denominator. There are fewer than $X^\eta$ such $d$.

The proof has two steps. The first gives a polynomial relation on any sufficiently large set of columns. The second converts these relations to one linear relation with small integer coefficients on many rows.

### 2.1. A polynomial relation

Suppose there are at least $X^\eta$ different moduli $d$. Choose one witness $(a,v)$ per modulus. Treat $v_i$ as a column of integers indexed by these rows. We have $|v_i|\le 2X^C$.

Choose an integer $D\ge3$ with $\delta(D-1)>C+2$. Choose a sufficiently large integer $s$ depending on $D,C$. We show that on every choice of $s$ columns there is a nonzero homogeneous polynomial of degree $D$, of degree at most one in each variable, which vanishes on all rows.

For the chosen columns use the corresponding coordinates of $w$ and consider

$$
 F(Z)=\sum_{|I|=D} c_I\prod_{i\in I}Z_i .
$$

We can choose integer coefficients, not all zero, of absolute value at most $X$ so that every term of degree below $D-1$ in $F(w+Y)$ vanishes. Indeed, first allow the $c_I$ to run from $0$ to $\lfloor X\rfloor$. For each of the $\sum_{j=0}^{D-2}\binom{s}{j}$ coefficients in question, multiplication by the product of the $s$ denominators gives an integer of absolute value at most $2^s X^{1+Cs}$. This uses the degree bound one in each variable. For large $X$ the number of lists of these integers is at most

$$
 X^{(Cs+3)\sum_{j=0}^{D-2}\binom{s}{j}}.
$$

The exponent grows as $O_{C,D}(s^{D-1})$. Choose $s$ so that it is smaller than $\binom{s}{D}$. Two coefficient vectors give the same list. Subtract them.

For one row put $e=v-aw$. Each $e_i$ is $d$ times a rational number with denominator coprime to $d$. In the expansion of $F(aw+e)$ only terms of degrees $D-1,D$ in $e$ survive, by homogeneity. The coefficients in this expansion have denominators coprime to $d$. Consequently the integer $F(v)$ is divisible by $d^{D-1}$. On the other hand,

$$
 \frac{|F(v)|}{d^{D-1}}
 \ll_s X d X^{-\delta D}=o(1),
$$

directly from the bound on each $v_i$ in (2). It follows that $F(v)=0$. This proves the assertion. It continues to hold on any subset of the rows.

### 2.2. A linear relation

Take $S\ge s$, to be fixed below. Form the matrix of all squarefree monomials in the $S$ columns $v_i$, including the constant $1$. Thus it has $2^S$ columns. All ranks are over the rationals, or equivalently over the reals for rational matrices.

First restrict the rows so that every subset of at least $1/(2S)$ of the remaining rows has the same rank for this matrix. If the property fails, retain a subset witnessing failure. Each restriction decreases the rank, so at most $2^S$ restrictions suffice. At least $(2S)^{-2^S} X^\eta$ rows remain. Any independent list of columns of the matrix stays independent on every such large subset, since the kernel is unchanged.

Choose a maximal set of indices $I$ for which the $2^{|I|}$ products of subsets of the $v_i$ with $i\in I$ are independent. Section 2.1 gives $|I|<s$. Let $u$ denote the vector of these products on a row, with the empty product equal to one. Its length $t$ is at most $t_0=2^s$.

For each $j\notin I$, dependence after adjoining $j$ gives

$$
 v_j G_j(u)=A_j(u),
$$

where $A_j,G_j$ are linear forms and $G_j$ is a nonzero form. Independence of the original products ensures the latter condition. For $j\in I$ use the corresponding coordinate of $u$ as $A_j$ and the constant coordinate as $G_j$.

The forms may be chosen with integer coefficients of size at most $X^{C_1}$ for some fixed $C_1$ depending only on $C,s$. In fact, the dependence uses at most $2t_0$ columns. Use a nonzero maximal minor and one dependent column. All entries are integers of size at most $(2X^C)^s$.

For any $j$, the equation $G_j(u)=0$ holds on fewer than a fraction $1/(2S)$ of the retained rows, by the rank property. Remove all such rows for all $j$. More than half the rows remain. On these rows each $v_j$ is a quotient $A_j(u)/G_j(u)$, and for some fixed $C_2$ we have

$$
 X^{-C_2}\le |G_j(u)|\le X^{C_2}.
$$

In fact each nonzero denominator value is an integer.

We next show that on at least $X^{\eta/2}$ rows the $S$ columns $v_j$ have rank bounded independently of $S$. Put $\beta=\eta/(8t_0)$. For each row, normalize the coefficient vector of each $G_j$ by dividing it by its value $G_j(u)$ there. From these vectors choose a basis for their span of maximum absolute volume, using Euclidean volume in that span. Each normalized vector is a linear combination of the chosen ones with coefficients of absolute value at most one. Replacing a basis vector gives this bound by the determinant formula.

Group the rows by the chosen basis indices, the signs of the corresponding $G_j(u)$ and the intervals

$$
 [(1+X^{-\beta})^k,(1+X^{-\beta})^{k+1}),\qquad k\in\mathbb Z,
$$

containing their absolute values. There are $O_{S,C_2,t_0}((X^\beta\log X)^{t_0})$ groups at most. A group has at least $X^{\eta/2}$ rows for large $X$. Fix a reference row $u_*$ in it. For each basis index, the change in $G_j(u)$ relative to its value at $u_*$ is at most $X^{-\beta}$. Expressing the forms normalized at $u_*$ in that basis shows that for **every** $j$ and every row in the group,

$$
 \left|1-\frac{G_j(u)}{G_j(u_*)}\right|\le t_0 X^{-\beta}.
$$

Fix an integer $K$ so large that $\beta K>4C+4$. Replace $v_j$ by

$$
 \frac{A_j(u)}{G_j(u_*)}
 \sum_{\ell=0}^{K-1}\left(1-\frac{G_j(u)}{G_j(u_*)}\right)^\ell.
$$

This differs from $v_j$ by at most $2X^C(t_0 X^{-\beta})^K$, by the finite geometric sum. The replacement matrix has rank at most $M=\binom{t_0+K}{K}$, since its columns are linear combinations of monomials in $u$ of degree at most $K$.

Every minor of order $2M$ of the original integer matrix $(v_j)$ vanishes. Indeed, expand its determinant by multilinearity in the replacement and error columns. Each nonzero term uses at least $M$ error columns. Its absolute value is at most a constant times $X^{2MC-\beta KM}=o(1)$, and there are only a fixed number of terms. The original minor is an integer. This proves the claimed rank bound.

Put $\gamma=\alpha/2$. Fix $S$ so large that $S\ge s$, $S>2M$ and

$$
 \gamma S>2M(C+\gamma+2).
$$

All parameters on the right were chosen independently of $S$. On the group just found there is a nonzero integer vector $c$ with $|c_j|\le X^\gamma$ and $\sum_j c_j v_j=0$ on every row. To see this, evaluate vectors with entries from $0$ to $\lfloor X^\gamma\rfloor$ on a basis of at most $2M$ rows. Each value is an integer of absolute value at most $2S X^{C+\gamma}$. Two vectors give the same values. Their difference works.

By (2) and $\gcd(a,d)=1$, every one of the at least $X^{\eta/2}$ different $d$ in this group divides the integer

$$
 N=\left(\prod_i b_i\right)\sum_j c_j w_j.
$$

It is nonzero. Otherwise take the last $j$ with $c_j\ne0$. Then $B_{j-1}c_j w_j$ is an integer, so $b_j/\gcd(b_j,B_{j-1})=B_j/B_{j-1}$ divides $c_j$. This contradicts $0<|c_j|\le X^\gamma<X^\alpha$. Also $|N|\le S X^{\gamma+CS}$. A nonzero integer of polynomial size in $X$ has $X^{o(1)}$ divisors. Indeed, for each $\xi>0$, the inequality $e+1\le p^{\xi e}$ holds for all $e\ge0$ at primes $p\ge 2^{1/\xi}$, with bounded extra factors at the finitely many smaller primes. Multiplication gives $\tau(|N|)\ll_\xi |N|^\xi$. This contradicts the number of different $d$ and proves the lemma.

## 3. Digit information for an exceptional row

We use the following simultaneous digit theorem from the [digit note of Cinna Davis and OpenAI Codex](https://itsdavis.com/solved-conjectures/results/erdos-700-binomial-gcd/digits/). This is the only external theorem needed about simultaneous binomial coefficients. The argument in Section 2 is independent of it.

Fix positive integers $t\ge2,e\ge1$ and $0<\theta<1$. There are an integer $J\ge2$ and $\lambda>0$ with the following property for large $P$. Suppose at least $P^\theta$ prime divisors $p$ of one row $m$ lie in $[P,2P]$ and, for each of them, all base-$p$ digits of $m$ in positions $e,\ldots,e+J-1$ are at least $P^{1-\lambda}$. The units position is zero. Then some $2\le k\le m/2$ has $\binom mk$ divisible by none of $t$ distinct such primes. In particular $D(m)\ge P^t$.

We record the exact consequence used here. If $D(m)<L^A$, $m$ is composite and $n/L^B\le m\le nL^B$, then for large $n$ every exact prime power in $m$ is at most $L^A$. In fact, for $p^e\parallel m$ with $p^e<m$, the index $k=p^e$ is allowed and the coefficient of $x^{p^e}$ in

$$
 (1+x)^m\equiv (1+x^{p^e})^{m/p^e}\pmod p
$$

is nonzero modulo $p$. Hence $D(m)\ge p^e$. If $m=p^e$ with $e\ge2$, take $k=p^{e-1}$. The identity $\binom mk=p\binom{m-1}{k-1}$ and the nonzero coefficients of $(1+x)^{m-1}$ modulo $p$ give $D(m)\ge p^{e-1}\ge\sqrt m$. This contradicts $D(m)<L^A$ for large $n$.

There are constants $J$ and $\delta>0$ depending only on $A$ such that all but $O_A(L^{1/2})$ primes $p\mid m$ with $p\ge L^{1/2}$ satisfy, for $p^e\parallel m$,

$$
 0< (m/p^e\bmod p^j)\le p^j L^{-\delta}
 \quad\text{for some }1\le j\le J. \tag{3}
$$

Here residues are least nonnegative. To prove this, take an integer $t>2A+2$, $\theta=1/(4(A+1))$, and use the simultaneous digit theorem for the finitely many $1\le e\le 2A$. If this range is empty there are no such primes. Otherwise take the maximum length $J$ and a common $0<\lambda<1$ no larger than any of the exponents obtained. Put $\delta=\lambda/4$.

Group these primes by $e$ and by intervals $[P,2P)$ starting at $L^{1/2}$ and doubling through $L^A$. Failure of (3) implies that for every $j$ in the block the digit in position $e+j-1$ is at least $pL^{-\delta}-1\ge P^{1-\lambda}$ for large $L$. This follows by division of the residue by $p^{j-1}$. There must be fewer than $P^\theta$ failures in each group, since $P^t>L^A$. Summing gives (3) with the stated exception count.


## 4. Proof of Theorem 2

Take $J,\delta$ from (3). Apply the lemma with

$$
 X=L,\qquad C=1+B+AJ,\qquad \alpha=\rho,\qquad \eta=1/2.
$$

Let $S$ be its integer and put $R=JS$. We claim that no list of $R$ exceptional denominators can increase its successive least common multiples by factors greater than $L^\rho$ at every step, starting with $1$.

Suppose such a list exists. Choose witnesses $a_i$ to (1), and write $w_i=a_i/d_i$, $m_i=w_i n$ for $1\le i\le R$. Any subsequence of the list in its original order still has the required increases. Indeed, the new factor on adding $d_i$ is $d_i/\gcd(d_i,H')$ where $H'$ is the preceding least common multiple. Removing earlier entries can only increase this factor.

There are $\gg_A L/\log L$ primes $p\ge L^{1/2}$ dividing $n$. To see this, $\log m_1\ge L-B\log L$, and each exact prime power of $m_1$ is at most $L^A$. Of its distinct prime divisors, at most $L^{1/2}$ are smaller than $L^{1/2}$ and at most $2B$ larger ones divide $a_1$. All other prime divisors also divide $n$.

Discard primes dividing any $a_i d_i$. This removes $O_{R,B}(1)$ primes in the indicated range. The others have the same exact exponent $e$ in $n$ and every $m_i$. Discard the exceptions to (3) for all $R$ rows. The number discarded is $O_{A,R}(L^{1/2})$, so $\gg_A L/\log L$ primes remain.

For each remaining prime there is a position $1\le j\le J$ for which (3) holds in at least $S$ of the $R$ rows. There are only $J\binom RS$ possible choices of a position and $S$ indices. At least $L^{1/2}$ distinct primes therefore give the same position and the same subsequence of $S$ rows, for all large $L$.

Use these $S$ rational numbers $w_i$ in the lemma. For each of the selected primes $p$, set

$$
 d=p^j,\qquad a=(n/p^e\bmod p^j),\qquad
 v_i=(m_i/p^e\bmod p^j).
$$

Here $d$ is the modulus of the lemma, distinct from the denominators $d_i$. All size bounds hold because $p\le L^A$ and $j\le J$. We have $\gcd(a,d)=1$ by exactness of $e$, and $d$ is coprime to every denominator $d_i$. Since $m_i/p^e=w_i(n/p^e)$ and (3) holds at the common position, we have

$$
 v_i\equiv a w_i\pmod d,\qquad |v_i|\le d L^{-\delta}.
$$

The distinct primes give at least $L^{1/2}$ distinct moduli satisfying (2), a contradiction. This proves the claim.

Start with $H=1$. While some exceptional $d$ has $d/\gcd(d,H)>L^\rho$, replace $H$ by $\operatorname{lcm}(d,H)$. The claim stops this process in fewer than $R$ steps. The resulting integer divides $n$ and is at most $L^{BR}$. It has the required property.

## 5. Proof of Theorem 1

Assume $D(n)<L^A$. Section 3 gives the bound $L^A$ on each exact prime power in $n$. Consequently $n$ has at least $L/(A\log L)$ distinct prime divisors. In particular every quotient $n/q$ is composite for large $n$.

Use Theorem 2 with $B=A$ and $\rho=\min(\delta/2,1/4)$, where $\delta$ is from (3). Let $\mathcal Q$ consist of the primes $q\mid n$ with $D(n/q)<L^A$. Each is an exceptional denominator with numerator $1$. All members of $\mathcal Q$ greater than $L^\rho$ divide the integer $H$ of Theorem 2, so their product is at most $L^{O_A(1)}$.

To treat the smaller members, choose one prime $p\ge L^{1/2}$ dividing $n$ for which (3) holds in every row $n/q$ with $q\in\mathcal Q$ and $q\le L^\rho$. This is possible. There are $\gg_A L/\log L$ candidate primes and the union of the excluded sets has size $O_A(L^{1/2+\rho})$. All the small $q$ are distinct from $p$.

Write $p^e\parallel n$. For each small $q$ use a position $j$ supplied by (3) and put $v=((n/q)/p^e\bmod p^j)$. Then

$$
 0<qv\le L^{\rho-\delta}p^j<p^j,\qquad
 qv\equiv n/p^e\pmod{p^j}.
$$

Thus $q$ divides the positive integer $(n/p^e\bmod p^j)$. The product of all the small members of $\mathcal Q$ divides

$$
 \prod_{j=1}^J(n/p^e\bmod p^j)\le p^{J(J+1)/2}\le L^{A J(J+1)/2}.
$$

Combining both products proves Theorem 1.

The proof needs several distinct denominators whose least common multiple increases. It gives no contradiction when the only exceptional denominator is $1$. This is the remaining pointwise question.
