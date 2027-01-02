# A sublinear exponent for rational separation and repetitions

This note gives a restriction on long binary words in the recurrence for Erdős 261(ii). It applies both to a putative nonterminating path and to all the strict infinite continuations that exist even when a solution is known. It does not force the terminal pattern.

Write $T(x)=\{2x\}$ and
$$
 F(x)=\sum_{i\ge1}i b_i2^{-i}=\sum_{j\ge0}2^{-j}T^j x
$$
for $x=0.b_1 b_2\cdots$ in $[0,1)$, using terminating digits at dyadic points. The second equality follows by summing each binary digit's contributions. A strict integer orbit has nondyadic tails $x_k\in(0,1)$ with
$$
 x_{k+j}=T^j x_k,\qquad r_k=kx_k+F(x_k)\in\mathbb Z,\qquad 0<r_k<k+2.
$$
See [the positive continuation](contacts.md). All logarithms are binary.

**Theorem.** There is an absolute constant $C$ such that at every level of any such orbit and for every reduced rational $a/q\in[0,1]$,
$$
 \boxed{|x_k-a/q|\ge\frac{2^{-C q^{2/3}}}{q(k+q+2)}.} \tag{1}
$$
In the elementary [period bound](endpoints.md) the corresponding exponent can be linear in $q$. A consequence here is that two blocks of length $L$ at distance $p\ge1$, identical or bitwise complementary, must satisfy
$$
 L\le C p^{2/3}+2\log_2(k+p+L+2), \tag{2}
$$
where the first block begins at $k+1$. In particular two adjacent identical or complementary blocks in an exact representation with last index $H$ have length at most $(2+o(1))\log_2 H$ each.

## 1. From approximation to a modular orbit near a graph

First take $q>1$ odd. Assume no constant in (1) suffices. Then along a sequence of counterexamples there are integers $M$ with
$$
 M/q^{2/3}\longrightarrow\infty,\qquad
 |x_k-a/q|<2^{-10M}/[q(k+q+2)].
$$
Let $P$ be the order of 2 modulo $q$. We may take $P>2M$. Here is an elementary justification. If $z=a/q$ has repeated $P$-bit word with value $w$, then summing the repeated copies shows
$$
 qF(z)=\frac{q\sum_{i=1}^{P} i2^{P-i} b_i+Pa}{2^P-1}.
$$
The denominator is divisible by $q$, while the numerator is not since $1\le P<q$. Thus $qF(z)$ is at distance at least $1/(2^P-1)$ from an integer. If $P\le2M$, $x_k$ and $z$ agree through $5M+\lceil\log_2 q\rceil$ bits as $z$ is at distance at least $1/(q2^j)$ from any depth-$j$ dyadic boundary. For two inputs agreeing through $j$ bits,
$$
 |F(x)-F(y)|\le j|x-y|+2^{1-j}. \tag{3}
$$
Applying this to $q r_k$ gives a contradiction for large $M$. Here $M/q^{2/3}\to\infty$ ensures $\log q=o(M)$. Thus $q\to\infty$ and $2M<P<q$.

In the group $G=(\mathbb Z/q\mathbb Z)^2$ put
$$
 A_i=(a2^i,(k+i)a2^i),\qquad B_i=(2^i,i2^i).
$$
Use $\xi_i,\zeta_i\in[0,1)$ for the coordinates of $A_i$ divided by $q$, reduced modulo one. For $0\le i\le2M$, $x_{k+i}$ and $\xi_i$ are within $2^{-8M}/[q(k+q+2)]$ and agree through at least $6M$ bits by the same separation from dyadic boundaries. Thus
$$
 \|\zeta_i+F(\xi_i)\|_{\mathbb R/\mathbb Z}\le2^{-5M}. \tag{4}
