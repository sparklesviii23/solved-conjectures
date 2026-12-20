# A classification by prime-power intervals

For composite $n$, put

$$
 f(n)=\min_{2\le k\le\lfloor n/2\rfloor}\gcd\left(n,\binom nk\right),
 \qquad P=P(n)=\max_{p\mid n}p,\qquad
 Q=Q(n)=\max_{p\mid n}p^{v_p(n)}.
$$

Here and below $p$ denotes a prime. Write $e_p=v_p(n)$. This note addresses the equality question in part (i). The test uses only the factorization of $n$, integer intervals, and residues of $n$ modulo prime powers. Section 4 gives a uniform bound on the work. Section 5 gives a finite-state form when the cofactor of the largest prime is fixed.

## 1. Classification

Use the following three cases.

1. If $n=p^a$ with $a\ge2$, then $f(n)=n/P$ exactly when $a=2$.
2. If $n$ has at least two distinct prime factors and $Q>P$, then $f(n)<n/P$.
3. Otherwise, when $n$ has at least two distinct prime factors and $Q=P$, apply the interval test below with $U=P$. Equality holds exactly when every test interval passes.

More generally, on any $n$ with at least two distinct prime factors, the test with integer parameter $Q\le U\le n$ decides whether $n/f(n)\le U$. In particular, the test at $U=Q$ classifies equality with $n/Q$.

### The interval test

Make the list

$$
 \mathcal D_U=\{D\mid D\text{ divides } n,\quad U<D\le n/2,\quad
                       D/p\le U\text{ for each prime }p\mid D\}.
$$

An empty list passes. For each $D$ in the list, use only its prime divisors. For each such $p$ put

$$
 d_p=v_p(D),\qquad a_p=e_p-d_p,\qquad J_p=\lfloor\log_p n\rfloor.
$$

Choose any integers $d_p\le b_p\le J_p$ and set $M=\prod_{p\mid D}p^{b_p}$. These choices change the size of the tables and the number of intervals. They do not change the answer.

For $q=p^j$, mark the final residues of each period of length $q$, starting at residue $1+(n\bmod q)$ and ending at $q-1$. Thus the mark at an integer $x$ is

$$
 m_q(x)={\bf1}_{\,x\bmod q>n\bmod q}.
$$

Use the least nonnegative remainder in every residue calculation. Split the marks into two sums

$$
 L_p(x)=\sum_{j=1}^{b_p}m_{p^j}(x),\qquad
 H_p(x)=\sum_{j=b_p+1}^{J_p}m_{p^j}(x).
$$

For each vector $c$ with $0\le c_p\le a_p$, make the sorted residue table

$$
 S_c=\{z\in\{0,\ldots,M-1\}\mid D\mid z,\quad L_p(z)\le c_p
                                      \text{ for all }p\mid D\}.
$$

The tables need only the low powers. The high powers give the intervals. Cut $[2,\lfloor n/2\rfloor]$ immediately before each interior integer where a high mark can change. For each high $q$ these cuts are at residues $0$ and $1+(n\bmod q)$ modulo $q$. Equivalently, start with the endpoints $2$ and $\lfloor n/2\rfloor+1$, add the cuts strictly between them, and sort the distinct endpoints. Two consecutive endpoints $l,r$ give the interval $[l,r)$ of integers.

For this interval set $c_p=a_p-H_p(l)$. If any $c_p<0$, the interval passes. Otherwise it passes exactly when

$$
 \min_{z\in S_c} ((z-l)\bmod M)\ \ge\ r-l. \tag{1}
$$

The minimum of an empty set is $+\infty$. A single successor search in the sorted table, with a return to the first entry if necessary, gives the left side. It is the distance from $l$ to the next permitted residue, counting distance zero if $l$ already has such a residue.

## 2. Proof of the classification

Define

$$
 R(k)=n\big/\gcd\left(n,\binom nk\right).
$$

Its maximum over the specified range is $n/f(n)$. The identity $k\binom nk=n\binom{n-1}{k-1}$ gives

$$
 R(k)\mid\gcd(n,k). \tag{2}
$$

Counting factors of $p$ in each factorial gives

$$
 v_p\binom nk=
 \sum_{j=1}^{J_p}\left(
   \left\lfloor\frac n{p^j}\right\rfloor
   -\left\lfloor\frac k{p^j}\right\rfloor
   -\left\lfloor\frac{n-k}{p^j}\right\rfloor
 \right)=\sum_{j=1}^{J_p}m_{p^j}(k). \tag{3}
