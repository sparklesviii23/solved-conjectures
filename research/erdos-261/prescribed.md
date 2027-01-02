# Exact solutions in prescribed arithmetic progressions and binary intervals

This is a partial result on Erdős 261(ii). It constructs solutions and lets the start vary in specified classes. It makes no claim that every start has a solution.

Write $D(x)=\sum_{i\ge0} i2^i e_i(x)$ for the binary digits $e_i(x)$. An exact word has $s=H-n\ge1$, $0<q<2^s$ odd, and
$$
 Hq-D(q)=n2^s.
$$
Bit $i$ of $q$ chooses the term with index $H-i$. We require $n\ge2$, so an exact word necessarily has at least two set bits. The [complement identity](carries.md), with $d=2^s-q$, gives the equivalent equation
$$
 Hd=2^{s+1}-2+D(d). \tag{1}
$$
Call $\{\log_2 n\}$ the fractional part of $\log_2 n$. Any prescribed initial binary word beginning in 1 amounts to an interval of positive length for this fractional part. All intervals below may be taken open, strictly inside that interval.

**Theorem 1.** Fix an integer $Q\ge1$, a residue $n_0$ modulo $Q$, and a nonempty open interval $I\subset(0,1)$. There are infinitely many exact words with
$$
 n\equiv n_0\pmod Q,\qquad \{\log_2 n\}\in I.
$$
In fact one can fix $d$ for the whole family, and take $s$ in an infinite arithmetic progression after a finite initial segment. The number of distinct such starts through $X$ is at least $c\log X$ for all sufficiently large $X$, with $c>0$ depending on the prescribed data.

**Theorem 2.** Fix $b,h\ge1$, an even class $n_0\bmod 2^b$, any odd $q_0\bmod 2^h$ and the same kind of interval $I$. There are infinitely many exact words with
$$
 n\equiv n_0\pmod {2^b},\qquad q\equiv q_0\pmod {2^h},\qquad
 \{\log_2 n\}\in I.
$$
The same fixed-$d$ and counting conclusions hold. Thus for even starts there is complete freedom to prescribe any fixed terminal selection pattern containing the last index, simultaneously with initial and final digits of the start. In Section 5 we also prescribe the length of the start modulo a given integer.

## 1. Two blocks whose joining carry is exact

Use integers $v\ge2$, $P\mid\gcd(v,2^v-1)$ and put
$$
 Y=2^v-1,\qquad B=Y/P,\qquad a=YB.
$$
The two $v$-bit blocks of $a=2^v(B-1)+(2^v-B)$ are complementary. Since $B$ is odd, $D(B-1)=D(B)$, and
$$
 D(a)=Y(D(B)-2)+vB2^v\equiv0\pmod Y. \tag{2}
$$
Here $P\mid v$ gives $Y\mid vB$. In particular $a$ has exactly $v$ set bits.

We will choose a positive integer $M$ so that
$$
 j=2(2^M-1)/a\in\mathbb Z,\qquad v\mid j,\qquad
 \gcd(j/v,a)=1,\qquad 2^j>a. \tag{3}
$$
Let $Z=2^j$ and $d=a(Z+1)$. The two copies of $a$ are disjoint, so
$$
 D(d)=(Z+1)D(a)+jaZ.
$$
Take $s=M+2j\ell$ and $C_\ell=(Z^{2\ell}-1)/(Z+1)$. Since $ja=2^{M+1}-2$, the numerator in (1) factors exactly as
$$
 2^{s+1}-2+D(d)=(Z+1)\left(2^{M+1}C_\ell+ja+D(a)\right).
$$
Hence we may set
$$
 H=j+\frac{2^{M+1}C_\ell+D(a)}a,\qquad n=H-s,\qquad q=2^s-d. \tag{4}
$$
Only the divisibility by $a$ needs to be arranged.

