# The binomial gcd bound under division and multiplication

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

**Two further results.** Section 5 treats a set of rows obtained by independently including or omitting each of a list of rational multipliers. Section 6 gives a quantitative bound for the fraction of failures along a geometric progression.

**Scope.** The denominator $1$ may be exceptional. These results do not prove or disprove the pointwise estimate in part (iii).

### Proof plan

For each failing row, a previous digit result supplies a small residue at almost every sufficiently large prime divisor. Group the rows for which this occurs at the same digit position. Each prime then gives a vector of small integers. Modulo a power of that prime the vector is a scalar multiple of a fixed rational vector.

Section 2 shows that many such moduli force a small common denominator for the rational coordinates. Section 3 states the digit input and checks its application. Section 4 combines the two arguments. Sections 5 and 6 can be read separately after Section 3. They use a rank bound for arrays of small residues.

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

## 4. Proofs of Theorems 1 and 2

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

## 5. Exceptional rows in products of independent choices

Write $H(z)=\max(a,b)$ for the height of a positive rational $z=a/b$ in lowest terms. In Sections 5 and 6 an exceptional integer means a composite $m$ with $D(m)<(\log m)^A$. Here each row is tested at its own logarithm.

**Theorem 3.** Fix $A>0$, $\epsilon>0$ and $0<\theta<1$. Let $z_1,\ldots,z_k$ be positive rationals. Suppose all the numbers

$$
 m_I=m_\varnothing\prod_{i\in I}z_i,\qquad I\subseteq\{1,\ldots,k\},
$$

are composite integers. Set $M=\max_I m_I$, $L=\log M$. If

$$
 L^\epsilon\le H(z_i)\le\exp(L^{1-\theta})\quad(1\le i\le k),
 \tag{4}
$$

then for large $M$ the fraction of the $2^k$ choices that are exceptional is $O_{A,\epsilon,\theta}(k^{-c})$ for some $c=c(A,\epsilon,\theta)>0$. Here $k\ge1$. The ratios may repeat or cancel. Equal integers are counted with their multiplicities.

For example, the theorem allows a list of integer multipliers with the stated sizes. There is no assumption on the distribution of their prime factors. Theorem 2 by itself gives no restriction on multiplication by integers.

### 5.1. A local statement

Fix $C,\delta,\gamma>0$. Choose a positive integer $r$ with $(r+1)\delta>C$. There is an integer $t$ depending only on these constants with the following property for large $L$. Let $d$ be a power of a prime $p$, with $2\le d\le L^C$. Suppose an array of integers indexed by subsets of $[t]=\{1,\ldots,t\}$ satisfies

$$
 |v_S|\le d L^{-\delta},\qquad v_S\equiv u\prod_{i\in S}x_i\pmod d,
 \tag{5}
$$

where $u$ is a unit modulo $d$. Then for some $i$ there is a nonzero integer polynomial $F$ of degree at most $r$ and coefficients of absolute value at most $L^\gamma$ such that

$$
 F(x_i)\equiv0\pmod p.
 \tag{6}
$$

In (6) the modulus is the prime itself. The proof first finds a block of directions in which the entries satisfy linear equations with small coefficients. A determinant in that block gives (6).

**A lattice fact.** A lattice of rank at most $r$ in a Euclidean space has an integral basis $b_1,\ldots,b_s$ such that for every real vector $v=\sum c_j b_j$ in its span,

$$
 |c_j|\|b_j\|\le C_r \|v\|.
$$

Here an integral basis means a basis over $\mathbb Z$ of the lattice. Take a shortest nonzero lattice vector $b_1$. It is primitive, so it extends to a lattice basis by the integer Euclidean algorithm. Orthogonal projection along $b_1$ gives a lattice of rank one less. Lift a basis obtained there by induction, reducing each component along $b_1$ to length at most $\|b_1\|/2$. Each lifted vector has length at least $\|b_1\|$. Its projection therefore has length at least $\sqrt{3}/2$ times its length. This proves the desired bound for all lifted vectors by induction. Subtract their contributions from $v$ and apply the triangle inequality for the remaining coefficient. Rank one starts the induction.

**Blocks and coefficients.** Take $\kappa=\gamma/(2r)$, choose $g$ with $g\kappa>C$, and set $t=gr$. Divide the $t$ directions into $g$ blocks of size $r$. In each block $B$ form a matrix with rows indexed by subsets of $B$ and columns by subsets of the remaining directions. The entry at $(S,T)$ is $v_{S\cup T}$. Its rank over $\mathbb Q$ is at most $r$. Indeed, (5) makes the matrix an outer product modulo $d$. Expanding a minor of size $r+1$ by multilinearity in its columns shows divisibility by $d^r$. All terms taking two columns from the outer product vanish. Its absolute value is at most

