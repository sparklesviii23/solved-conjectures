# Two criteria for primitive sequences and prescribed counting functions

A set of positive integers is **primitive** if no two distinct members divide one another. Write $A(x)=|A\cap[1,x]|$. All logarithms are natural unless a base is specified.

The first criterion tests the number of multiples that an earlier choice could exclude. The second uses a linear program on the divisibility order. In both tests the same bound must hold for all finite prefixes. Neither test assumes any regularity of the gaps in the input sequence.

## 1. Termwise bounds

Let $b_1<b_2<\cdots$ be positive integers. For a finite vector $0\le w(m)\le 1$ on $1\le m\le X$, set

$$
 W(x)=\sum_{m\le x}w(m),\qquad
 R_w(d)=\max_{1\le x\le X}
 \frac{\sum_{2\le l\le x/d}w(ld)}{\max(1,W(x))},\qquad
 E_X(w)=\sum_{d\le X}w(d)R_w(d).
$$

The cutoffs $x$ in the maximum are integers. The numerator counts the weight on **strict** multiples. Each $d$ can have a different maximizing cutoff.

**Theorem 1.** There is an infinite primitive sequence $a_1<a_2<\cdots$ with $a_j\le C b_j$ for some constant $C$ and every $j$ if and only if the following condition holds.

There is an integer $h\ge 1$ such that, for every $r\ge 1$, with $X=hb_r$, one can give the integers up to $X$ weights satisfying

$$
 0\le w(m)\le 1,\qquad W(hb_j)\ge j\quad(1\le j\le r),
 \qquad E_X(w)\le 2.
$$

Equivalently, one can require each $w(m)$ to be a **positive** integer multiple of $1/m^2$ in $[1/m^2,1]$. Thus each test for given $h,r$ can use finite rational arithmetic. There is no pairwise exclusion rule on the weights.

### Necessity

Take $h\ge C$ and assign weight $1$ to members of the primitive sequence and $1/m^2$ to all other integers. This gives the prefix inequalities. For $d$ outside the sequence, $w(d)R_w(d)\le 1/d^2$. For $d$ in the sequence, its strict multiples all lie outside it. Thus

$$
 w(d)R_w(d)\le\sum_{l\ge 2}\frac{1}{l^2d^2}
 \le\frac{1}{d^2}.
$$

In both bounds one can use $\sum_{l\ge 2}l^{-2}<\sum_{l\ge 2}1/(l(l-1))=1$. The sum over $d$ is less than $2$. This also proves necessity with the positive rational weights.

### Selection from real weights

Fix $h$ and suppose that the real weight tests hold. Extend each vector by zeros. By successive subsequence selection in $[0,1]$ and a diagonal subsequence, take a coordinatewise limit along $r\to\infty$. Denote the limit again by $w$. All prefix inequalities persist. For each fixed $X$, truncation to $X$ can only decrease the cost, and that truncated cost is continuous in the first $X$ coordinates. Hence $E_X(w)\le 2$. With $R(d)$ now the supremum over all positive integer cutoffs, monotone convergence gives

$$
 \sum_{d\ge 1} w(d)R(d)\le 2.
$$

Read the positive integers in order. Skip a number if it is a multiple of an earlier selection. Collect the other numbers in a group until the weight of the group first reaches $4$. Select from this group one positive-weight integer with least $R(d)$, and start an empty group. Every complete group has weight at least $4$ and less than $5$.

The set $D$ of selections is primitive. For each complete group $G$ with selection $d$,

$$
 4R(d)\le\sum_{m\in G}w(m)R(m).
$$

The groups are disjoint, so $\sum_{d\in D}R(d)\le 1/2$. For any cutoff $x$ with $W(x)\ge 1$, all skipped numbers up to $x$ have total weight at most

$$
 \sum_{d\in D}\sum_{2\le l\le x/d}w(ld)
 \le W(x)\sum_{d\in D} R(d)\le W(x)/2.
$$

The numbers read but not skipped therefore have weight at least $W(x)/2$. At most one unfinished group has weight below $4$. Every group completed by $x$ supplies a distinct selection at most $x$. It follows that

$$
 D(x)\ge W(x)/10-1,\qquad D(hb_j)\ge j/10-1.
$$

It remains to pass from a fraction of the required count to the full count. Merely changing the index from $j$ to $20j$ would require control of $b_{20j}/b_j$. The next lemma avoids that assumption.

