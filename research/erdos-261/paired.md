# Two exact starts at one endpoint, with a longer span

The [prescribed-digit construction](prescribed.md) gives starts in every arithmetic progression and leading binary interval. In those fixed-$d$ families $s=\log_2 n+O(1)$. Here we obtain families subject to the same requirements with
$$
 s=2\log_2 n-\log_2\log_2 n+\log_2 a-1+o(1), \tag{1}
$$
where $a$ is an odd positive integer fixed within the family. We also obtain a second start with the same last term. The dependence of the start on freely chosen parameters remains the main limitation.

**Theorem.** Under either set of prescribed data in Theorems 1 and 2 of [the preceding note](prescribed.md), there are infinitely many exact solutions for the specified class of $n$ satisfying (1). In Theorem 2 one may also prescribe $\lfloor\log_2 n\rfloor$ modulo any fixed integer. Within each family the number of omissions is fixed and one obtains at least $c\log\log X$ distinct starts through $X$ for all sufficiently large $X$ with $c>0$ depending on the data.

## 1. Choosing the join before the start

Use the preceding notation $P\mid\gcd(v,2^v-1)$, $Y=2^v-1$, $B=Y/P$, $a=YB$, so
$$
 D(a)=Y(D(B)-2)+vB2^v.
$$
This time we insist on $\ell=1$. Take
$$
 M=v^2 B g/2,\qquad j=2(2^M-1)/a,\qquad Z=2^j,
$$
where $g$ is chosen as follows.

* For Theorem 1 use its primes $\rho,r,p$, $v=r p^t$, $P=p^t$, and $g=2\rho z$.
* For Theorem 2 use its $v=2P$, including the length refinement when required, and $g=z$.

In both rows $z$ is any sufficiently large positive integer. In particular we allow a nonunit modulo $a$.

**Lemma.** In both rows $j$ is an integer multiple of $v$ and
$$
 j/v\equiv g\pmod B,\qquad Z-1\equiv Yg\pmod a. \tag{2}
$$

To see this put $k=M/v$. For every odd $l\mid Y$, the prime-power formula from the preceding proof gives
$$
 \nu_l(2^M-1)=\nu_l(Y)+\nu_l(k)\ge\nu_l(a)+\nu_l(v).
$$
All primes of $a$ divide $Y$. The remaining factor $r$ of $v$ in the first row divides $2^M-1$ since $\rho\mid M$, while the factor 2 of $v$ in the second row divides $j$ by definition. Thus $j/v$ is integral. By binomial expansion
$$
 \frac{j}{v}=g\left(1+\sum_{i=2}^{k}\binom{k-1}{i-1}\frac{Y^{i-1}}{i}\right).
$$
For each odd $l\mid Y$ the summands in parentheses after 1 have valuation at least $\nu_l(Y)$ because $\nu_l(i)\le i-2$ for $i\ge2$. Hence $j/v\equiv g\pmod Y$, implying the first part of (2). The second follows by expanding $(1+Y)^{j/v}$ modulo $a$, which divides $Y^2$.

Now the integrality condition from the preceding construction is simply
$$
 2g+D(a)/Y\equiv0\pmod B. \tag{3}
$$
Indeed $2^{M+1}\equiv2\pmod a$ and $C_1=Z-1$. In each row (3) specifies one class of $z$ modulo $B$ since $B$ is odd and $\rho\nmid B$ in the first row.

## 2. Two identities

Set
$$
 s=M+2j,\qquad H=\frac{2^{M+j+1}-2+D(a)}{a},\qquad n=H-s.
$$
The integer $H$ is exactly $j+(2^{M+1}(Z-1)+D(a))/a$, integral by (3). There are two simultaneous equalities
$$
 Ha=2^{M+j+1}-2+D(a),\qquad
 H a(Z+1)=2^{M+2j+1}-2+D\big(a(Z+1)\big).
$$
The second follows by multiplication of the first by $Z+1$ using $ja=2^{M+1}-2$ and $D(a(Z+1))=(Z+1)D(a)+jaZ$. We take $M$ so large that $Z>a$. Thus both starts $n+j$ and $n$ have exact words ending at $H$, with respective complement parameters $a$ and $a(Z+1)$. Positivity of the starts and the word bounds hold for all sufficiently large $M$. The longer word has exactly $2v-1$ omissions.

Here $\log_2 n=j+M+1-\log_2 a+o(1)=j+\log_2 j+o(1)$ as $z$ grows with $a$ fixed. This proves (1) and also
$$
 \log_2 n=M+j+1-2v+\log_2 P-2\log_2(1-2^{-v})+o(1). \tag{4}
