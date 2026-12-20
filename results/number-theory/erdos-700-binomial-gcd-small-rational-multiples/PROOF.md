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

**Theorem 2.** Fix $A,B>0$. For every sufficiently large integer $n$, the least common multiple of **all** exceptional denominators is at most $L^{C(A,B)}$. The least common multiple of the empty set is one.

In particular, for every fixed $\epsilon>0$ there are fewer than $L^\epsilon$ exceptional denominators for large $n$. Indeed, an integer of polynomial size in $L$ has $L^{o(1)}$ divisors. Outside this set the bound holds simultaneously for all the indicated numerators, even when the numerator is chosen after the denominator.

**Limit of both results.** The denominator $1$ may be exceptional. These theorems do not prove or disprove the pointwise estimate in part (iii).

### Proof plan

For each failing row, a previous digit result supplies a small residue at almost every sufficiently large prime divisor. Group the rows for which this occurs at the same digit position. Each prime then gives a vector of small integers. Modulo a power of that prime the vector is a scalar multiple of a fixed rational vector.

Section 2 shows that many such moduli force a small common denominator for the rational coordinates. Section 3 states the digit input and checks its application. Section 4 combines the two arguments.

## 2. A lemma on small residues

The height of a rational number is the larger of the absolute numerator and positive denominator in lowest terms.

**Lemma.** Fix $C\ge1$ and $\delta,\eta>0$. Let $w_1,\ldots,w_r$ be any finite list of rationals of height at most $X^C$. Write $b_i$ for their reduced denominators. Suppose there are at least $X^\eta$ distinct positive moduli $d\le X^C$, each coprime to all $b_i$, with the following property.

For each such $d$ some integer $a$ coprime to $d$ and some integers $v_i$ satisfy

$$
 v_i\equiv a w_i\pmod d,\qquad |v_i|\le d X^{-\delta}
 \quad(1\le i\le r). \tag{2}
$$

Reduction of a fraction modulo $d$ uses the inverse of its denominator. There is a constant $K=K(C,\delta,\eta)$ such that for all sufficiently large $X$,

$$
 \operatorname{lcm}(b_1,\ldots,b_r)\le X^K.
$$

There is no bound on the length of the initial list.

### 2.1. Reduction to a short list

We use the following observation twice. Suppose integers of size at most $X^C$ have least common multiple greater than $X^K$ for some fixed $K>0$. Choose an inclusion-minimal sublist with this property. Its least common multiple $H$ satisfies

$$
 X^K<H\le X^{K+C},
$$

by removing one entry. Each member has a prime at which its exponent strictly exceeds the exponents in all the other members. Otherwise it could be removed. These primes are distinct. If the sublist has $r$ members, then $r!\le H$. Thus

$$
 r=O_{C,K}(\log X/\log\log X)=o(\log X).
$$

Suppose the lemma fails for a constant $K$ to be fixed in Section 2.5. Pass to such a sublist of denominators, keeping the corresponding coordinates. Use $r,H$ for its size and least common multiple. Give coordinate $i$ a nonnegative weight $\omega_i$ as follows. For each prime power $p^u\parallel H$, assign the full weight $u\log p$ to a single coordinate whose denominator is divisible by $p^u$. These weights sum to $\log H$. The logarithm of the least common multiple on any set of coordinates is at least their total weight.

The argument will keep rows indexed by many different moduli and columns carrying at least half the total weight.

### 2.2. A polynomial relation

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

### 2.3. Quotients of linear forms

We first pass to a set of at least $X^\eta/(4s)^r$ rows such that every polynomial of degree at most $s$ vanishing on at least a quarter of these rows vanishes on all of them. Rows are counted with their labels $d$ even when two vectors are equal.