### Increasing the count by a fixed factor

**Lemma.** For every infinite primitive set $D$ and every integer $L\ge 2$, there are a primitive set $A$ and a finite constant $K$ with $A(Kx)\ge L D(x)$ for every $x\ge 1$.

**Proof.** Write $v_p(d)$ for the exponent of $p$ in $d$. There is a finite set of primes $P$ and an integer $B\ge 1$ such that each $d\in D$ has $v_p(d)<B$ at two distinct primes in $P$.

To see this, fix $d_0\in D$. Every other $d$ has $v_p(d)<v_p(d_0)$ for at least one $p\mid d_0$. For each of the finitely many nonempty classes with $v_p(d)=j<v_p(d_0)$, choose one representative $e$ in the class. For any different member $d$ of this class, $e$ does not divide $d$. Some $q\mid e$ has $v_q(d)<v_q(e)$, and $q\ne p$ since the $p$-exponents agree. Include all prime factors of $d_0$ and the representatives in $P$. Include also two new primes dividing none of these finitely many numbers. The new primes handle $d_0$ and the representatives themselves. Choose $B$ larger than all the exponents in these numbers.

For each $p\in P$, replace exponent $a$ by a member of the following interval of integers.

$$
 I(a)=
 \begin{cases}
 [La,La+L-1],&a<B,\\
 \{a+(L-1)B\},&a\ge B.
 \end{cases}
$$

The intervals are disjoint and ordered by $a$. For each $d$ choose two primes with exponents below $B$. Use the left endpoints everywhere in $P$, except that on the chosen pair add offsets $i$ and $L-1-i$ for $0\le i<L$. Leave all exponents outside $P$ unchanged.

The $L$ images of one $d$ are incomparable because one exponent increases and the other decreases. Divisibility between images of different integers would imply divisibility between their originals by the order of the intervals. Every image is at most $Kd$ with $K=\prod_{p\in P}p^{(L-1)B}$. This proves the lemma.

Apply the lemma with $L=20$. Then $A(Khb_j)\ge 2j-20\ge j$ for $j\ge 20$. Increasing the constant to include the first nineteen terms proves Theorem 1.

## 2. Positive proportions at prescribed scales

Let $X_1<X_2<\cdots$ be any integers with $X_1\ge 2$. The question uses $X_i=2^{n_i}$. For $r\ge 1$ put $X=X_r$. Define $\lambda_r$ as the maximum $\lambda$ subject to the following finite linear constraints in $u_1,\ldots,u_X$ and $\lambda$.

$$
 \begin{aligned}
 &u_m\ge 0 &&(1\le m\le X),\\
 &\sum_{m\in C}u_m\le1 &&\text{for each divisibility chain } C\subseteq[1,X],\\
 &\sum_{m\le X_i}u_m\ge\lambda X_i &&(1\le i\le r).
 \end{aligned}
$$

A chain is a set whose members are pairwise comparable under divisibility. One can use only $O(X\log(2X))$ constraints. Introduce $t_m$ with $u_m\le t_m\le 1$ and impose $t_d+u_m\le t_m$ whenever $d\mid m$ and $d<m$. A feasible $t_m$ bounds every chain sum ending at $m$. Conversely, the largest chain sum ending at each $m$ gives feasible $t_m$.

**Theorem 2.** There is a primitive $A$ with $\inf_i A(X_i)/X_i>0$ if and only if

$$
 \inf_{r\ge 1}\lambda_r>0.
$$

Necessity follows by taking $u_m=1_A(m)$. For sufficiency, the same coordinatewise compactness argument as before gives $u_m\in[0,1]$ satisfying all finite chain inequalities and

$$
 \sum_{m\le X_i}u_m\ge\delta X_i\quad\text{for all }i
$$

for a fixed $0<\delta\le 1$. The rest of the proof converts these fractional counts to a single primitive set. The cutoffs $X_i$ must stay unchanged.

### Removing small prime factors

Take $Y$ large in terms of $\delta$. Set

$$
 \eta=\delta/64,\qquad M=Y^\eta,\qquad
 L=\exp\big(100\delta^{-1}(\log Y)^2\big).
$$

Write every positive integer uniquely as $m=sv$ with all prime factors of $s$ at most $Y$, and none of $v$ at most $Y$. The value $1$ is allowed for either factor. Denote the first factor by $s(m)$.