$$
This is the input from arithmetic. It excludes a fixed open rectangle, for instance $0<\xi<1/16$, $1/4<\zeta<1/2$, because $F(\xi)\le6/16$ there. We will prove that the points at indices $i+j$, with $0\le i,j<M$, are equidistributed with their multiplicities, contradicting (4).

## 2. First coordinates and translated windows

Write $e_q(x)=\exp(2\pi i x/q)$. Uniformly over offsets $u\ge0$, the $M$ numbers $\xi_{u+1},\ldots,\xi_{u+M}$ tend to uniform distribution modulo one. To see this, for any fixed nonzero integer $b$ replace their mean character by the average of its first $J=\lceil\sqrt q\rceil$ forward translates. This changes the mean by at most $2J/M$. The translated mean is
$$
 \frac1{MJ}\sum_{i=1}^M\sum_{j=0}^{J-1}e_q(b a2^{u+i}2^j).
$$
By Cauchy–Schwarz in $i$ and character orthogonality the absolute value is at most $\sqrt{|b|q/(MJ)}$. Indeed $a2^{u+i}$ are distinct residues, while the multiplicities of $b2^j$ are at most $\gcd(b,q)\le|b|$. Both bounds tend to zero. Trigonometric approximation first gives uniform convergence for continuous observables, then for any fixed bounded Riemann-integrable observable by upper and lower continuous approximations. The same calculation with $J=M$ gives convergence of the averages over $i+j$ for harmonics in the first coordinate alone.

## 3. Additive relations propagate to binary tails

Let $A=\{A_i:0\le i<M\}$. All the first coordinates are distinct. Its additive energy $E(A)$ counts ordered quadruples of indices satisfying
$$
 A_{i_1}+A_{i_2}=A_{i_3}+A_{i_4}\quad\text{in }G. \tag{5}
$$
For such a quadruple put
$$
 d_j=\xi_{i_1+j}+\xi_{i_2+j}-\xi_{i_3+j}-\xi_{i_4+j}.
$$
For every $j$ we have $d_j\in\{-1,0,1\}$ by the first congruence and doubling. Also $|2d_j-d_{j+1}|\le2$ by taking the difference of the two sums of first bits. Thus $1,-1$ and $-1,1$ cannot occur consecutively. By (4), the second congruence and the series for $F$,
$$
 \left\|\sum_{j\ge1}2^{-j}d_j\right\|_{\mathbb R/\mathbb Z}\le4\cdot2^{-5M}.
$$
The omitted $j=0$ term is integral. If the sum is close to 1 or $-1$, all first $M$ terms $d_j$ must equal that same sign. If it is close to zero and the first nonzero term is at $l\le M$, the next term cannot have opposite sign, so the absolute value is at least $2^{-l-1}$, impossible. Therefore $d_1,\ldots,d_M$ are constant. Their mean tends uniformly to zero by Section 2, forcing that constant to be zero for sufficiently large $M$.

It follows that the vectors
$$
 V_i=(\xi_{i+j}-1/2)_{1\le j\le M}\in\mathbb R^M
$$
satisfy $V_{i_1}+V_{i_2}=V_{i_3}+V_{i_4}$ as an exact real identity for every (5). By Section 2, $\|V_i\|^2=(1/12+o(1))M$ uniformly. Taking an inner product with $V_{i_1}$ shows that at least one of the three other positions has index $l$ with
$$
 |\langle V_{i_1},V_l\rangle|\ge M/50. \tag{6}
$$

For each fixed $i$ there are only $O(q/M)$ choices of $l$ satisfying (6). Indeed approximate $x-1/2$ on $[0,1)$ in $L^1$ to within $1/1000$ by a fixed trigonometric polynomial of mean zero. One can first interpolate continuously across a small arc at 0, then apply trigonometric approximation and subtract the mean. Section 2 applies to the absolute error, so replacing $V_l$ in (6) by this polynomial evaluated along its window changes the inner product by less than $M/500$ uniformly for large $M$. Thus for some nonzero frequency $b$ in a fixed finite set and an absolute $c>0$,
$$
 \left|\sum_{j=1}^M (\xi_{i+j}-1/2)e_q(b a2^l2^j)\right|\ge cM.
