# A closed arithmetic formula for the Farey-chain constant

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-numtheory-5-cobeli-2014/report) · Proposed proof

## Abstract

For each $r\geq1$ the eventual constant $C(r)$ in the Farey-chain counting problem is expressed with a fixed number of additions, subtractions, multiplications, powers and floors. The reduction bounds the relevant Farey orders by $Q<8r$. A finite statistic on marked fractions is then encoded by integer arithmetic. The number of operations is independent of $r$, while the sizes of their operands can grow rapidly.

## Introduction

### The problem

A lattice count associated with neighboring Farey fractions eventually becomes constant. The proposed formula computes that constant using a fixed number of arithmetic operations, including powers and floors. The price is that the intermediate integers can be very large.

### Method

Mark the fractions of exact denominator $Q$ in one period of the Farey sequence. The intervening gaps encode the statistic that survives stabilization. The cutoff on $Q$ makes the statistic finite, and the arithmetic encoding removes the variable number of summands.

## Statement of the problem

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

## The exact finite statistic for the Farey constant

This paper gives the reduction underlying [the arithmetic expression](paper.md). This is a self-contained version of the top-vertex argument from the earlier NUMTHEORY-5 archive, with a shorter cutoff proof avoiding any large finite enumeration.

For \(Q\ge2\) take the Farey sequence of order \(Q\) periodically on the real line with period one, identifying the two copies of \(0\bmod1\). Mark its terms of exact denominator \(Q\). A gap length \(g\) is the distance **in sequence indices** to the next mark, so that \(g-1\) reduced fractions intervene. Count one period. The argument proves
\[
             C(r)=1-r+\sum_{2\le Q<8r}
                              \sum_{\text{gaps }g\ge3}(r+2-g)_+ .       \tag{1}
\]
The right side is a convenient interpretation of the expression and an efficient alternative for numerical evaluation.

### Cutting off the levels

