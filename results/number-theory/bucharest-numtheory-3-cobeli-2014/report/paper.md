# The first omission in Sloane's list is 41

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-numtheory-3-cobeli-2014/report) · Partial result

## Abstract

For the western edge of the Z-game, the list obtained from the first 500 rows is complete through 40. Its first missing entry is 41. Squarefreeness excludes 4, and the addition of 41 and 57 gives completeness through 72. Restrictions on the binary digits of the row index and congruence tests leave precisely 73, 89 and 97 undecided through 105. The completeness assertion through 72 ranges over the entire infinite triangle.

## Introduction

### The problem

A finite list of values from the left edge of the Z-game triangle first misses a value at 41. The value 4 is impossible because every edge entry is squarefree. Adding 41 and 57 makes the list complete through 72. The argument isolates three unresolved candidates through 105 and explains why simply extending the row search cannot establish completeness.

### Method

An example in one row proves membership. Exclusion requires a restriction valid for every row index. The binary expansion of the index supplies such a restriction and reduces the remaining cases to arithmetic tests.

## Statement of the problem

For [Cobeli and Zaharescu, Question 3](https://arxiv.org/abs/1411.1334), the **exact completeness cutoff** of the displayed list from 500 rows is 40. The first seven entries \(1,2,3,5,6,15,17\) and the eighth entry \(33\) are correct, and the next entry must be \(41\), absent from the list. Four is impossible. The list corrected by adding 41 and 57 is complete through 72, for the entire infinite triangle. Of all integers through 105, the only membership questions still unresolved in this note are **73, 89 and 97**.

Thus the question of how far the printed list is correct is answered. Completeness through 105 remains open.

## Global restriction

Write \(n=m-1\), let \(S(n)\) be its binary submasks and put
\[
                            R(n)=\prod_{s\in S(n)}(1+s).
\]
By [414](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/number-theory/bucharest-b-cpz-2-cobeli-2015/report/paper.md) and [415](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/number-theory/bucharest-b-cpz-3-cobeli-2015/report/paper.md), \(W(m)\) is squarefree and \(R(n)/W(m)\) is an integer square. This excludes 4. The argument requires a restriction valid without a row bound.

For \(n\ge128\), let \(2^b\) be its leading bit and let \(a\) be the number of trailing ones. If \(a\le b-3\), then
\[
                                   W(n+1)\equiv1\pmod 8.
\]
To see this, pair the submasks \(s\) without the leading bit with \(s+2^b\). Since the bit at \(a\) is zero, \(v_2(s+1)\le a\). Both entries have the same 2-adic valuation, and after removing it their odd parts are congruent modulo 8, since \(b-a\ge3\). Their combined valuation is even, and the product of their odd parts is 1 modulo 8. Dividing by a square leaves the claimed odd residue.

If \(a\ge b-2\), the submasks include every integer from \(2^b\) through \(2^b+2^{b-2}-1\). By [Nagura's theorem](https://www.jstage.jst.go.jp/article/pjab1945/28/4/28_4_177/_article) there is a prime \(q\) strictly between \(2^b\) and \(6\cdot 2^b/5\). It occurs as an \(s+1\), and no other term is a multiple of \(q\) because all are at most \(2^{b+1}<2q\). Thus \(W(n+1)\ge q>105\).

The [direct triangle check](prefix.py) gives precisely
\[
  1,2,3,5,6,15,17,33,55,65,70,105
\]
through row 128 when restricted to outputs at most 105. Rows 513 and 1025 contribute 57 and 41 as observed in the [later paper, §6.2](https://arxiv.org/abs/1511.04315). The squarefree integers at most 105 congruent to 1 modulo 8 outside this combined list are exactly 73, 89 and 97. This proves the claimed infinite completeness cutoff.

## No residual candidate on a one-bit or two-bit row

Here bits refer to \(n=m-1\). Set \(F_i=1+2^i\) for \(i\ge1\). Neither 73 nor 89 divides any \(F_i\), since the orders of 2 divide 9 and 11 respectively. If \(97\mid F_i\), then \(8\mid i\) since \(2^{24}\equiv-1\pmod{97}\) forces the order to have 2-adic valuation 4. In that case \(F_i=97z^2\) is impossible modulo 3. This settles one bit.

The claim is that for \(i>j\ge1\), the squarefree kernel of \(F_iF_j\) is neither 1 nor any of the three candidates. Write \(d=\gcd(i,j)\). The common divisor of \(F_i,F_j\) is 1 unless both \(i/d,j/d\) are odd, when it is \(F_d\). Indeed in the group of units modulo a common divisor, raising the two equations \(2^i=2^j=-1\) to \(j/d,i/d\) respectively excludes opposite parity, and a Bézout combination gives \(2^d=-1\) in the odd case.

If the gcd is 1, a product with kernel 1 would require both \(F_i,F_j\) to be squares, whereas only \(F_3\) is a square by factoring \(z^2-1=2^i\). A product with prime kernel would require one of the two factors to have that kernel, already excluded.

For the other case the argument uses the elementary fact
\[
                  \frac{u^{2r+1}+1}{u+1}\text{ is not a square}
                  \quad (u\ge2\text{ even},\ r\ge1).
\]
Otherwise \((u+1)y^2-uz^2=1\) with \(z=u^r\) even. Put \(\eta=\sqrt{u+1}+\sqrt u\). Multiplying \(y\sqrt{u+1}+z\sqrt u\) by any power of \(\eta^2\) preserves the integral form, its norm equation and the parity of \(z\), since the new second coefficient is \((2u+1)z\pm2(u+1)y\) for a single forward or backward step. Reduce the positive number into \([\eta^{-1},\eta)\). There \(z=(\alpha-\alpha^{-1})/(2\sqrt u)\) lies in \([-1,1)\). Even parity forces \(z=0\), impossible in the equation.

Divide both \(F_i,F_j\) by \(F_d\), making them coprime. The larger quotient cannot be square by the fact just proved. For the product to have prime kernel the smaller quotient must therefore be square, forcing \(j=d\). Only 97 can divide \(F_i\) among the three candidates, and then \(8\mid i\) and \(8\mid j\) since \(i/j\) is odd. The quotient \(F_i/F_j\) is 1 modulo 5 and cannot be 97 times a square. This proves the claim.

For bits \(i>j\ge1\) the remaining factor \(1+2^i+2^j\) in \(R(n)\) is coprime to \(F_iF_j\), giving the exclusion. If the second bit is zero, \(R(n)=4F_iF_{i-1}\) for \(i>1\), with the smaller case covered directly.

## Additional modular certificates and the outstanding gap

For three or four bits, [residues.cpp](residues.cpp) also rules out 89 and 97 for arbitrary bit positions. If the output is \(d\), the product \(R(n)\) must be \(d\) times a square modulo every odd prime power. At each period \(M\), the script uses odd primes \(p\le2,000,000\) with \(2^M\equiv1\bmod p\), including powers \(q=p^e\le5,000,000\) when the same congruence holds. The multiset of bit positions modulo \(M\) then determines \(R(n)\bmod q\). Keeping equal residues permits every possible configuration. A product vanishing modulo \(q\) is retained. Otherwise its valuation below \(e\) must have the parity of \(v_p(d)\), and its unit part must have the quadratic character of the unit part of \(d\). The code forms the product by accumulating valuations and characters of individual factors. It lifts every surviving multiset to the next period, sorting lifts within equal residue classes to remove permutations.

For 73, the only triples surviving at period 55,440 are \((2,2,-3)\) and \((3,-4,-4)\) modulo that period. The four-bit survivors are \((1,1,2,-3),(2,2,-4,-4),(3,-5,-5,-4)\). A finite congruence test faces a real obstruction. For example, formally substituting the rational values \(4,4,1/8\) for the three binary powers produces 73 times a rational square. They are valid residues for every odd modulus, although they are not three distinct positive integer powers with nonnegative exponents. Thus repeatedly increasing a fixed finite collection of odd moduli alone cannot exclude this pattern. The open test is to exploit actual ordering or sizes of the powers, and to handle unrestricted bit counts.

Replay with

~~~sh
python3 -B prefix.py
c++ -O3 -std=c++17 residues.cpp -o /tmp/bc428r2
/tmp/bc428r2 3
/tmp/bc428r2 4
~~~

Compare [prefix.log](prefix.log), [bits3.log](bits3.log) and [bits4.log](bits4.log). The global restriction and the first-omission result only require the first, short computation.

## References and supporting material

Cristian Cobeli, Alexandru Zaharescu, *A game with divisors and absolute differences of exponents* (2014), [arXiv:1411.1334](https://arxiv.org/abs/1411.1334).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)

[bits3.log](bits3.log) · [bits4.log](bits4.log) · [prefix.log](prefix.log) · [prefix.py](prefix.py) · [residues.cpp](residues.cpp)
