# Exact carry classification through a superlogarithmic span

For starts close to powers of two, the following theorem extends the [short-span test](modulus.md) to a range of order $(\log n)^2/\log\log n$. It determines every solution in that range by a small recurrence. It is a restriction on where solutions exist. The existence of a later solution is still unresolved.

All logarithms are binary. Use $D(x)=\sum i2^i e_i(x)$ on nonnegative integers. Write $N=2^m$, $H=N+c$, $n=H-s\ge2$, and suppose $m\ge5$, $s\ge m$. Set
$$
 L=\lfloor s/m\rfloor,\qquad t=(L+1)m-s-1\in[0,m-1],\qquad
 B=|c|+(L+2)m+4.
$$

**Theorem.** Assume
$$
 4(3B)^{L+1}<N. \tag{1}
$$
There is an exact word ending at $H$ if and only if $c=0$ or $c=-2$ and the following integer test succeeds. Put $g_0=3$, $g_{-2}=1$ and compute
$$
 a_L=1,\qquad
 a_{i-1}=(im-c-t)a_i+D(a_i)\quad(i=L,L-1,\ldots,1).
 \tag{2}
$$
The test is
$$
 a_0=g_c 2^t. \tag{3}
$$
There is at most one successful $t$ for each $m,L,c$. The successful word is unique at that start and endpoint, and is
$$
 q=2^s-d,\qquad d=2^{-t}\sum_{i=0}^L a_i N^i. \tag{4}
$$
For $L=1$ the test gives $(m-t)2^{m-t}=3N$ or $(m-t+2)2^{m-t}=N$ as in the two earlier families.

## 1. A shift that preserves the low odd digit

A representation requires $0<q<2^s$ odd. By the [complement identity](carries.md), putting $d=2^s-q$ gives $Hd=2^{s+1}-2+D(d)$. Let $x=2^t d$ and $C=c+t$. The shift formula $D(2^t d)=2^t(D(d)+td)$ gives
$$
 (N+C)x-D(x)+2^{t+1}=N^{L+1}. \tag{5}
$$
Crucially $\nu_2(x)=t<m$. The factor $2^t$ moves the right-hand power to a block boundary without treating any unknown carry as zero.

## 2. Balanced digits and borrows

Use successive centered remainders modulo $N$ to write $x=\sum_{i=0}^L a_i N^i$ with $-N/2\le a_i<N/2$ for $i<L$. We first show $a_L=1$. Indeed $D(x)\le (L+1)m x$ by the word length, so (5) gives
$$
 \frac{N-1}{N+B}\le \frac{x}{N^L}\le\frac{N}{N-B}.
$$
The lower digits contribute in absolute value less than $N/(2(N-1))$ to this ratio. Since (1) gives $B<N/16$ and $N\ge32$, the only possible integer $a_L$ is 1.

Extend the digit function to negative integers by $D_*(z)=2-D(-z-1)$ for $z<0$, and $D_*(z)=D(z)$ otherwise. Let $e_{-1}=0$ and $e_i=\mathbf1_{a_i-e_{i-1}<0}$. The usual nonnegative digits of $x$ are
$$
 u_i=a_i-e_{i-1}+Ne_i.
$$
Here $e_L=0$. For a negative input $y=a_i-e_{i-1}$, the $m$-bit word $N+y$ complements $-y-1$, giving $D(N+y)=(m-2)N+D_*(y)$. It follows by collecting the terms in $D(x)=\sum_i N^i[D(u_i)+im u_i]$ that
$$
 D(x)=\sum_{i=0}^L N^i\big[im a_i+D_*(a_i-e_{i-1})-2e_{i-1}\big].
$$
Put
$$
 F_i=(im-C)a_i+D_*(a_i-e_{i-1})-2e_{i-1}.
$$
The final two terms are $D_*(a_i)$ if $e_{i-1}=0$, and $-D_*(-a_i)$ otherwise. Thus $|F_i|\le B|a_i|$, including when $a_i=0$. Equation (5) now reads
$$
 2^{t+1}-F_0+\sum_{i=1}^L N^i(a_{i-1}-F_i)=0. \tag{6}
$$

## 3. Making the coefficients small before separating them

For $1\le i\le L$ the integer $a_{i-1}-F_i$ is congruent modulo $N$ to
$$
 W_i=\frac{F_0-2^{t+1}+\sum_{1\le k<i} N^k(F_k-a_{k-1})}{N^i}.
$$
Integrality follows from (6). The crude digit bounds $|a_k|\le N/2$ and $2^{t+1}\le N$ give
$$
 |W_i|\le \frac{(B+1)N}{2(N-1)}+1\le B+2.
$$
The centered digit $a_{i-1}$ has least absolute value in its class, so
$$
 |a_{i-1}|\le |F_i|+B+2\le B|a_i|+B+2.