For an odd prime $l$ and $l\mid x-1$ write $\nu_l(x^u-1)=\nu_l(x-1)+\nu_l(u)$ for $u\ge1$. This follows from the binomial theorem for $u=l$ and the geometric sum for exponents prime to $l$, then iteration. Every prime $l\mid a$ divides $Y$. By (3),
$$
 \nu_l(Z-1)=\nu_l(Y),\qquad
 \nu_l(C_i-C_k)=\nu_l(Y)+\nu_l(i-k)\quad(i>k\ge0). \tag{5}
$$
The second formula uses $l\nmid Z+1$. Thus $C_\ell$ runs bijectively through the multiples of $Y$ modulo $a$ as $\ell$ runs modulo $B$. By (2) and oddness of $a$, integrality in (4) specifies exactly one class $\ell\bmod B$. We may take $\ell$ arbitrarily large there. Then $0<q<2^s$, $q$ is odd, $n\ge2$, and
$$
 n\sim 2^{s+1}/d,\qquad
 \log_2 n=s+1-j-2v+\log_2 P
     -2\log_2(1-2^{-v})-\log_2(1+2^{-j})+o(1). \tag{6}
$$
All logarithms of $1\pm x$ in (6) are ordinary real logarithms in base two. The error $o(1)$ is as $\ell\to\infty$ with the other parameters fixed. Also $d-1$ has $2v-1$ set bits, so there are exactly $2v-1$ omissions in the span. For a fixed choice of the parameters preceding $\ell$, (6) proves the counting conclusion along any infinite progression of valid $\ell$.

## 2. Arithmetic progressions

We use the elementary exponential lifting observation from [the earlier construction](exact.md). For any integers $U,V$ and $Q\ge1$ there is a residue class of $M$ modulo $L=\operatorname{lcm}(1,\ldots,Q)$ such that
$$
 U2^M-M-V\equiv0\pmod Q \tag{7}
$$
for all sufficiently large $M$ in it. Indeed start at $M\ge L$ and lift from modulus 1 to $L$ one prime factor at a time in increasing order with multiplicities. At a step from $F$ to $lF$ with $l^e\Vert lF$, replacing $M$ by $M+iF$ leaves $2^M$ fixed modulo $l^e$. For odd $l$ this follows from $(l-1)l^{e-1}\mid F$, and for 2 the power is already zero. Earlier congruences persist for the same reason. The term $-M$ gives exactly one lift among $0\le i<l$. The completed congruence persists on the eventual residue class modulo $L$.

Choose an odd prime $\rho>\max(Q,3)$, a prime $r\mid 2^\rho-1$, and a prime $p\mid 2^r-1$. Then the respective orders of 2 modulo $r,p$ are $\rho,r$, so $p>r>\rho$. For a parameter $t\ge1$ take
$$
 v=r p^t,\qquad P=p^t,\qquad Y=2^v-1,\qquad B=Y/P,\qquad a=YB.
$$
We have $P\mid Y$ by the prime-power formula in (5) applied to $2^r$. Every prime factor of $Y$ is greater than $r$ since the order of 2 modulo that factor is a nontrivial divisor of $v$. In particular $r\nmid Y$. The numbers $a$ and $T=\rho v^2 B$ are both coprime to $L$.

Take $M=Tz$ with $z>0$ coprime to $a$. For each prime $l\mid a$,
$$
 \nu_l(2^M-1)=\nu_l(Y)+\nu_l(M/v)
              =\nu_l(a)+\nu_l(v).
$$
This gives $a\mid 2^M-1$ and the correct valuations for $j$ at all primes of $a$, including $p$. Moreover $r\mid 2^M-1$ since $\rho\mid M$, so $v\mid j$. This proves (3) once $M$ is sufficiently large.

We can impose any class of $M$ modulo $L$ by taking $z$ in a prescribed class modulo $L$ and $z\equiv1\pmod a$, using the Chinese remainder theorem. Choose the class from (7) for
$$
 2^{M+1}+D(a)-2-aM\equiv a n_0 \pmod Q. \tag{8}
$$
Indeed $a$ is invertible modulo $Q$, and the case $Q=1$ is automatic. After fixing $M$, impose also $\ell\equiv0\pmod{QL}$, compatible with the integral class modulo $B$ by coprimality.