$$
 (r+1)!(d L^{-\delta})^{r+1}<d^r.
$$

Let $U_B$ be the rational column space and $\Lambda_B=U_B\cap\mathbb Z^{2^r}$. Choose a basis $b_{B,j}$ for this lattice by the lattice fact. This basis stays linearly independent modulo $p$. In fact if an integer combination is divisible entrywise by $p$, dividing it by $p$ gives another member of $\Lambda_B$. Thus each coefficient is divisible by $p$.

Expand the array in products of these bases, one basis in each block. Explicitly,

$$
 v_S=\sum_{(j_B)} c_{(j_B)} \prod_B b_{B,j_B}(S\cap B).
$$

All coefficients are integers. To see this, expand one column at a time in the first block. The entries of the resulting arrays are integers. In each other block their columns still lie in its rational column space, since taking a basis coefficient is a rational linear operation. Continue through the blocks. At each step the lattice bound and the fixed column length $2^r$ give

$$
 |c_{(j_B)}|\prod_B\|b_{B,j_B}\|
 \le (C_r 2^{r/2})^g\max_S |v_S|.
 \tag{7}
$$

In particular no nonzero coefficient can use a vector longer than $L^\kappa$ in every block.

In block $B$, the vector $w_B(S)=\prod_{i\in S}x_i$ modulo $p$ is in the span of the reduced basis. Use the column indexed by the empty set and divide by $u$. Reduction of (5) modulo $p$ gives a product of the $w_B$ times $u$. By uniqueness of expansion in independent vectors over the field, its coefficients are $u$ times the products of the individual coefficients of the $w_B$. If every block used a long vector with nonzero coefficient modulo $p$, these choices together would contradict (7). Thus in at least one block $w_B$ is in the span modulo $p$ of basis vectors of length at most $L^\kappa$.

**Extraction of one polynomial.** In that block order the directions as $1,\ldots,r$ for this paragraph. Form the matrix of the short basis vectors as columns. For $0\le i\le r$ let $A_i$ consist of its rows labeled by subsets of the first $i$ directions. The rank modulo $p$ starts at one because the product vector starts with one. The final rank is at most $r$. There is a step $i$ with no increase.

Let the common rank be $s$. Choose $s$ rows and $s$ columns giving an invertible submatrix $R$ of $A_{i-1}$ modulo $p$. Let $S$ be the integer submatrix with the same columns and with each selected row label enlarged by direction $i$. The chosen columns span the image of $A_i$ modulo $p$. In particular some coefficient vector $y$ expresses the restriction of the product vector to the first $i$ directions as a combination of these columns. Hence

$$
 Sy=x_i R y\pmod p,\qquad Ry\ne0\pmod p.
$$

The nonvanishing follows since these rows determine a vector in the column space of $A_{i-1}$, and the empty coordinate is one. Now $F(T)=\det(S-TR)$ is nonzero modulo $p$ by its leading coefficient. It satisfies (6). Its coefficients have absolute value at most $2^s s!L^{s\kappa}\le L^\gamma$ for large $L$. This proves the local statement.
### 5.2. Two counting facts

First suppose $y_1,\ldots,y_h$ are vectors of norm at least one in a finite dimensional real normed space. A uniformly random sum over a subset of them has probability $O(h^{-1/2})$ of lying in any given set of diameter less than one.

Here is a partition argument for this form of the Littlewood–Offord bound. After $j$ vectors, partition the labeled subset sums into groups of mutually separated points at distance at least one. Start at $j=0$ with one point. When adding a vector $y$, choose a linear functional of norm one taking value $\|y\|$ on $y$. For each old group of size $s$, take a point maximizing the functional in that group. Adjoin its translate by $y$ to the old group. The other translates form a group of size $s-1$, omitted when empty. Separation holds because the new point exceeds the old maximum by at least one in the functional. Thus a group of size $s$ gives groups of sizes $s+1$ and $s-1$. The number of groups of size $j+1-2i>0$ is $\binom ji-\binom j{i-1}$ by induction, with the second coefficient zero for $i=0$. The total is $\binom j{\lfloor j/2\rfloor}$. At most one label per group lies in the prescribed set, proving the bound.

For positive rational numbers define

$$
 \nu(z)=(v_p(z)\log p)_p,\qquad
 \log H(z)\le\|\nu(z)\|_1\le 2\log H(z).
$$

Only finitely many coordinates occur in any application. If $U,V$ are independent uniform subsets of a group of $h$ indices satisfying (4), put

