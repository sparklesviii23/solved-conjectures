# Regular extensions cannot solve any of the eight exceptional cases

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-numtheory-15-bonciocat-2020/report) · Partial result

## Abstract

A $D(n)$-set consists of distinct positive integers for which each pair product plus $n$ is a square. An identity excludes the two regular fourth entries for every nonsquare integer $n$. For $n\in\{-3,3,5,8,20\}$ a separate calculation excludes unrestricted fourth entries for 2,711 admissible non-Euler triples with largest member at most $10^9$. The proof combines descent, continued fractions, a logarithmic bound and a sieve on Pell indices. The unrestricted quadruple problem remains open.

## Introduction

### The problem

In a Diophantine quadruple, multiplying any two entries and adding a fixed number must give a square. An identity rules out the usual regular fourth entries for every nonsquare parameter. A separate exact search treats other extensions of bounded triples without putting a size limit on the fourth entry. The general conjecture remains open.

### Method

A bound on the largest member of the initial triple gives a finite list of Pell equations. It does not bound the fourth member. A logarithmic estimate bounds the index in each orbit, and modular tests discard entire residue classes of indices.

## Statement of the problem

[Bonciocat, Cipu and Mignotte, introduction](https://arxiv.org/abs/2010.09200). A $D(n)$ set has distinct positive integer elements with every pairwise product plus $n$ a square. The source settles $-1,-4$. The earlier reduction takes 12 to 3. The unrestricted cases $-3,3,5,8,20$ remain.

The archived computational search tested regular extensions up to a size cutoff. In fact **no triple of any size admits either regular extension** when $n$ is any of $-4,-3,-1,3,5,8,12,20$. More generally this holds for every nonzero integer $n$ that is not a square.

Let $r^2=ab+n$, $s^2=bc+n$, $t^2=ac+n$. The two formal regular candidates are
$$d=a+b+c+2(abc\pm rst)/n.$$
Multiplying out gives
$$n(ad+n)=(as\pm rt)^2,$$
and the other two identities follow by permuting $a,b,c$. If $d$ were a fourth element then $ad+n$ would be an integer square. If nonzero this makes $n$ a rational square and thus an integer square. Otherwise the same argument forces $bd+n=cd+n=0$, contradicting positivity of $d$ and distinctness. This eliminates the whole branch, including negative $n$ and zero pairwise squares.

A further necessary size test for any remaining quadruple $a<b<c<d$ with $n>0$ comes from the two integers $X=\sqrt{(ac+n)(bd+n)}$, $Y=\sqrt{(ad+n)(bc+n)}$. Their squares differ by $n(b-a)(d-c)>0$. Thus $n(b-a)(d-c)\ge X+Y>2\sqrt{abcd}$. In particular $d>4abc/(n^2(b-a)^2)$. This can be used to skip early candidates in simultaneous Pell sequences. It supplies no upper bound.

The identities above are direct multiplication certificates. For a test with $n=3$, $a=1,b=6,c=13$ give $r=3,s=9,t=4$ and $d=144$ or 0, neither acceptable. The outstanding task is to exclude irregular extensions. Neither the regular identity nor any single local congruence excludes those.

## A bounded triple with an unrestricted fourth element

Call a triple $a<b<c$ Euler if $(c-a-b)^2=4(ab+n)$. This is a condition on three entries. It differs from regularity of a fourth entry in the preceding section. For $n=-3,3,5,8,20$ the attached calculation excludes a fourth distinct positive integer of **any size** for every non-Euler triple with $c\le 10^9$ that could occur in a quadruple. The corresponding counts of tested triples are $304,569,280,847,711$. There are 49,133 starting orbits. This leaves larger triples and does not by itself exclude an Euler triple.

First impose only necessary congruences for a quadruple. For $n=-3,5$, two odd entries must be opposite modulo four, so there are at least two even entries. An even pair has product four modulo eight, forcing both entries to be two modulo four. An odd partner would instead force an even entry to be four modulo eight. For $n=3$ there is at most one even entry and it is two modulo four. For $n=8$ an all-even quadruple would halve to a $D(2)$ quadruple, impossible since products would have to be two or three modulo four. Thus there would be at most one even member of that halved set and two odd members in the same class modulo four, a contradiction. In the original set an odd member forces all even ones to be multiples of four, with residue 4, 8 or 12 modulo 16. Two of these cannot coexist.

For $n=20$ there are at most two odd entries since three odd pair products would all be five modulo eight, with nonsquare product. In a mixed set every even entry is divisible by four. For an even pair the product divided by four, plus five, is then an odd square, forcing both entries to be four modulo eight. An all-even set halves to the case $n=5$ with the same conclusion. For $n=12$ the analogous odd-pair argument leaves at least two even entries. An odd partner would force both to be multiples of four, giving a nonsquare twelve modulo sixteen. Halving therefore reduces this case to $n=3$.

## Generating the triple list

Put $C=10^9$, $D=ab$, $w=n(a+b+c)+2abc$ and $E=w-2rst$, using nonnegative roots and the order $s^2=bc+n$, $t^2=ac+n$. Direct expansion gives
\[
 aE+n^2=(as-rt)^2,\quad bE+n^2=(bt-rs)^2,\quad
 E(w+2rst)=n^2((c-a-b)^2-4r^2).
\]
If $D\ge3|n|$, then $w\ge Dc$. Positive $E$ satisfies $E\le n^2 C/D$. Negative $E$ forces $c\le6n^2$ since $4r^2\le 16D/3$. The case $E=0$ is Euler. The small-$c$ alternative gives $D\le36n^4\le n^2 C$, and small $D$ already meets the same bound.

Thus it suffices to enumerate $r^2\le n^2 C+n$, factor $r^2-n$, and take the ordered divisor pairs. For $D<3|n|$ or $c\le6n^2$ the code scans the possible roots $t$. In the positive case it scans $u=\sqrt{aE+n^2}\le\sqrt{n^2+n^2C/b}$, computes $v=\sqrt{bE+n^2}$ when integral and tests both roots of the quadratic
\[
 c=a+b+\frac{(2D+n)E\pm2ruv}{n^2}.
\]
It checks the original square conditions and removes duplicates. Floating square-root estimates are corrected by integer comparisons. Pair products fit within signed 64 bits and the larger numerators use signed 128-bit arithmetic.

## Exhausting the Pell orbits

If $d$ extends a triple, put $x^2=ad+n$, $y^2=bd+n$, $z^2=cd+n$, with nonnegative roots. The tests verify that all three pair products are nonsquares. With $U=bx,V=y$ the first pair gives
\[
 U^2-DV^2=M=nb(b-a).
\]
Remove $h=\gcd(U,V)$, put $m=|M|/h^2$, and write $(u,v)=(U,V)/h$. Then $v$ is invertible modulo $m$ and $k=u/v\bmod m$ satisfies $k^2=D\bmod m$. The code factors $|n|,b,b-a$ by trial division and enumerates every possible $h$. For each prime power it finds all roots modulo the prime by Euler's criterion and a checked square root with its negative, treating zero and two separately. Lifting $k$ to $k+ip^j$ is a linear congruence in $i$ modulo $p$. Combining the lists by the Chinese remainder theorem exhausts the roots.

Two primitive solutions with the same $k$ differ by an integral unit of norm one. Indeed, each coefficient of the product of the first element with the conjugate of the second is divisible by $m$. To find a representative put $u=mA+kv$. Then
\[
 \left|\frac{A}{v}-\frac{\sqrt D-k}{m}\right|
 =\frac{1}{v(u+\sqrt D v)}<\frac{1}{2v^2}.
\]
Here $u,v>0$ for an extension, and either $D>4$ or the norm is positive and $D\ge2$. Legendre's criterion places $A/v$ among the continued-fraction convergents. Starting at $(P,Q)=(-k,m)$, the digit $f$ is the floor of $(P+\sqrt D)/Q$, followed by $P'=fQ-P$, $Q'=(D-P'^2)/Q$. For convergent $A_i/V_i$ indexed from zero, the recurrence gives
\[
 (mA_i+kV_i)^2-DV_i^2=(-1)^{i+1}mQ_{i+1}.
\]
Indeed the initial two norm values at indices $-1,0$ are $m^2,-mQ_1$, and the polar product of the corresponding vectors is $mP_1$. The next vector is $f$ times the last plus the previous, giving the identity and the alternating polar product by induction. A repeated state with the same parity therefore certifies exhaustion. Eventual periodicity follows from the quadratic irrational continued fraction theorem.