For the odd part $Q'$ of $Q$, $Z^{2L}\equiv1\pmod{Q'}$ by Euler's theorem. Split
$$
 C_\ell=(Z-1)\sum_{i=0}^{\ell-1} Z^{2i}
$$
into groups of $L$ terms. The groups are identical modulo $Q'$ and their count is a multiple of $Q'$. Thus $Q'\mid C_\ell$. Also $2^{M+1}$ annihilates the 2-part of $Q$ for large $M$. Applying (4) and $Q\mid 2j\ell$ gives
$$
 an\equiv aj+D(a)-aM=2^{M+1}+D(a)-2-aM\equiv a n_0\pmod Q.
$$

It remains to put the fractional logarithm in $I$. The numbers $t\log_2 p$ modulo one are dense even for arbitrarily large $t$, since $p$ is an odd prime. The elementary irrational rotation argument is recalled in [exact.md](exact.md). Choose $t$ arbitrarily large with fractional part in the middle third of $I$, so that the $v$ correction in (6) is negligible. Next choose $M$ sufficiently large as above to bound the $j$ correction, then take all sufficiently large $\ell$ in the required class. This proves Theorem 1.

## 3. Prescribing the final digits of the selection word

For Theorem 2 use
$$
 P=3^t 7^u,\qquad v=2P,\qquad t\ge1,\quad u\in\{0,1\}.
$$
Here $P\mid 2^v-1$. Indeed the valuation at 3 follows from $2^2-1=3$ and the factor $3^t$ in $v$. When $u=1$ we use $3\mid v$ and $7\mid 2^3-1$. Every odd prime of $v$ divides $Y$. Now take $M=vPB z$ with positive $z$ coprime to $a$. Again for $l\mid a$ the valuation of $2^M-1$ is $\nu_l(a)+\nu_l(v)$. As $j$ is twice an odd integer and $v$ has only one factor 2, this proves (3) for sufficiently large $z$.

For $h\ge3$, the powers of 3 modulo $2^h$ are precisely the residues 1 or 3 modulo 8. Indeed $\nu_2(3^{2^i}-1)=i+2$ for $i\ge1$, by repeated squaring from $3^2-1=8$. Thus the order is $2^{h-2}$ and the inclusion in those two classes is equality by counting. Multiplication by 7 supplies the other two odd classes. Enlarging $h$ to 3 if necessary, choose $u$ and one progression of $t$ for which
$$
 -P^{-1}\equiv q_0\pmod {2^h}.
$$
Along this progression $\log_2 P$ modulo one is dense by irrationality of $\log_2 3$. Choose a sufficiently large $t$ in the progression with fractional part in the middle third of $I$. For $v,j,s\ge h$, $a=Y^2/P\equiv P^{-1}\pmod {2^h}$, so $q\equiv-d\equiv-P^{-1}$ as required.

For $M,j\ge b$ and $2^b\mid\ell$, (4) gives
$$
 n\equiv (D(a)-2)a^{-1}-M\pmod {2^b}. \tag{9}
$$
The first term on the right is even. The multiplier $vPB$ of $z$ has exactly one factor of 2, so any even class of $M$ can be imposed while keeping $z\equiv1\pmod a$. Choose this class to get $n_0$. Take $z$ sufficiently large, then choose $\ell$ in the integral class modulo $B$ and divisible by $2^b$. Equation (6) proves Theorem 2.

## 4. A sharp local consequence

For $h\ge1$, the possible pairs $(H,q)\bmod 2^h$ of exact words of span at least $h$, over all even starts, are **exactly**
$$
 \left\{(D(w)w^{-1},w)\bmod 2^h:\ 0<w<2^h,\ w\text{ odd}\right\}. \tag{10}
$$
Necessity follows by reduction of the exact equation. Sufficiency follows from Theorem 2 for each $w$, even with a prescribed even starting class modulo any fixed power of 2 and a prescribed leading word. Thus every suffix passing the low-bit equation occurs in genuine exact solutions. This also shows why the [image bound](image.md) can restrict the endpoint classes while leaving all odd selection words possible when the endpoint may vary.