$$
 z(U,V)=\frac{\prod_{i\in V}z_i}{\prod_{i\in U}z_i}.
$$

Conditional on $U$, apply the counting fact with $y_i=\nu(z_i)/(\epsilon\log L)$. A ratio of height below $L^{\epsilon/8}$ requires the sum over $V$ to lie in a ball of radius $1/4$. Thus

$$
 \Pr\big(H(z(U,V))<L^{\epsilon/8}\big)\ll h^{-1/2}.
 \tag{8}
$$

The second fact counts the primes in (6). Keep $r$ fixed and choose $\gamma$ with

$$
 0<\gamma<\min\{\epsilon/8,\theta/(8(r+1))\}.
$$

For any positive rational $x=a/b$ in lowest terms with

$$
 L^{\epsilon/8}\le H(x)\le\exp(L^{1-\theta/2}),
$$

there are at most $O_{r,\gamma}(L^{1-3\theta/8})$ primes $p\nmid b$ at which (6) holds for $x$ and some nonzero polynomial of the stated size. Indeed, no such polynomial has $x$ as a rational root. After removing any power of $T$, the rational root theorem bounds the numerator and denominator of a nonzero root by $L^\gamma$. For each polynomial, all the primes in question divide the nonzero integer $b^r F(a/b)$, whose absolute value is at most $(r+1)L^\gamma H(x)^r$. This yields $O_r(L^{1-\theta/2})$ primes per polynomial. There are at most $(2L^\gamma+1)^{r+1}$ choices.

### 5.3. Averaging over the product

For every exceptional $m\in[M^{1/3},M]$ the digit conclusion (3) holds with the same $J,\delta$ and $O_A(\sqrt L)$ exceptions, using $L=\log M$. Indeed $D(m)<L^A$, $m$ cannot be a prime power for large $M$, and the single prime argument bounds each exact prime power by $L^A$. The rest of the proof of (3) groups the primes in $[\sqrt L,L^A]$ and applies the digit theorem using these bounds. No comparison closer than the one stated is needed.

Set $C=1+AJ$ and choose $r,\gamma,t$ in that order as in Sections 5.1 and 5.2. Put

$$
 h=\left\lfloor \min(k,L^{\theta/2})/t\right\rfloor.
$$

We can suppose $k\ge2t$ since otherwise the result follows by increasing its constant. Select $th$ directions and freeze the others for the moment. The selected directions are divided into $t$ groups of $h$.

Consider a choice of frozen directions for which some row is at least $M^{5/12}$. All rows in these selected directions are at least $M^{1/3}$, since the total log height of their ratios is at most $th L^{1-\theta}\le L^{1-\theta/2}$. If there is no exceptional row, no estimate is needed. Otherwise one such row has at least $L/(3A\log L)$ different prime divisors. Discard those at most $\sqrt L$ and those dividing a numerator or denominator of a selected ratio. This discards at most $\sqrt L+O(L^{1-\theta/2}/\log L)$ primes. There remains a set $\mathcal P$ of size $\gg_A L/\log L$ of primes dividing every row to the same exact exponent for that prime.

Let $\rho$ be the exceptional fraction for the selected directions. For $p\in\mathcal P$ and $1\le j\le J$ let $E_{p,j}$ be the set of exceptional choices of subsets for which (3) holds at that $p,j$. Write $\rho_{p,j}$ for its density. The digit bound gives

$$
 \sum_{p\in\mathcal P}\sum_{j=1}^J \rho_{p,j}
 \ge \rho (|\mathcal P|-O_A(\sqrt L)).
 \tag{9}
$$

Choose independent uniform subsets $U_i,V_i$ of each group $i$. Use one of the two subsets in each group in all $2^t$ possible ways. For fixed $p,j$, the probability that **all** the choices belong to $E_{p,j}$ is at least $\rho_{p,j}^{2^t}$. This follows by successively duplicating the groups. At each step, conditional on the choices in the other groups, the success probability is squared by taking two independent copies. Averaging gives at least the square of the preceding average. By (9) and convexity, the probability of success for uniform $p,j$ and the random subsets is at least $(\rho/(2J))^{2^t}$ for large $L$.

For an upper bound put $x_i=z(U_i,V_i)$ within group $i$. With probability $1-O_t(h^{-1/2})$ all ratios have height at least $L^{\epsilon/8}$ by (8). Each has log height at most $L^{1-\theta/2}$. Fix such subsets. On success, take $d=p^j$, and use as $v_S$ the least residue modulo $d$ of the row divided by its exact power $p^e$, where $S$ specifies those groups using $V_i$. This is precisely (5), with $u$ the residue for the all-$U_i$ choice. All denominators are invertible. Section 5.1 gives (6) for some ratio. By Section 5.2 and the size of $\mathcal P$, the probability of such a prime is $O(L^{-\theta/4})$, uniformly in the chosen subsets. Consequently