The first positive norm-one convergent for $m=1,k=0$ supplies the least unit $\epsilon=r_0+s_0\sqrt D>1$ by the same approximation test and the increasing positive numerators. Division by its powers shows that every positive unit of norm one is a power of it. Divisibility by $b$ of the first coordinate and $x^2=n\bmod a$ are invariant under the resulting transformation
\[
 (x,y)\longmapsto(r_0x+as_0y,\;bs_0x+r_0y)
\]
and its inverse. Orient the representative by an overall sign so the real embedding is positive, then shift to the first nonnegative pair. All possible extensions occur at indices $j\ge0$ from such starts.

## A uniform upper bound for the index

Apply the same reasoning to $a,c$. Write
\[
 L_b=x+\sqrt{a/b}\,y=\rho_b\epsilon_b^j,\qquad
 L_c=x+\sqrt{a/c}\,z=\rho_c\epsilon_c^\ell.
\]
The norm of $L_b$ is $K_b=n(1-a/b)$, with $10^{-9}\le |K_b|\le20$. The start satisfies $\sqrt{|K_b|}\le\rho_b<\epsilon_b\sqrt{|K_b|}$ since the preceding pair has a negative coordinate. Identical bounds hold for $c$. For the ordinary square-root continued fraction, after the initial step the reduced states have $0<P<\sqrt D$ and $0<Q\le2\sqrt D$. Counting states with parity gives at most $4D+O(1)$ steps before a repeat. Each digit is at most $2\sqrt D$, so the convergent recurrence and $D\le10^{18}$ give $\log\epsilon_b<10^{21}$, also for $c$. Since $b\rho_b$ is an algebraic integer and the conjugate of $\rho_b$ is $K_b/\rho_b$, both the absolute logarithmic heights and absolute real logarithms of the starts are below $10^{22}$.