$$

The summand is one precisely when subtraction of $k$ from $n$ needs a borrow across that power of $p$.

For $n=p^a$ every admissible $k$ has at least one mark at $p^a$. Taking $k=p^{a-1}$ gives just that mark. Hence $f(p^a)=p$, as required in case 1.

Suppose that $n$ has at least two distinct prime factors. For $p\mid n$ the index $k=p^{e_p}$ is admissible. It has no marks for $p$. Below or at $p^{e_p}$ its residue is zero, and above $p^{e_p}$ the residue of $n$ is a positive multiple of $p^{e_p}$. Thus $p^{e_p}\mid R(k)$. By (2), $R(k)=p^{e_p}$. This proves $n/f(n)\ge Q$ and settles case 2.

Now fix $U\ge Q$. If some $R(k)>U$, choose a divisor $D$ of $R(k)$ minimal under divisibility among the divisors greater than $U$. By (2) it belongs to $\mathcal D_U$. Conversely, if $D\mid R(k)$ for any listed $D$, then $R(k)>U$. For each listed divisor, (2) and (3) give the equivalence

$$
 D\mid R(k)
 \quad\Longleftrightarrow\quad
 D\mid k\quad\text{and}\quad
 L_p(k)+H_p(k)\le a_p\text{ for every }p\mid D. \tag{4}
$$

In fact the valuation inequalities alone suffice in the reverse direction, since $d_p\ge1$.

On $[l,r)$ the high marks are constant. If all $c_p$ are nonnegative, the remaining conditions in (4) depend only on $k\bmod M$ and give exactly $S_c$. The first permitted integer at or above $l$ belongs to the interval exactly when (1) fails. This proves the equivalence and the independence of the split points. In case 3 the known lower bound $n/f(n)\ge P$ turns the upper test into the promised equality test.

## 3. Two small examples

For $n=30$ the list at $U=5$ consists of $6,10,15$. The multiples in range are $6,12,10,15$. Each needs zero marks for the primes of the corresponding divisor. The powers $9,27,25,9$, respectively, give a mark, so $f(30)=6$.

For $n=140$ the threshold is $7$. The listed divisor $10$ permits one mark for $2$ and none for $5$. At $k=10$ only the power $4$ gives a mark for $2$, and none of $5,25,125$ gives a mark for $5$. Thus $f(140)<20$. This obstruction uses a divisor coprime to the largest prime.

## 4. A bound for the full test

For some absolute $c>0$, one can decide the equality in part (i), or compute $f(n)$ itself, in at most

$$
 O\left(n\exp\left(-c\sqrt{\log n\log\log n}\right)\right) \tag{5}
$$

elementary operations on integers of $O(\log n)$ bits for sufficiently large $n$. The bound includes factorization by trial division. It is sublinear in the numerical value of $n$. It does not give a polynomial bound in the input length.

Put $L=\log n$ and $W=\sqrt{L\log L}$, using natural logarithms. Choose a power of two $B$ such that $W/4\le\log B\le W/2$. For example, with $s$ the binary length of $n$ and $u$ the binary length of $s$, take $B=2^{\lfloor\sqrt{su}/3\rfloor}$. Its logarithm is asymptotic to $W/3$. It suffices to treat the general threshold test. Factoring $n$, listing its divisors and selecting $\mathcal D_U$ cost $O(\sqrt n)$ times a fixed power of $L$, by pairing complementary divisors and using the factorization.

**Large threshold.** If $U>B^{1/40}$, use (4) directly at the multiples of each listed $D$, without making a table. The number of indices examined, with repetitions, is at most

$$
 n\sum_{\substack{D\mid n\\D>U}}\frac1D
 \le n U^{-1/2}\prod_{p\mid n}(1-p^{-1/2})^{-1}.
$$

The logarithm of the product is $O(\sum_{p\mid n}p^{-1/2})=O(\sqrt L)$. Indeed, $n$ has at most $L/\log 2$ distinct prime factors and the $i$th is at least $i+1$. As $\log U>W/160$ and $\sqrt L=o(W)$, this gives (5) even with a fixed power of $L$ for every index.

**Small threshold.** Suppose $U\le B^{1/40}$. Since $D/p\le U$ and $p\le Q\le U$ for $p\mid D$, every listed $D$ satisfies