$$
As in the earlier proof take the exponent $t$ arbitrarily large with $\{\log_2 P\}$ in the middle third of the desired open interval, then take $z$ sufficiently large. Each progression of admissible $z$ gives the counting claim since $M$ is linear in $z$ and $\log_2\log_2 n=M+O(1)$ for fixed $a$.

## 3. Imposing any arithmetic progression

Use the first row with $L=\operatorname{lcm}(1,\ldots,Q)$. In addition to (3) we can prescribe $M\bmod L$ arbitrarily, since $M=\rho v^2 B z$ and both $\rho v^2 B$ and $B$ are coprime to $L$. We need
$$
 2^{M+j+1}-2+D(a)-a(M+2j+n_0)\equiv0\pmod Q. \tag{5}
$$
Although $j$ depends on $M$, it does not prevent lifting.

Lift a class of $M$ from 1 to $L$ one prime factor at a time in increasing order with multiplicities. At a step from $F$ to $lF$ with $l^e$ exactly dividing $lF$, take any sufficiently large admissible values of $M$ congruent modulo $F$. The quantities $2^M$ agree modulo $lF$. For every odd prime power $d$ dividing $lF$ its Euler totient divides $F$, and powers of two divide $2^M$ for large $M$. Hence $j=2(2^M-1)/a$ is also fixed modulo $lF$. The exponent $M+j+1$ is fixed modulo $F$, so its power of two is fixed modulo $lF$ by the same reasoning. Thus in (5) only $-aM$ changes modulo $lF$ when taking the $l$ possible lifts, giving exactly one successful lift of a solution modulo $F$. The case $Q=1$ needs no lifting. This proves the first assertion.

## 4. Prescribing a terminal word and a length class

Use the second row. The same choice of $P$ as before gives $q\equiv-P^{-1}\pmod{2^h}$. With $M$ sufficiently large,
$$
 j\equiv-2a^{-1}\pmod{2^b},\qquad
 n\equiv (D(a)+2)a^{-1}-M\pmod {2^b}. \tag{6}
$$
Now $M=vPB z$ has multiplier of 2-adic valuation one. The second congruence permits every even starting class, compatibly with (3).

For the extra length specification use the prime set and progression of $t$ in Section 5 of [the preceding note](prescribed.md). Again $R=2^f R'$ with $R'$ odd, $b\ge f$ and $R_0$ the product of those prime powers exactly dividing $R'$ whose primes are absent from $a$. We impose $M+j\equiv0\pmod{R'}$. At prime powers dividing $R'/R_0$ this holds already since each divides $v$. At prime powers $l^e$ in $R_0$, proceed in increasing order of the primes and lift one power at a time. At the step to $l^i$ change $z$ by multiples of
$$
 2^b B\,(l-1)l^{i-1}\prod_{p^d\parallel R_0,\ p<l}p^d(p-1).
$$
The multiplier has $l$-adic valuation $i-1$, since $l\nmid B$. It preserves (3), (6) and all previously imposed conditions on $M+j$ by Euler's theorem, and it fixes $j\bmod l^i$ by the same theorem since $l\nmid a$. The multiplier $vPB$ of $z$ is prime to $l$, so $M$ runs through all lifts and one succeeds. The congruences persist on an infinite progression of $z$, for instance by taking subsequent increments divisible by $2^b B\prod_{l^e\parallel R_0}l^e(l-1)$.

For the 2-part of $R$, (6) fixes $M+j$ modulo $2^f$ after fixing the lifted starting class and $P$ modulo $2^b$. Equation (4) gives
$$
 \lfloor\log_2 n\rfloor=M+j+1-2v+\lfloor\log_2 P\rfloor
$$
for the same interior choice of fractional part and sufficiently large parameters. Thus the same irrational rotation as before supplies the desired length class. This proves the theorem.

## 5. Checks and limitation

Run `python3 check_prescribed.py` from this directory. The script tests modular calculations without ever materializing the huge $2^M$ in the general parameter families. It also checks the actual word equality directly in small instances of the algebra. For example $v=2$, $P=1$, $B=3$, $a=9$, $M=12$, $j=910$ give both spans 922 and 1832 at the same endpoint.

These paired constructions give exact solutions of unbounded span. In each family the start varies and the span is still bounded by a constant times its logarithm. They cannot cover all starts, by the [forced-prefix bound](proof.md) for powers of two. In particular they do not justify separate vanishing of the raw parts of the error at deep cuts.