For fixed $Y$, the natural density of $m$ with $s(m)<M$ equals

$$
 \prod_{p\le Y}(1-1/p)\sum_{s<M}\frac1s
 \le \frac{1+\log M}{\log Y}.
$$

Indeed $M<Y$, and for each such $s$ one counts the allowed $v$ by periodicity. The reciprocal of the product is the sum of $1/s$ over all positive integers with prime factors at most $Y$, which includes all integers up to $Y$. For large $Y$ the bound is below $\delta/8$. Thus fewer than $\delta x/4$ integers up to $x$ have $s(m)<M$ for all sufficiently large $x$.

At the other end, counting multiples of prime powers gives

$$
 \frac1x\sum_{m\le x}\log s(m)
 \le\sum_{p\le Y}\frac{\log p}{p-1}
 \le 2(\log Y)^2
$$

for large $Y$. The last step bounds the sum of $1/(p-1)$ by a harmonic sum. Fewer than $\delta x/4$ integers have $s(m)>L$. Since $u_m\le 1$, at every sufficiently large prescribed cutoff $x=X_i$ the terms with $M\le s(m)\le L$ carry weight at least $\delta x/2$.

### A set with bounded chain length

Put $J=1+\lfloor\log_2(L/M)\rfloor$. For $v$ with no prime factor at most $Y$, define

$$
 g(v)=\sum_{\substack{M\le s\le L\\p\mid s\Rightarrow p\le Y\text{ for primes }p}}
                 \frac{u_{sv}}{s}.
$$

For any finite chain of such $v$, multiplication by the same $s$ preserves the chain. Consequently the sum of $g$ on the chain is at most $1+\log L$.

Set $\theta=\delta/(8J)$ and $V=\{v:g(v)\ge\theta\}$ on this domain. Each chain in $V$ has at most

$$
 H=\left\lceil(1+\log L)/\theta\right\rceil
$$

members. Split $V$ into $H$ primitive sets by assigning each $v$ the largest length of a chain in $V$ ending at $v$. This length strictly increases along proper divisibility.

Fix one of the large cutoffs $x$. Some range $D\le s<2D$ with $D=2^j M$ and $0\le j<J$ carries weight at least $\delta x/(2J)$ among the retained terms. In that range $v\le x/D$. Each $v$ outside $V$ contributes at most $2Dg(v)<2D\theta$ to the range. Together they contribute at most $2x\theta=\delta x/(4J)$. Since each $v$ contributes at most $2D$ even inside $V$, we have

$$
 |V\cap[1,x/D]|\ge \frac{\delta x}{8JD}
 \ge \frac{\delta x}{8JL}.
$$

### Combining the classes at the original cutoff

There are enough pairwise incomparable odd integers in $[3,M]$ with all prime factors at most $Y$ to give each class its own multiplier. In detail, $H=O_\delta((\log Y)^4)$. Fix seven distinct odd primes at most $19$. All products of these primes with nonnegative exponents of total

$$
 t=\left\lfloor \log M/\log 19\right\rfloor
$$

lie in $[3,M]$ for $Y$ large. They are pairwise incomparable and there are $\binom{t+6}{6}$ of them, which exceeds $H$ for sufficiently large $Y$. All requirements on $Y$ can therefore be met before taking any cutoff $x$.

Multiply each class by its assigned product. In a divisibility relation the small-prime parts would have to divide one another, forcing the same class. Inside a class the original $v$ are incomparable. The union is thus primitive. All its members are odd and greater than $1$, so one can also include $2$.

For each $v$ counted above, its image is at most $M x/D\le x$. The union therefore has at least $\delta x/(8JL)$ elements up to every sufficiently large prescribed cutoff $x$. The element $2$ ensures positive counts at the finitely many earlier cutoffs. This proves Theorem 2.

If a prescribed cutoff is $1$, a positive count there would force $1$ into the set. That precludes any further member. This explains the lower endpoint in Theorem 2.

## Scope

These are necessary and sufficient tests on finite prefixes, with a bound uniform in their length. The first is a nonlinear optimization condition. The second is a linear programming condition. Neither gives a stopping rule for arbitrary infinite input or a closed formula for the best constant. The separate sufficient hypothesis on greatest common divisors is discussed in the [problem note](problem.md).