## 5. Length control

In Theorem 2 one may additionally prescribe $\lfloor\log_2 n\rfloor$ modulo any fixed integer $R\ge1$. Write $R=2^f R'$ with $R'$ odd. Increase $b$ to at least $f$ and choose an even lift of $n_0$.

Here is a refinement of $P$ that keeps the proof of Section 3 valid. Form a finite set of odd primes by visiting all odd primes $l\le\max(R,7)$ in increasing order and including $l$ if the order of 2 modulo $l$ divides twice a product of powers of primes already included. Both 3 and 7 are included. Put $P$ equal to a product of positive powers of all included primes. Take each exponent large enough to dominate its exponent in $R$ and all the orders used for inclusion. With $v=2P$, every included prime $l$ has order dividing $v$, and $\nu_l(Y)\ge1+\nu_l(P)$ by the odd-prime formula. Thus $P\mid Y$. Conversely if an odd $l\mid R$ divides $Y$, its order divides $v$ and every prime factor of that order is smaller than $l$, so $l$ was included. Consequently for every prime power $l^e$ exactly dividing $R'$ with $l\mid a$ we have $l^e\mid v$. The choice $M=vPB z$ of Section 3 again gives (3) whenever $z$ is sufficiently large and coprime to $a$.

Fix the exponents except those of 3 and 7. As in Section 3 we may meet $-P^{-1}\equiv q_0\pmod {2^h}$ with an arbitrarily large fixed exponent of 7 and the exponent $t$ of 3 running in a progression. Refine this progression so $P$ is constant modulo both $2^b$ and $R$ for sufficiently large $t$. Powers modulo a fixed integer are eventually periodic, also when the base is a nonunit. Now $a\equiv P^{-1}$ and $D(a)$ are fixed modulo $2^b$ since $v\ge b$ eventually. Thus (9) fixes the required class of $M$ modulo $2^b$. Furthermore $j\equiv-2a^{-1}\pmod {2^b}$ for $M\ge b$.

Let $R_0$ be the product of those prime powers exactly dividing $R'$ whose primes are absent from $a$. The preceding characterization makes $R_0$ independent of $t$. Impose the following extra conditions:
$$
 z\equiv0\pmod {R_0},\qquad 2\ell\equiv1\pmod {R_0}.
$$
They are compatible with all the earlier ones on $z$ and $\ell$ since $R_0$ is odd and coprime to $a$. They ensure $M+j(2\ell-1)\equiv0\pmod{R_0}$. For the other prime powers of $R'$, $v$ and hence $M,j$ are already divisible by them.

When the fractional part of $\log_2 P$ is in the middle third of $I$ and the corrections in (6) are small enough,
$$
 \lfloor\log_2 n\rfloor=M+j(2\ell-1)+1-2v+\lfloor\log_2 P\rfloor. \tag{11}
$$
The first four terms on the right, taking $j(2\ell-1)$ as one term, have a fixed sum modulo $R$. This follows for the odd part from the preceding paragraph, and for the 2-part from the prescribed classes and $2^b\mid\ell$. Hence we need only prescribe $\lfloor\log_2 P\rfloor\bmod R$. Density of $\log_2 P/R$ modulo one along the progression for $t$ achieves this and the desired fractional part simultaneously. Choose $t$, then $z$ and $\ell$ sufficiently large in that order. This proves the claimed refinement.

## 6. Limits of the construction

Here $s$ grows without bound, but for each fixed $d$ the difference $s-\log_2 n$ tends to the constant $\log_2 d-1$. These families do not supply the much longer spans required, for example, by large starts that are powers of 2. A prescribed residue of $n$ and a prescribed interval for its leading digits leave infinitely many possible middle digits. Neither (10) nor the freedom in (11) allows one to replace the resulting start by a specific integer. In particular these theorems do not establish termination for all starts.