$$
 \left(\frac{\rho}{2J}\right)^{2^t}
 \ll h^{-1/2}+L^{-\theta/4}.
 \tag{10}
$$

It remains to account for the frozen directions. Write $z_i=a_i/b_i$ in lowest terms. Then $m_\varnothing/\prod_i b_i$ is a positive integer. At a given prime this follows by taking the subset of all indices for which the denominator contains that prime. It follows that $M$ equals this integer times $\prod_i H(z_i)$. Thus $\sum_i\log H(z_i)\le L$, and $k\le L/(\epsilon\log L)$.

For a uniform random subset $I$, the mean of $\log m_I$ is at least $L/2$. Its variance is at most

$$
 \frac14\sum_i(\log z_i)^2\le L^{2-\theta}/4.
$$

By Chebyshev's inequality, $\Pr(m_I<M^{5/12})\ll L^{-\theta}$. A frozen choice with no row reaching that cutoff contributes only to this probability.

Average (10) in the form of its bound on $\rho$ over all other frozen choices. Since $k\le L$ for large $L$ and $h\gg_t k^{\theta/2}$, the exceptional fraction is $O_{A,\epsilon,\theta}(k^{-c})$, for example with $c=\theta/(4\cdot 2^t)$. This proves Theorem 3.
## 6. Consequence for geometric progressions

**Theorem 4.** Let $m_i=m_0 z^i$, $0\le i<N$, be a nonconstant geometric progression of composite integers, with $N\ge2$. Put $M=\max_i m_i$, $L=\log M$, $H=H(z)$ and

$$
 T=N\min\left(1,\frac{\log H}{\log L}\right).
$$

For every fixed $A>0$ the fraction of terms satisfying $D(m_i)<(\log m_i)^A$ is $O_A(T^{-c_A})$ for some $c_A>0$. In particular, if **all** terms are exceptional and $N$ exceeds a constant depending only on $A$, then $H^{N-1}\le L^{C_A}$ for a constant depending only on $A$.

Reverse the progression so $z=a/b>1$ in lowest terms, with $H=a$. Since $b^{N-1}\mid m_0$, one has $H^{N-1}\mid M$ and $N\le 1+L/\log 2$. We can assume $T$ is sufficiently large, as the assertion for bounded $T$ holds with a larger constant.

If there are at most $8A+3$ exceptional terms, the assertion follows immediately. Otherwise take two exceptional terms with index difference $d>8A$. If the later one is $m$, then $a^d\mid m$. Every exact prime power of $m$ is at most $L^A$ by the single prime argument in Section 3, unless $m$ is a prime power. In the latter case $\sqrt m\le D(m)<L^A$ gives $m<L^{2A}$. Thus in either case each prime power of $a$ is at most $L^{2A/d}\le L^{1/4}$. It follows that $\log H\le L^{1/4}\log L$.

Set $s=\lceil \log L/\log H\rceil$. Then

$$
 L\le H^s,\qquad \log H^s\le(1+L^{1/4})\log L,\qquad T/2\le N/s\le T.
$$

Put $k=\lfloor\sqrt T\rfloor$. For each starting index $i$ with $N T^{-1/4}\le i\le N-1-ks$, consider the $2^k$ choices of terms

$$
 m_{i+s|I|},\qquad I\subseteq\{1,\ldots,k\}.
$$

Their maximum has logarithm $L_i$ between $L T^{-1/4}$ and $L$. This follows by linear interpolation of $\log m_i$ in the index. Since $T\le N\le1+L/\log 2$, we have $\log H^s\le\sqrt{L_i}$ for large $L$. These choices therefore satisfy Theorem 3 with all ratios $z^s$, with $\epsilon=1$ and $\theta=1/2$. For each start their exceptional fraction is $O_A(k^{-c})$ for a fixed $c>0$.

Sum these fractions over the starting indices. Every exceptional index between $\lceil NT^{-1/4}\rceil+ks$ and $N-1-ks$ contributes exactly one to the sum. Indeed each subset determines the unique starting index for this term. The fraction outside this range is $O(T^{-1/4}+ks/N+1/N)=O(T^{-1/4})$. This proves the claimed estimate. If the fraction is one then $T$ is bounded, which gives the last assertion for sufficiently large $N$.

These product and progression estimates allow individual exceptions. They leave the pointwise assertion of Erdős and Szekeres unresolved.