$$
Starting at $a_L=1$ gives $|a_i|\le(3B)^{L-i}$. Also $a_0\equiv x\pmod N$ implies $\nu_2(a_0)=t$, so $2^{t+1}\le2|a_0|$.

By (1) every coefficient of (6), including $2^{t+1}-F_0$, is now strictly smaller than $N$ in absolute value. Reduce (6) modulo $N$, divide by $N$ and repeat. This proves
$$
 F_0=2^{t+1},\qquad a_{i-1}=F_i\quad(1\le i\le L). \tag{7}
$$
These are coefficients after the borrows have been included. They are different from the two raw terms in the long-cut obstruction.

## 4. The last condition and the signs

Write $a_0=2^t z$ with $z$ odd, of either sign. The identity $D_*(2^t z)=2^t(D_*(z)+tz)$ follows immediately for positive inputs and for negative inputs by complementing the low $t$ bits of $-2^t z-1$. Thus (7) gives
$$
 D_*(z)-cz=2. \tag{8}
$$
For odd positive $z$ this is possible only at $(c,z)=(0,3),(-2,1)$. For negative $z=-b$ it says $D(b)=cb$, possible only at $(c,b)=(0,1)$. For clarity, if $c\ge0$ and the highest set bit of a positive odd $b$ exceeds $c$, then
$$
 D(b)-cb\ge 2^{c+1}-\sum_{k<c}(c-k)2^k=c+2.
$$
When the highest bit is at most $c$, the expression is nonpositive, strictly negative for $c>0$ by the low bit. For $c=0$ the equations $D(b)=0,2$ give $b=1,3$ respectively. For negative $c$ direct positivity leaves only $b=1,c=-2$ for the target 2.

As $2^t\le(3B)^L<N/(12B)$, we have $m-t>2$. With $c=0$ or $-2$, every positive $a_i$ for $i\ge1$ forces $a_{i-1}>0$ by (7). Indeed the digit correction in $F_i$ is at least $-2a_i$ even if there is a borrow. Induction from $a_L=1$ excludes the negative possibility in (8). There are no borrows and (7) reduces exactly to (2) and (3).

Conversely compute (2) in either allowed case. The entries are positive and bounded by $B^{L-i}$ by induction using (1) to keep them below $N$. With (3), equation (7) holds, and (6) implies (5). Now $x=\sum_i a_i N^i$ has valuation $t$ and is below $2N^L<2^{s+t}$. Thus (4) gives an odd word of the required size satisfying the exact equation. All digits were forced, proving uniqueness.

Finally $D$ is nondecreasing since $D(x+1)-D(x)=2^{\nu_2(x+1)+1}-2$. With $m,L,c$ fixed, increasing $t$ strictly decreases $a_0$ in (2), whereas (3) strictly increases. With $t,L,c$ fixed, $a_0$ strictly increases with $m$. In particular both searches can be made by integer bisection.

## 5. Consequences for prescribed starts

Fix $0<\varepsilon<1/2$. For all sufficiently large $m$ suppose
$$
 |n-2^m|\le m^2,\qquad
 1\le s\le (1/2-\varepsilon)\frac{m^2}{\log_2 m}.
$$
Then every successful endpoint is $2^m$ or $2^m-2$. There are at most
$$
 1+2\left\lfloor(1/2-\varepsilon)\frac{m}{\log_2 m}\right\rfloor
$$
starts in the entire window admitting such a solution. All of them are determined by (2)–(4) and the all-ones case.

For $s\ge m$ we have $B=O(m^2)$ and $L\le(1/2-\varepsilon)m/\log_2 m$, so
$$
 \log_2\big(4(3B)^{L+1}\big)\le (1-2\varepsilon+o(1))m<m.
$$
The theorem applies, and each $L$ allows at most two starts. For $s<m$ the full sum bound gives $H+2\le 2^{s+1}\le N$. Since $n>N/2$ we have $s=m-1$ and $N-2=Hd-D(d)\ge(n+1)d$, forcing $d=1$, $H=N-2$ and $n=N-m-1$.

In particular for $n=2^m$ or any $2^m\le n\le 2^m+m^2$ the span, if finite, is at least $(1/2-o(1))m^2/\log_2 m$. In the whole window, for each fixed $L$ only $O_L(\log X)$ different bit parameters $m\le X$ can give a solution in that block range. Indeed (3) gives $t\le L\log_2(3B)=O_L(\log X)$ and each $t,c$ allows at most one $m$.

This argument tests the exact joined coefficients across an increasing number of blocks. Once (1) fails the proof no longer separates the coefficients of (6). In particular it supplies no upper bound for the first endpoint of a prescribed start.