$$
 D\le U^2\le B^{1/20}\le\exp(W/40).
$$

Write $s_D$ for the number of its distinct prime factors. Then $s_D!\le D$, which gives $s_D\le W/(10\log L)$ for all sufficiently large $n$. For example, the logarithm of the factorial of $\lfloor W/(10\log L)\rfloor$ is $(1/20+o(1))W$ by comparison of the sum of logarithms with its integral.

Use the largest power $p^{b_p}\le B$ for each $p\mid D$. This is allowed because $p^{d_p}\le Q\le U\le B<n$. Thus

$$
 M\le B^{s_D}\le n^{1/20}.
$$

The number of possible vectors $c$ is at most $(1+L/\log 2)^{s_D}=\exp(O(W))$. Even making every table separately by an increasing scan of the residues costs at most $n^{1/20}\exp(O(W))$ operations over all listed divisors. This is $n^{1/20+o(1)}$.

For each $p\mid D$ the sum of the reciprocals of its powers above $B$ is at most $2/B$. Generating the two progressions of cuts for each high power therefore uses $O(s_D(n/B+L))$ endpoints per $D$, including repeated endpoints. Sorting them, evaluating the high marks at the left endpoint of each interval and making one successor query per eligible interval introduce only powers of $L$. There are at most $B^{1/20}$ listed divisors. The total cost for the intervals is bounded by

$$
 O\big((nB^{-19/20}+B^{1/20}L)L^{C}\big)
$$

for some absolute $C$. This proves (5) in the second range. Factors polynomial in $L$ can be absorbed by decreasing $c$.

Finally, binary search for the smallest passing integer $U$ between $Q$ and $n$ gives $n/f(n)$. The extra factor $O(L)$ is harmless. The prime-power case was computed separately in Section 2.

## 5. A fixed cofactor gives finite digit tests

Fix $m\ge2$ and let $r>m$ be prime. There is a second description of **all** the primes $r$ for which $f(mr)=m$. It uses one finite list of tests in each base $p\mid m$. The lists depend only on $m$.

For each $p\mid m$ and each multiple $j$ of $p$ with $1\le j\le m/2$, put $e=v_p(m)$. Read the base-$p$ digits of $r$ from the least significant end. Use four integer registers $u,v,w,h$, initially zero. At a digit $a$, replace the first three simultaneously by

$$
 u'=\left\lfloor\frac{u+ma}{p}\right\rfloor,\quad
 v'=\left\lfloor\frac{v+ja}{p}\right\rfloor,\quad
 w'=\left\lfloor\frac{w+(m-j)a}{p}\right\rfloor.
$$

Use these new values to replace $h$ by $\min(e,h+u'-v'-w')$. After the last digit, continue with zero digits until $u,v,w$ are zero. The test passes when $h=e$. **Equality holds exactly when every test passes.**

Indeed, if $R(k)>r$, then $r\mid R(k)$, because all divisors of $mr$ coprime to $r$ are at most $m$. Hence $k=rj$ by (2). Conversely, at every such index in range, $r$ divides $R(k)$ since $mr<r^2$ and the mark for $r$ is zero. A further prime factor $p\mid m$ divides $R(k)$ exactly when

$$
 v_p\binom{mr}{jr}<v_p(m).
$$

By (2) only $p\mid j$ needs checking. After $i$ digits, writing $s_i=r\bmod p^i$, the first register equals $\lfloor m s_i/p^i\rfloor$, by induction. The next two have the analogous formulas with $j$ and $m-j$. Their subtraction from the first gives the $i$th summand in (3), because the contribution of the higher digits cancels. It is always zero or one. Zero digits at the end include all remaining contributions. The first three registers stay below $m,j,m-j$, respectively, and the last stays between zero and $e$. This proves both the test and its finite-state property.

As one consequence, for each $p\mid m$ a run of $\lfloor\log_p m\rfloor+v_p(m)$ consecutive digits equal to $p-1$ anywhere in the base-$p$ expansion of $r$ suffices for all the tests in that base. In fact, at each of the last $v_p(m)$ positions of the run one has $s_i/p^i>1-1/m$. For $1\le b\le m$ this gives $\lfloor b s_i/p^i\rfloor=b-1$, so each such position adds one before truncation. The run can start at any position and may occur at different positions for different primes.
