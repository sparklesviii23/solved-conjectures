# The sharp determinant threshold for arbitrary costs on a qutrit triple

Let $u_1,u_2,u_3$ be unit qutrit vectors, $A_i\succeq0$ with $A_i u_i=0$, and $D=|\det(u_1,u_2,u_3)|^2$. No resolution, common price or spectral condition is required. Write $[x]=xx^*$.

Fix $.06895\le\alpha\le.06896$ and $V=1-3\alpha$. This includes the Hesse visibility and $.79313$. Put $Q=\alpha/2$ and $P=\sqrt{1-\alpha}$. Define $r_*$ as the unique root in $(.551,.552)$ of
$$
(3+r_*)Q+\left(P+\frac{\alpha}{V}\right)\sqrt{1-r_*^2}=1.
$$
The endpoint signs follow by substitution and squaring, and the left side is strictly decreasing there. The exact threshold is
$$
D_*=1-r_*^2 .
$$

| Visibility | $D_*$ |
|---|---:|
| $(1+4\cos(\pi/9))/6$ | $0.69605358739517\ldots$ |
| $0.79313$ | $0.69605594332778\ldots$ |

**Theorem.** If $D\ge D_*$, some orthonormal basis $e_j$ and labels $i(j)\in\{1,2,3\}$, allowing repeats, satisfy
$$
\sum_{j=1}^3 \left(e_j^* A_{i(j)} e_j-\alpha\operatorname{tr}A_{i(j)}\right)\le0.       \tag{1}
$$
This determinant threshold is sharp for a single triple, even allowing repeats. Thus every triple of a strictly separating frame at the Hesse visibility must have $D<D_*$. The sharp examples for the local test do not by themselves resolve the identity.

## Reducing to one pair

Write $r=\max_{i<j}|u_i^*u_j|$, $d=\sqrt{1-r^2}$. If $r^2\le4\alpha(1-\alpha)$ then the [three-angle test](angular-triples.md) with budgets $\alpha$ applies because $D_* > .695 > (1-\alpha)(1-2\alpha)^2$. Thus we can assume
$$
4\alpha(1-\alpha)<r^2\le1-D_* .
$$
Choose coordinates and phases so that $u_1,u_2$ attain the largest overlap, with
$$
u_1=\sqrt{(1+r)/2}\,x+\sqrt{(1-r)/2}\,y,\qquad
u_2=\sqrt{(1+r)/2}\,x-\sqrt{(1-r)/2}\,y
$$
for orthonormal $x,y$. Let $f$ be the perpendicular unit vector. Set
$$
t=1-|f^*u_3|^2=1-D/d^2,\qquad q=\frac{\alpha-t}{2-4t}.
$$
Then $0\le t\le\alpha$, since $D\ge D_*>(1-\alpha)(1-2\alpha)^2$ and $d^2<(1-2\alpha)^2$. We have $0\le q\le Q$.

## The basis mixture

Take $p=\sqrt{1-2q}$. With probability $1-u$, where
$$
u=\frac{2(\alpha-q)}{1-\alpha-2q}\in[0,1],
$$
use the following basis labelled $1,2,3$, with a uniform random sign $\eta$.
$$
(x+py)/\sqrt2+\eta\sqrt q\, f,\qquad
(x-py)/\sqrt2-\eta\sqrt q\, f,\qquad
\sqrt{2q}\,y-\eta p f .
$$
With probability $u$ use the same basis formula at $q=0$, giving the last column to label 1 or 2 with equal probabilities. This second experiment permits a larger squared error inside the plane when the complementary cost is concentrated in that plane.

For label 3, conditional on its occurrence, the mean projector is $2q[y]+(1-2q)[f]$. Its compression to $u_3^\perp$ is bounded above by $(2q+(1-4q)t)I=\alpha I$, using $[y]\preceq I-[f]$. Hence this label has nonpositive expected shifted loss.