Let $J=\max(j,\ell)\ge100$. Each fundamental unit exceeds $e$, so $x\ge e^{J-20}/3$ using $2x=L_i+K_i/L_i$. The two constants $K_b,K_c$ are distinct. Subtracting the square roots in $L_i=x+\sqrt{x^2-K_i}$ gives
\[
 0<|L_b/L_c-1|\le20/x^2.
\]
Use the real form of [Matveev's bound as stated by Ddamulira, Gómez and Luca, Theorem 2](https://arxiv.org/pdf/1707.07519#page=4) for $\rho_b/\rho_c,\epsilon_b,\epsilon_c$ with exponents $1,j,-\ell$, omitting trivial factors. The field has degree at most four. The height inequality for a quotient permits $A_i=10^{24}$ for every factor. With $B=J$ the theorem gives
\[
 \log |L_b/L_c-1|>-10^{87}(1+\log J).
\]
The preceding upper estimate contradicts this for $J\ge10^{100}$, first at the endpoint and then by differentiation. It is enough to sieve $0\le j<10^{100}$.

## Finite checks and scope

The sieve starts with every orbit modulo one. On increasing the index modulus from $m$ to $fm$ it takes all $f$ lifts of every surviving class. For each odd prime $p$ used, $p\nmid ab$ and the program verifies that the unit raised to the chosen period is one modulo $p$, with period dividing the current index modulus. It discards a class only if
\[
 (c/a)x^2+(1-c/a)n
\]
is a nonsquare modulo $p$. This expression equals $cd+n$. The last modulus exceeds the index bound. Any remaining residue below the bound is the only possible index in its class. The program tests indices up to 100 directly, and reports any larger one below the bound as inconclusive. The [completed log](nonregular.log) has no inconclusive cases.

Run the following commands in the directory containing the source files with a C++17 compiler supporting 128-bit integers and Python 3 with assertions enabled.

~~~sh
c++ -O3 -std=c++17 generate.cpp -o generate
for n in -3 3 5 8 20
do
  ./generate "$n" 1000000000 0 > "triples_$n.dat"
done
python3 -B verify.py T
~~~

Only triples marked T enter this certificate. Keeping additional Euler triples in the generated files does not change the calculation. The outstanding problem is to rule out unrestricted triples that escape these bounds.

## References and supporting material

Nicolae Ciprian Bonciocat, Mihai Cipu, Maurice Mignotte, *There is no Diophantine $D(-1)$--quadruple* (2020), [arXiv:2010.09200](https://arxiv.org/abs/2010.09200).

[Problem statement](../problem.md) · [Earlier material](../answer.md)

[generate.cpp](generate.cpp) · [nonregular.log](nonregular.log) · [pell.py](pell.py) · [sieve.py](sieve.py) · [verify.py](verify.py)
