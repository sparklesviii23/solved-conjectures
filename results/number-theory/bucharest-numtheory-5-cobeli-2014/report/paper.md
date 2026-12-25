# A closed arithmetic formula for the Farey-chain constant

**Pomirleanu Vlad-Andrei**

Bucharest report 536 · 25 December 2026 · Proposed proof

**Abstract.** A lattice count associated with neighboring Farey fractions eventually becomes constant. The proposed formula computes that constant using a fixed number of arithmetic operations, including powers and floors. The price is that the intermediate integers can be very large.

## Question and argument

[Cobeli and Zaharescu, after Remark 1.1](https://arxiv.org/abs/1411.1321) ask for a closed formula for the eventual constant \(C(r)\). For every integer \(r\ge1\) the expression below uses a **fixed number of additions, subtractions, multiplications, powers and floors**. It has no sum, product, search range or recursion of length depending on \(r\). Integer remainder and bitwise intersection are abbreviations eliminated in §4. The result uses large integers. No claim is made that the answer is polynomial or quasi-polynomial in \(r\).

## 1. A useful statistic

For \(Q\ge2,\ 0<a<Q\) let \(U(Q,a)\) indicate \(\gcd(a,Q)=1\), and set it to zero off this domain. Write \(A(Q,a)\) for the number of such units up to \(a\), and \(R(Q,a)\) for the number of strictly positive reduced fractions less than one of denominator \(\le Q\) and value \(\le a/Q\). At \(Q=0\) the counts can be set to zero.

Take \(t=8r\). For variables in \(\{0,\ldots,t-1\}\), consider the conditions
\[
 \begin{split}
 U(Q,a)=U(Q,b)=1,\qquad A(Q,b)=A(Q,a)+1,\\
          3\le R(Q,b)-R(Q,a)\le s\le r+1.                         \tag{1}
 \end{split}
\]
Then \(C(r)\) is \(1-r\) plus the number of quadruples \((Q,a,b,s)\) satisfying (1). Indeed the first line chooses successive unit numerators. The difference in the second line is their Farey gap length \(g\), and the number of \(s\) is \((r+2-g)_+\) for \(g\ge3\). The wraparound gap has length two. See [tiles.md](tiles.md) for a proof from the admissibility conditions, including stabilization, the endpoint norm count and the strict cutoff \(Q<8r\). The next steps eliminate even the finite counting operation in this description.

## 2. Fixed arithmetic notation

Put \(B=2^{t+5}\), \(H=B/2\), \(E_d=(B^{t^d}-1)/(B-1)\) for \(d=2,3,4\). A \(d\)-array is represented by one integer whose base \(B\) digit at position \(i_0+t i_1+\cdots+t^{d-1} i_{d-1}\) is the corresponding entry. Thus \(E_d\) represents the all-ones array. Use the fixed expressions
\[
 J_n(x)=\frac{x^n-1}{x-1},\qquad
 K_t(x)=\frac{x^t((t-1)x-t)+x}{(x-1)^2}.
\]
Define \([i_{a_1}\cdots i_{a_j}]_d\) for distinct indices by the product of **exactly \(d\le4\) factors** at \(x=B^{t^l}\), \(l=0,\ldots,d-1\), using \(K_t(x)\) if \(l\) is listed and \(J_t(x)\) otherwise. These encode the pointwise monomial, by the geometric series and its first derivative. For example
\[
            [i_1i_2]_4=J_t(B)K_t(B^t)K_t(B^{t^2})J_t(B^{t^3}).
\]
No entrywise multiplication of general arrays is presumed.

Use \(\&\) for binary intersection. For arrays with entries between 0 and \(H-1\) define
\[
 \mathcal G_d(X,Y)=\frac{(HE_d+X-Y)\ \&\ (HE_d)}H,\qquad
 \mathcal E_d(X,Y)=\mathcal G_d(X,Y)\ \&\ \mathcal G_d(Y,X).
\]
These are the entrywise tests \(\ge\) and \(=\), since the top bit of a field in \(HE_d+X-Y\) survives exactly for nonnegative differences. Intersection of tests enforces conjunction.

Use the following four conversions, where \(X\) for the last three is a two-dimensional array.
\[
 \begin{split}
 \mathcal P(X)&=X\bmod (B^{t^2}-1),\\
 \mathcal L(X)&=X J_t(B^{t^2}),\\
 \mathcal R(X)&=\left((X J_t(B^{t^2-t}))\ \&\
                ((B^t-1)J_t(B^{t^2}))\right)J_t(B^t),\\
 \mathcal T(X)&=\left((X J_{t^2}(B^{t^2-1}))\ \&\
                ((B-1)J_{t^2}(B^{t^2}))\right)J_{t^2}(B).
 \end{split}                                                     \tag{2}
\]
The first collapses the last one or two axes of a test by addition, since \(B^{t^2}\equiv1\) modulo the indicated modulus. The digit sums are at most \(t^2\). The other three make copies:
\[
  \mathcal L(X)_{i,j,k}=X_{i,j},\qquad
  \mathcal R(X)_{i,j,k}=X_{i,k},\qquad
  \mathcal T(X)_{i,j,k,l}=X_{k,l}.
\]
For \(\mathcal R\), a digit at \(i+tj\) moves to \(i+t(j-k)+t^2k\) as the multiplier chooses \(k\). The mask keeps precisely \(j=k\), since \(|j-k|<t\). The last factor fills the vacated coordinate. For \(\mathcal T\), a digit at \(v<t^2\) moves to \(v-w+t^2w\) for \(0\le w<t^2\), and the mask keeps precisely \(v=w\). Again the last factor fills the vacated coordinates. Before masking there are at most two contributions per digit since adjacent shifts are respectively \(t^2-t\) and \(t^2-1\) and each original array has length \(t^2\). All intermediate digit tests are valid since \(B\ge2t^4\) for \(t=8r\), and each original digit, rank or prefix count used here is at most \(t^2\).

## 3. Formula

In four variables \((Q,a,x,y)=(i_0,i_1,i_2,i_3)\) put
\[
 Q_4=[i_0]_4,\quad a_4=[i_1]_4,\quad x_4=[i_2]_4,\quad
 V=[i_1 i_2]_4,\quad W=[i_0 i_3]_4 .
\]
Then
\[
 \begin{split}
 U&=\mathcal P\left(\mathcal G_4(Q_4,a_4+E_4)\ \&\
       \mathcal G_4(Q_4,x_4+E_4)\ \&\ \mathcal E_4(V,W+E_4)\right),\\
 R&=\mathcal P\left(\mathcal T(U)\ \&\
       \mathcal G_4(Q_4,x_4)\ \&\ \mathcal G_4(V,W)\right),\\
 A&=\mathcal P\left(\mathcal R(U)\ \&\
                       \mathcal G_3([i_1]_3,[i_2]_3)\right).
 \end{split}
\]
The first formula tests \(a,x<Q,\ ax=1+Qy\). It has a unique pair of witnesses in the cube precisely for each positive unit \(a<Q\), by the unique inverse representative. The next formula uses \(x\) as a denominator and \(y\) as a numerator, with \(x\le Q,\ Qy\le ax\) and \(U(x,y)=1\). This proves the rank interpretation. The third counts units up to \(a\).

Finally put \(D=J_t(B^{t^3})\) and
\[
 \begin{split}
 L&=\mathcal L(R),\quad P=\mathcal R(R),\quad S=[i_3]_4,\\
 F&=\mathcal L(U)\ \&\ \mathcal R(U)\ \&\
   \mathcal E_3(\mathcal R(A),\mathcal L(A)+E_3)\ \&\
   \mathcal G_3(P,L+3E_3),\\
 Z&=(DF)\ \&\ \mathcal G_4((r+1)E_4,S)\ \&\ \mathcal G_4(S+DL,DP).
 \end{split}
\]
The four coordinates of \(Z\) now stand for \(Q,a,b,s\), and the entries are precisely the indicators in (1). The answer is
\[
                  \boxed{\displaystyle C(r)=1+(Z\bmod(B-1))-r.}    \tag{3}
\]
Reduction modulo \(B-1\) adds the indicator digits, whose sum is at most \(t^4<B-1\). This proves the identity.

## 4. Eliminating the two abbreviations

Use \(a\bmod b=a-b\lfloor a/b\rfloor\). For any use of \(a\ \&\ b\), take \(E=B^{2t^4}\), a power of two greater than both arguments. Put
\[
 \ell=E-1,\quad m=2^\ell,\quad M=2m,\quad X=M^{m+1},\quad
 Y=(1+X)^\ell+1,\quad u=M-1,
\]
\[
 J=\left\lfloor\frac{(1+XY)^b(1+Y)^{\ell-b}}{Y^a}\right\rfloor\bmod Y,\qquad
 z=(J^m\bmod(X^m-2))\bmod M.
\]
Then replace the intersection by
\[
               \left\lfloor\frac{z^E\bmod u^2}{u}\right\rfloor .
\]
This is the common-width variant of the [Shunia–Prunescu arithmetic mask](https://arxiv.org/abs/2610.13365) also used in [426](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/number-theory/bucharest-numtheory-16-prunescu-2024/report/paper.md). For completeness let \(f(T)\) be the coefficient of \(v^a\) in \((1+Tv)^b(1+v)^{\ell-b}\). Base \(Y\) extraction gives \(J=f(X)\), since the sum of coefficients at \(X\) is at most \((1+X)^\ell\). Modulo two the complementary bits of \(b,\ell-b\) give \(f(T)\equiv T^{a\,\&\,b}\) by the unique choice of binary digits of \(a\). Each squaring increases the modulus by a factor two, so \(f(T)^m\equiv T^{m(a\,\&\,b)}\pmod{2m}\).

Reduce by \(T^m=2\). The nonnegative coefficients have sum at most \(2^{\ell m+\ell}\le X/4\), using \(f(1)\le2^\ell\) and the degree bound \(\ell m\). The reduced value at \(X\) is therefore below \(X^m-2\). Since \(M\mid X\), its reduction modulo \(M\) gives \(z=2^{a\,\&\,b}<M\). Finally \(z^E=M^{a\,\&\,b}\equiv1+u(a\,\&\,b)\pmod{u^2}\), and this last representative lies below \(u^2\). This proves the replacement and closes the expression with only the five stated operations.

## Verification and scope

[closed.cpp](closed.cpp) directly evaluates (2)–(3) with GMP's binary intersection. [closed6.log](closed6.log) matches the first six published values. [check.py](check.py) independently verifies the auxiliary totient bound and all twenty published constants by enumerating Farey gaps, see [check.log](check.log).

~~~sh
c++ -std=c++17 -O3 -I/opt/homebrew/include -L/opt/homebrew/lib closed.cpp -lgmpxx -lgmp -o /tmp/bc_closed
/tmp/bc_closed 6
python3 -I check.py
~~~

The previous floor sum still involved input-dependent ranges. The new expression removes those ranges by taking ranks simultaneously. Before eliminating the mask it uses \(O(r^5)\)-bit integers. Fully expanding the five-operation version makes the integers far larger. The meaning of “closed formula” here permits floors and unrestricted integer powers. A more restrictive question about an eventual quasi-polynomial remains separate.

## Sources and evidence

[Original question](https://arxiv.org/abs/1411.1321) · [Problem statement](../problem.md) · [Earlier material](../README.md)

[check.log](check.log) · [check.py](check.py) · [closed.cpp](closed.cpp) · [closed6.log](closed6.log) · [tiles.md](tiles.md)