For this step use the standard affine Bézout inequality, for example [Z. Dvir, *Extractors for Varieties*, Theorem 2.2](https://www.ias.edu/sites/default/files/math/csdm/08-09/zdvir_extractors_for_varieties.pdf#page=7). For an irreducible complex affine variety $V$ and a polynomial of degree at most $s$ that does not vanish identically on $V$, all components of the zero set on $V$ have smaller dimension and their degrees sum to at most $s\deg V$.

Start with $V=\mathbb C^r$ and the given rows. If the asserted property fails, choose a polynomial witnessing failure. It does not vanish at some current row, so it does not vanish identically on $V$. Cut $V$ by the polynomial. Some irreducible component has a ratio of row count to degree at least $1/(4s)$ times the previous ratio. Indeed, the component counts sum to at least a quarter of the current count, and the degree sum has the bound just stated. Retain that component and the rows it contains. The dimension decreases at each step. After at most $r$ steps the property holds. The starting degree is one and the final degree is at least one, proving the size bound. Since $r=o(\log X)$, we still have at least $X^{\eta-o(1)}$ rows.

Choose a maximal set of indices $I$ for which the $2^{|I|}$ products of subsets of the $v_i$ with $i\in I$ are linearly independent as columns on the retained rows. Section 2.2 gives $|I|<s$. Let $u$ denote the vector of these products on a row, with the empty product equal to one. Its length $t$ is at most $t_0=2^s$.

For each $j\notin I$, dependence after adjoining $j$ gives

$$
 v_j G_j(u)=A_j(u),
$$

where $A_j,G_j$ are linear forms and $G_j$ is a nonzero form. Independence of the original products ensures the latter condition. For $j\in I$ use the corresponding coordinate of $u$ as $A_j$ and the constant coordinate as $G_j$.

The forms may be chosen with integer coefficients of size at most $X^{C_1}$ for some fixed $C_1$ depending only on $C,s$. In fact, the dependence uses at most $2t_0$ columns. Use a nonzero maximal minor and one dependent column. All entries are integers of size at most $(2X^C)^s$.

The polynomial $G_j(u)$ in the original coordinates has degree at most $s$. It does not vanish on all retained rows, by independence. Thus it vanishes on fewer than a quarter of them.

On average over the rows, the sum of the weights at coordinates where $G_j(u)=0$ is at most $(\log H)/4$. At least half the rows therefore have nonvanishing denominators on a set of weight at least $(\log H)/2$. There are at most $2^r=X^{o(1)}$ patterns of nonvanishing. We can retain at least $X^{\eta-o(1)}$ rows with a single such pattern. Write $E$ for its set of nonvanishing indices. Thus

$$
 \operatorname{lcm}_{j\in E} b_j\ge H^{1/2},\qquad
 v_j=A_j(u)/G_j(u)\quad(j\in E).
$$

On these rows, for some constant $C_2$ depending only on $C,s$,

$$
 1\le |G_j(u)|\le X^{C_2}\quad(j\in E)
$$

by integrality and the bounds on the forms.

### 2.4. A rank bound

In this step consider only the columns indexed by $E$. We show that on at least $X^{\eta/2}$ rows they have rank bounded independently of $r$.

Put $\beta=\eta/(8t_0)$. For each row, normalize the coefficient vector of each $G_j$ by dividing it by its value $G_j(u)$ there. From these vectors choose a basis for their span of maximum absolute volume, using Euclidean volume in that span. Each normalized vector is a linear combination of the chosen ones with coefficients of absolute value at most one. Replacing a basis vector gives this bound by the determinant formula.

Group the rows by the chosen basis indices, the signs of the corresponding $G_j(u)$ and the intervals

$$
 [(1+X^{-\beta})^k,(1+X^{-\beta})^{k+1}),\qquad k\in\mathbb Z,
$$

containing their absolute values. There are $O_{C_2,t_0}((r X^\beta\log X)^{t_0})$ groups at most. A group has at least $X^{\eta/2}$ rows for large $X$. Fix a reference row $u_*$ in it. For each basis index, the change in $G_j(u)$ relative to its value at $u_*$ is at most $X^{-\beta}$. Expressing the forms normalized at $u_*$ in that basis shows that for **every** $j$ and every row in the group,

$$
 \left|1-\frac{G_j(u)}{G_j(u_*)}\right|\le t_0 X^{-\beta}.
$$

Fix an integer $U$ so large that $\beta U>4C+4$. Replace $v_j$ by

$$
 \frac{A_j(u)}{G_j(u_*)}
 \sum_{\ell=0}^{U-1}\left(1-\frac{G_j(u)}{G_j(u_*)}\right)^\ell.
$$

This differs from $v_j$ by at most $2X^C(t_0 X^{-\beta})^U$, by the finite geometric sum. The replacement matrix has rank at most $M=\binom{t_0+U}{U}$, since its columns are linear combinations of monomials in $u$ of degree at most $U$.

Every minor of order $2M$ of the original integer matrix $(v_j)$ vanishes. Indeed, expand its determinant by multilinearity in the replacement and error columns. Each nonzero term uses at least $M$ error columns. Its absolute value is at most a constant times $X^{2MC-\beta UM}=o(1)$, and there are only a fixed number of terms. The original minor is an integer. This proves the claimed rank bound.

### 2.5. Recovering a common denominator

Fix the rows of Section 2.4 and let $h<2M$ be the rank on the columns in $E$. Choose $h$ basis columns, with index set $I_0$, and $h$ rows giving a nonsingular minor with determinant $\Delta$. Use $\Delta=1$ for $h=0$.

For each $j\in E$ outside the basis, Cramer's rule gives an identity on all these rows

$$
 \Delta v_j=\sum_{i\in I_0} c_{ij}v_i,\qquad
 |\Delta|, |c_{ij}|\le h!(2X^C)^h.
$$

By (2), reduction modulo each row label $d$ and cancellation of the unit $a$ show that $d$ divides the integer

$$
 b_j\left(\prod_{i\in I_0} b_i\right)
 \left(\Delta w_j-\sum_{i\in I_0} c_{ij} w_i\right).
$$

This integer has size at most $X^{O_{C,M}(1)}$. If nonzero it has only $X^{o(1)}$ divisors. Indeed, for each $\xi>0$, $e+1\le p^{\xi e}$ holds for all $e\ge0$ at primes $p\ge 2^{1/\xi}$, with bounded extra factors for the finitely many smaller primes. Multiplying gives $\tau(N)\ll_\xi N^\xi$ for positive integers $N$. The $X^{\eta/2}$ distinct moduli therefore force the displayed integer to be zero.

It follows that each $b_j$ for $j\in E$ divides the **same** positive integer $|\Delta|\prod_{i\in I_0} b_i$. This includes the basis columns. Hence

$$
 H^{1/2}\le\operatorname{lcm}_{j\in E} b_j
 \le h!\,2^h X^{2Ch}\le X^{4CM+1}
$$

for large $X$. Taking $K=10(C+1)(M+1)$ contradicts $H>X^K$. There is no circular dependence. The choices of $D,s,t_0,\beta,U,M$ use only $C,\delta,\eta$. The estimate $r=o(\log X)$ applies for every fixed $K$. This proves the lemma.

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

## 4. Proofs of the two theorems

First prove Theorem 2. Take $J,\delta$ from (3). Apply the lemma with

$$
 X=L,\qquad C=1+B+AJ,\qquad \eta=1/2.
$$

Let $K$ be its constant. Suppose the least common multiple of the exceptional denominators exceeds $L^{JK}$. Section 2.1 gives a sublist of $r=O_{A,B}(\log L/\log\log L)$ of them still exceeding this bound in least common multiple. For each member $d_i$ choose a witness $a_i$ to (1). Set $w_i=a_i/d_i$ and $m_i=w_i n$.

There are $\gg_A L/\log L$ primes $p\ge L^{1/2}$ dividing $n$. Indeed, $\log m_1\ge L-B\log L$, and each exact prime power of $m_1$ is at most $L^A$. Of its distinct prime divisors, at most $L^{1/2}$ are smaller than $L^{1/2}$ and at most $2B$ larger ones divide $a_1$. All other prime divisors also divide $n$.

Discard primes dividing any $a_i d_i$. This removes $O_B(r)$ primes in the indicated range. The others have the same exact exponent $e$ in $n$ and every $m_i$. Discard the exceptions to (3) for all $r$ rows. The number discarded is $O_A(rL^{1/2})$, so $\gg_A L/\log L$ primes remain.

For every remaining prime choose a position $j_i\le J$ in (3) for each row $m_i$. There are at most $J^r=L^{o(1)}$ patterns. At least $L^{1/2}$ distinct primes therefore give exactly the same vector of positions for large $L$.

Partition the indices $i$ into at most $J$ groups according to the position $j_i$. For each nonempty group with common position $j$, use its fractions $w_i$ in the lemma. For each selected prime $p$, set

$$
 d=p^j,\qquad a=(n/p^e\bmod p^j),\qquad
 v_i=(m_i/p^e\bmod p^j).
$$

Here $d$ is the modulus of the lemma, distinct in meaning from the denominators $d_i$. All size bounds hold because $p\le L^A$ and $j\le J$. We have $\gcd(a,d)=1$ by exactness of $e$, and $d$ is coprime to every denominator $d_i$. Since $m_i/p^e=w_i(n/p^e)$ and (3) holds at the common position, we have

$$
 v_i\equiv a w_i\pmod d,\qquad |v_i|\le d L^{-\delta}.
$$

The distinct primes give at least $L^{1/2}$ distinct moduli. By the lemma, the denominators in this group have least common multiple at most $L^K$. The full list has least common multiple at most the product of those for the groups, hence at most $L^{JK}$. This contradicts its selection and proves Theorem 2.

Finally suppose $D(n)<L^A$. Section 3 gives the bound $L^A$ on each exact prime power in $n$. Consequently $n$ has at least $L/(A\log L)$ distinct prime divisors. In particular every quotient $n/q$ is composite for large $n$. Each prime $q$ in the product in Theorem 1 is an exceptional denominator in Theorem 2 with $B=A$ and numerator $1$. Their product divides the least common multiple just bounded. This proves Theorem 1.

A single exceptional denominator equal to one has least common multiple one. The argument gives no contradiction in that case, which includes the original pointwise question.