For each of labels 1 and 2, the expected number of occurrences is $1+u/2$. Compress the sum of its projectors to its contact complement and take expectation. In the planar perpendicular and flag coordinates the matrix is diagonal by sign averaging. Its flag entry is
$$
(1-u)q+u/2=\alpha(1+u/2).
$$
Its planar entry is
$$
(1-u)\frac{1-q-qr-pd}{2}+u\frac{1-d}{2}
$$
by projection onto the planar perpendicular. To bound this by $\alpha(1+u/2)$, substitution and clearing the positive denominator of $u$ give the equivalent condition
$$
F(q,r)=V((3+r)q-1)+W(q)\sqrt{1-r^2}\ge0,
\qquad W(q)=V\sqrt{1-2q}+2(\alpha-q).                        \tag{2}
$$

## The scalar inequality

Since $t=(\alpha-2q)/(1-4q)$, define
$$
d_0(q)=\sqrt{\frac{D_*(1-4q)}{1-\alpha-2q}},\qquad
r_0(q)=\sqrt{1-d_0(q)^2}.
$$
Then $d\ge d_0$, so $r\le r_0$. Here $d_0$ decreases and $r_0$ increases, with $r_0(Q)=r_*$. At the other endpoint $d_0(0)^2=D_* /(1-\alpha)<.75$. Thus throughout the interval
$$
.5<r_0<.552,\qquad .83<d_0<.87,\qquad W>.832 .
$$
Also $r>.5$. On this range $F$ decreases in its second argument since $Vq-Wr/\sqrt{1-r^2}<0$. We have
$$
-d_0'=\frac{d_0(1-2\alpha)}{(1-4q)(1-\alpha-2q)}>.765,\quad
r_0'=-d_0d_0'/r_0<1.79 .
$$
For the second comparison use $.87^2\cdot.87/(.5\cdot.86^2)<1.79$. Therefore
$$
\frac{d}{dq}F(q,r_0(q))
=V(3+r_0+q r_0')-(V/p+2)d_0+W d_0'
<.794(3.552+.035\cdot1.79)-2.793\cdot.83-.832\cdot.765<0 .
$$
It follows that $F(q,r)\ge F(Q,r_*)=0$. This proves (2). All three mean shifted losses are nonpositive, proving (1).

## Sharpness

Keep the first two rays as above, put $u_3=f$, and let $r>r_*$ approach $r_*$. The determinant is $1-r^2$. Write $\Pi=[x]+[y]$ and take
$$
A_i=\Pi-[u_i]+b[f]\quad(i=1,2),\qquad A_3=c[y],
\qquad b=d/V-1+\delta,\quad c=(1+r-d/P)/2-b .
$$
Take $\delta>0$ sufficiently small depending on $r$. We may assume $.05<b<.054$, $.28<c<.30$, $.551<r<.552$, by the defining bounds on $r_*,\alpha$ and continuity. These are valid complementary costs.

First consider an assignment with all three labels. Let $X,Y$ be the sums of squared amplitudes on $x,y$ of the two columns labelled 1 and 2. Each lies in $[0,1]$. By Cauchy–Schwarz their total cost including the third column is at least
$$
2b+c+((1-r)/2-b)X+((1+r)/2-b-c)Y-d\sqrt{XY}.
$$
This convex expression has derivative zero in $Y$ and negative derivative in $X$ at $(1,P^2)$. It is therefore minimized there on the square. After subtracting $\alpha(2+2b+c)$ the minimum is
$$
1-(5+r)Q-Pd-\alpha b=-F(Q,r)/V-\alpha\delta .
$$
This is positive for sufficiently small $\delta$ by strict decrease of $F(Q,r)$ at and above $r_*$.

With only labels 1 and 2 and both present, the minimum unshifted cost is $\operatorname{tr}A_1+\lambda_{\min}(A_2-A_1)=1+b-d$, interchanging the labels if necessary. The shifted loss is $V\delta>0$.

For a pair of labels $i,3$ with $i\in\{1,2\}$, the spectrum of $A_i-A_3$ lies in $(-.12,.85)$. The flag eigenvalue is $b$, and the planar polynomial
$$
z^2-(1-c)z-c(1-r)/2
$$
is positive at both endpoints and negative at zero. Thus with one copy of $i$ and two of 3 the unshifted cost exceeds $c-.12>\alpha(1+b+2c)$. With two copies of $i$ and one of 3 the cost exceeds $1+b-.85>\alpha(2+2b+c)$. Finally a constant label has shifted loss $V\operatorname{tr} A_i>0$. These cases exhaust the assignments and prove sharpness.