The wraparound gap through 0 has length two. An ordinary gap is between \(a/Q\) and \(a'/Q\) for successive unit numerators \(a<a'\). Put \(k=a'-a\). A gap of length two has middle denominator \(d\) coprime to \(Q\) and dividing \(2Q\), by the determinant-one identities for consecutive Farey fractions. Thus \(d=1\) or 2. There is one extra such gap through \(1/2\) precisely for odd \(Q\), since then the neighbors have numerators \((Q\pm1)/2\) at denominator \(Q\).

Consider a gap with \(g\ge3\), and let \(u/v\) be an intervening fraction of minimum denominator. Write \(n_j\) for the number of intervening fractions with denominator at most \(Q/j\), \(J=\lfloor Q/v\rfloor\), \(\Phi(j)=\sum_{d=1}^j\varphi(d)\). Thus \(n_1=g-1\). It follows that
\[
      \sum_{j=1}^J n_j=\frac{k(Q+1)-2}{2},\qquad
      n_j-1\le(n_1-1)/\Phi(j)\quad(1\le j\le J).
\]
Indeed the triangle with vertices \(0,(Q,a),(Q,a')\) has \(k(Q-1)/2\) interior lattice points by Pick's theorem. Add the \(k-1\) points of the open vertical side. Every resulting point is a positive multiple of a unique primitive interior point, and the number of multiples for a point of first coordinate \(q\) is \(\lfloor Q/q\rfloor\). For the second assertion, consecutive intervening fractions in order \(\lfloor Q/j\rfloor\) have unimodular vectors. Each positive coprime linear combination whose coefficients sum to at most \(j\) gives a new reduced fraction strictly between them in order \(Q\). There are \(\Phi(j)-1\) of these per pair, giving the inequality.

The argument requires just \(\sigma=\sum_{j\ge2}1/\Phi(j)<5/3\). The first 29 terms, \(j=2,\ldots,30\), sum to less than \(1.461\), by direct addition (see [check.py](check.py)). Also \(2\Phi(j)-1\) counts coprime pairs in \([1,j]^2\) and is at least \(j^2(1-\sum_{i\ge2}i^{-2})>j^2/3\) by excluding all common divisors. The remaining tail is below \(6/30\).

If \(k\ge2\), use \(J\le Q/2\). If \(k=1,\ v\ge6\), use \(J\le Q/6\). In both cases
\[
       (1+\sigma)(n_1-1)\ \ge\ \frac{k(Q+1)-2}{2}-J
                                         \ \ge\ Q/3-1/2,
\]
so \(n_1>Q/8\). In the remaining case \(k=1\) the argument cannots have \(v=2\), as that gives a length-two gap. Thus \(3\le v\le5\). Set \(m=\max(uQ-av,a'v-uQ)\ge\lceil v/2\rceil\). On the corresponding side choose points \((q,b)\) solving \(vb-uq=\pm1\), with the sign pointing to that side. They belong to the gap for \(Q/m<q<Q\) and are primitive. Their first coordinates form one class modulo \(v\), giving at least \(Q(1-1/m)/v-1\) such points. Including \(u/v\) gives \(n_1\ge Q(1-1/m)/v\ge Q/8\). Equality in this last lower bound can only matter at \(v=4\), where \(Q\) is odd since \(k=1\), so an integral \(n_1\) exceeds \(Q/8\). Hence for **every** contributing gap, \(Q<8(g-1)\le8r\).

### Admissible chains and their top vertices

Use [Cobeli and Zaharescu's definition](https://arxiv.org/abs/1411.1321) of admissible chains of positive integers. A chain \(\mathbf k=(k_1,\ldots,k_r)\) corresponds to the tile in
\[
 \mathcal T=\{0<x,y\le1,\ x+y>1\},\qquad q_0=x,\ q_1=y,\quad
 q_{i+1}=k_i q_i-q_{i-1}
\]
where \(q_{i+1}\le1,\ q_i+q_{i+1}>1\) at each step. These force positivity and the rule \(k_i=\lfloor(1+q_{i-1})/q_i\rfloor\). A chain from coprime adjacent integers at some order gives a point in the tile by scaling. Conversely any nonempty tile has interior as shown below. In an open square inside it choose coordinates \(a/Q,b/Q\) with \(a,b\) distinct large primes in the respective scaled intervals, possible by the prime number theorem for \(Q\) sufficiently large. Adjacent gcds propagate by the recurrence. Thus nonempty tiles count exactly the desired chains.

For \(z=(x,y)\), put \(L_z(\alpha,\beta)=\alpha y-\beta x\). Start with \(P_0=(0,-1),\ P_1=(1,0)\), and let \(P_{i+1}=k_iP_i-P_{i-1}\), so \(q_i=L_z(P_i)\). These vectors have determinant one in consecutive pairs, are primitive and turn counterclockwise in the open half-plane \(L_z>0\). There is no other primitive vector with \(0<L_z\le1\) between any consecutive two. In their unimodular basis an intermediate vector has two strictly positive integer coefficients and \(q_i+q_{i+1}>1\). Hence the chain lists the first \(r+2\) such strip vectors starting at \(P_0\).

All tight weak inequalities at a tile point have form \(L_z(P)=1\) with \(P=P_i\), and for \(i\ge1\) its first coordinate is positive by the angular order. A movement in direction \((-\epsilon,-1)\) with small \(\epsilon>0\) reduces them all, including \(L_z(P_0)\), and preserves the strict ones for sufficiently small displacement. This proves interior exists. Each tile is convex, and its closure is given by the weak forms of its inequalities. All its edges are on lines \(L_z(P)=1\) for primitive \(P\), using \(P_i+P_{i+1}\) for the adjacent-sum constraints. The ambient conditions \(x,y>0\) follow already from \(x+y>1,\ x,y\le1\).

Assign each tile to the vertex of its closure with largest \(y\), breaking ties by largest \(x\). The intersection of two distinct supporting lines as above is rational. Write it as \(z=(a/Q,b/Q)\) with common gcd one. The equation \(\alpha b-\beta a=Q\) shows \(\gcd(a,b)=1\). Call \(Q\) the level.

### Local count at a vertex

For \(Q\ge2\) and \(z\in\mathcal T\), the pair \(a,b\) is a consecutive denominator pair in order \(Q\), occurring once per period. Indeed the consecutive numerator pair is fixed by determinant one modulo \(a,b\) and adjacency follows from \(a+b>Q\). Conversely every consecutive pair has these properties. The successive denominators are exactly \(Q_i=Qq_i\) by the Farey recurrence. In the strip description the vectors reaching \(L_z=1\) thus correspond to marked positions. Write
\[
                         c=\#\{2\le i\le r+1: Q_i=Q\}.
\]
The number of tiles assigned to \(z\) is \((c-1)_+\) in the interior, \(c\) on the right or top edge, and zero on \(x+y=1\).

Here are details justifying the local rule. Near \(z\), with movement in direction of angle \(\psi\), a strip vector at angle \(\phi\) and \(L_z=1\) is removed exactly when \(\sin(\psi-\phi)>0\). All others have stable membership within any fixed closed angular sector strictly below \(\arg z\), starting at \(P_0\), since the relevant lattice points are bounded there. Take a sector containing the first \(2r+6\) points and with endpoint avoiding strip vectors. Such sectors exist by the infinite Farey recurrence. Marked positions are never adjacent for \(Q\ge2\), so there are always enough remaining points to form the window of \(r+2\) vectors. The starting \(P_0,P_1\) remain on the allowed directions. On the hypotenuse include the extra strip vector \(P_0+P_1\) between them at the boundary, which drops out on entering \(\mathcal T\). Thereafter the same unimodular description applies, beginning with \(P_1\) and the next strip vector.

For \(\pi\le\psi<2\pi\), the marked vectors of index at least two, with strictly increasing angles \(0<\phi_i<\arg z<\pi/2\), remain exactly for \(\phi_i\le\psi-\pi\). As one moves through the lower semicircle the window therefore takes \(c+1\) values, successively keeping the first \(0,1,\ldots,c\) marks of that index range. Marks beyond the original window do not give further changes once all \(c\) have been retained. Distinct windows give distinct chains by the vector recurrence. Each tile has a single convex cone of local directions. It is assigned to \(z\) just when the closed cone has neither an upward direction nor a horizontal rightward direction.

At an interior point the initial window extends into upward directions on the left and the final one extends to the right, leaving \((c-1)_+\). At \(x=1\) the allowed angle interval is \([\pi/2,3\pi/2]\), which keeps all changes but eliminates the rightward extension, giving \(c\). At \(y=1\) the leftward direction is allowed for assignment, and the last window extends horizontally to the right, also giving \(c\). On the hypotenuse the only allowed downward directions point to the right and retain all marked vectors of angle \(>0\). The same window extends upward on the right. Thus none is assigned there. This includes \(c=0\) with no changes of window.

Level one has two tiles assigned to \((1,1)\). Weak inequalities there force \(k_i=2\) until the last index, since a 1 would give the next \(q=0\), followed by \(-1\) if another step remained. Either 1 or 2 works at the final index. For these two choices use \((x,y)=(1-(r+1/2)\epsilon,1-(r-1/2)\epsilon)\) and \((1-(r+3/2)\epsilon,1-(r+1/2)\epsilon)\), respectively. No tile is assigned to \((1,0)\) by positivity or to \((0,1)\) since the latter has just the chain \((1,2,\ldots,2)\) nearby, extending to its right.

### Summing and subtracting the linear term

For a starting position \(i\) of the period let \(c_i\) count marks in \([i+2,i+r+1]\). The sum of \((c_i-1)_+\) counts consecutive marked pairs inside these windows. A gap \(g\) gives \((r-g)_+\) starts. The right edge adds one if \(g\le r+1\), and the top edge adds one if \(g\le r\), because the initial mark is respectively at \(i\) or \(i+1\). These counting identities also hold in the periodic lift when a window wraps more than once. Thus the total assigned at level \(Q\ge2\) is
\[
             \sum_{\text{gaps}}(r+2-g)_+.
\]
Write \(S\) for the double sum in (1). In addition to \(S\) and the two level-one tiles, each level \(Q\ge2\) contributes \(r\) tiles from the gap across zero and odd levels \(Q\ge3\) contribute another \(r\) from the gap across \(1/2\).

To impose the norm cutoff, take \(Q\) sufficiently large depending on \(r\), for instance \(Q>16(r+2)\). The gaps of length two are now isolated from all other short gaps, by §1 and by the denominator patterns below. With \(d=1\) or \(2\) their neighboring denominator sequence has the form
\[
       \ldots,Q-2d,Q-d,Q,d,Q,Q-d,Q-2d,\ldots
\]
for at least \(r+2\) terms to either side. Indeed the middle fraction has denominator \(d\), its immediate neighbors denominator \(Q\), and iteration of the Farey rule gives the arithmetic progression while those large denominators exceed \(2Q/3\). On the right edge the local window retaining both \(Q\)'s gives one chain with norm \(2Q/d\). For \(r\ge2\) the top-edge window and the \(r-2\) interior windows keep the left \(Q\) and delete the right \(Q\), by the local count. In the strip sequence the deleted vector is simply skipped. The denominator after \(d\) is now \(Q-d\), so the central valence is \(2Q/d-1\). Every other valence is 1 or 2. Thus there are \(r-1\) chains of this latter norm per such gap, also valid when \(r=1\).

For all large integers \(n\), all the finitely many low levels have their tiles included. Consequently the zero gaps contribute
\[
  \lfloor n/2\rfloor-1+(r-1)(\lfloor(n+1)/2\rfloor-1)
\]
and the half gaps contribute
\[
  \lfloor(n+1)/2\rfloor-1+(r-1)(\lfloor(n+2)/2\rfloor-1).
\]
In each formula one may count the low levels using the large-level rule because it includes all \(r\) chains there for sufficiently large \(n\). Adding \(2+S\) gives \(rn+1-r+S\) for either parity. This proves stabilization and (1).

## References and supporting material

Cristian Cobeli, Alexandru Zaharescu, *On the geometry behind a recurrent relation* (2014), [arXiv:1411.1321](https://arxiv.org/abs/1411.1321).

[Problem statement](../problem.md) · [Earlier material](../README.md)

[check.log](check.log) · [check.py](check.py) · [closed.cpp](closed.cpp) · [closed6.log](closed6.log) · [tiles.md](tiles.md)