$$
By orthogonality the sum of squares of this expression when the frequency $b a2^l$ is replaced by all residues is $q\|V_i\|^2\le qM/4$, since $2^j$ are distinct. Each frequency occurs for at most $|b|$ indices $l$. This proves the claimed bound.

Now choose $i_1$, its partner in (6), and any one further index. The last index is forced if it exists by distinct first coordinates. Consequently
$$
 E(A)\ll M(q/M)M=qM. \tag{7}
$$
The set $B=\{B_i:0\le i<M\}$ has the same energy because the map $(x,y)\mapsto(a x,akx+a y)$ is invertible on $G$.

## 4. Fourier cancellation from the energy bound

Fix integers $b,c$ with $c\ne0$. Let
$$
 J=\begin{pmatrix} b&c\\ c&0\end{pmatrix}.
$$
The character at $(\xi_{i+j},\zeta_{i+j})$ of frequency $(b,c)$ is $e_q(A_i\cdot J B_j)$. Put $T_M=M^{-2}\sum_{i,j<M} e_q(A_i\cdot J B_j)$, taking both indices from 0. For $w\in G$ define $f(w)=\sum_{a'\in A}e_q(a'\cdot w)$, and let $r_B(d)$ count ordered pairs with difference $d$ in $B$. Two applications of Cauchy–Schwarz give
$$
 |T_M|^2\le M^{-3}\sum_{d\in G}r_B(d) f(Jd),\qquad
 |T_M|^4\le M^{-4}\sum_{d\in G}r_B(d)|f(Jd)|^2.
$$
The first sum is real and nonnegative by its derivation from squares. Another Cauchy–Schwarz inequality and orthogonality give
$$
 |T_M|^4\le M^{-4} E(B)^{1/2}
 \left(\sum_{d\in G}|f(Jd)|^4\right)^{1/2}
 \le |c| q E(A)/M^4\ll_c q^2/M^3.
$$
Indeed $J$ has fibers of size at most $|c|^2$ by solving its second and then its first coordinate equation, and $\sum_{w\in G}|f(w)|^4=q^2 E(A)$. This tends to zero by the choice of $M$. Together with Section 2 all nonconstant fixed harmonics tend to zero, so the averages of every continuous function on the two-dimensional torus tend to its integral. A nonnegative continuous function supported in the missing rectangle of Section 1 with positive integral is a contradiction.

This proves (1) for odd $q>1$. For $q=2^v d$ with $d>1$ odd, multiply by $2^v$ and apply the result at $k+v$ to the fractional part of $a/d$. If the two numbers cross an integer their distance before scaling was already at least $1/q$. Otherwise $v+d\le q$ gives (1). When $d=1$, the dyadic separation estimate in [Section 5 of the elementary proof](endpoints.md) suffices after increasing $C$.

## 5. Repeated and complemented blocks

If $x_k$ and $x_{k+p}$ agree for $L$ initial bits, (3) and the tail identity give
$$
 |p x_k-(r_{k+p}-r_k)|\le(k+p+L+2)2^{-L}.
$$
For a complementary match replace $x_{k+p}$ by $1-x_{k+p}$ and $r_{k+p}$ by $k+p+2-r_{k+p}$. If the integer in parentheses is outside $[0,p]$ the upper bound exceeds 1 and (2) follows immediately. Otherwise apply (1) to that integer divided by $p$ and reduce the fraction. This proves (2). In an exact finite word one may skip its final term at equality and continue strictly forever. This changes at most the last matched bit, so the same bound holds with an additional 1 on the right. Putting $p=L$ gives the asserted adjacent-block estimate.

The proof gives no upper bound for the waiting time for a terminal digit pattern. High-complexity paths with no hit are still not excluded.
