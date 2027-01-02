# A sharp maximum determinant for balanced six-ray frames

**Theorem.** Suppose six unit qutrit vectors satisfy $\sum_{i=1}^6[u_i]=2I_3$, where $[u]=uu^*$. At least one three-element subfamily has Gram determinant at least $4/9$. This constant is best possible.

This is a geometry theorem for question 3. It need not give a basis meeting the Hesse cost target by itself. The [weighted moment bound](volume.md) applies without the equal-weight hypothesis.

## Proof

Write $x_{ij}=|u_i^*u_j|^2$ and
$$
B_{ijk}=(u_i^*u_j)(u_j^*u_k)(u_k^*u_i)=R_{ijk}+iT_{ijk}.
$$
For an unordered triple let $S_{ijk}=x_{ij}+x_{jk}+x_{ki}$. Its Gram determinant is $1-S_{ijk}+2R_{ijk}$. For a fixed pair $i,j$, the resolution gives
$$
\sum_{k\ne i}x_{ik}=1,\qquad \sum_{k\notin\{i,j\}} B_{ijk}=0 .
$$
Let $G$ be the full Gram matrix. Since $G/2$ is a rank-three projection, every triple $J$ and its complement $K$ obey $\det G_J=\det(2I-G_K)$. Indeed complete the three rows of the rescaled frame to a unitary of size six and use equality of absolute complementary minors. Also $S_J=S_K$ by summing the row identities on each side and cancelling the cross terms. Thus $R_J=-R_K$.

Suppose all determinants are below $4/9$. Then
$$
S_J>5/9+2|R_J| .
$$
For a fixed pair $i,j$ sum this inequality over its four completions, using $\sum_k S_{ijk}=2+2x_{ij}$ with $k$ restricted to the completions. It follows that
$$
x_{ij}>1/9+\sum_{k\notin\{i,j\}}|R_{ijk}|.
$$
The sum on the right is at least twice each term by the zero-sum identity. We also have $x_{ij}<1/3$. In fact, the ten complementary pairs of triples have common-side sums $S_J$ totaling $6$, since each edge occurs in four triples and the edges total three. The four triples containing the fixed pair belong to four different complementary pairs. The other six pairs contribute more than $6\cdot5/9$ to that total, so $2+2x_{ij}<6-6\cdot5/9$.

For any triangle let its edge values be $x,y,z$, and let $m=\min(x,y,z)$. Then
$$
\frac{|R|}{|B|}<\frac{m-1/9}{2 m^{3/2}}\le\frac1{\sqrt3}
$$
by monotonicity on $[1/9,1/3]$. In particular $T\ne0$ and the argument of $B$ differs from $(\pi/2)\operatorname{sign} T$ by less than $\pi/4$. Moreover
$$
\frac{\sqrt x}{9}<|T|<\frac{\sqrt x}3.
$$
The upper bound follows from $y,z<1/3$. For the lower bound write $h=m-1/9>0$. We have
$$
x(yz-1/81)\ge (1/9+h)h(2/9+h)>h^2/4>R^2.
$$
Since $\sum_{k\notin\{i,j\}}T_{ijk}=0$, the displayed strict bounds force exactly two positive and two negative terms for each ordered pair.

Write $t_{ijk}=\operatorname{sign}T_{ijk}$. For four distinct indices the complex number
$$
B_{ijk} B_{ikl}\overline{B_{ijl} B_{jkl}}
$$
is positive real by cancellation around the four faces. The four argument errors have total absolute value less than $\pi$, so the signed sum of the four approximations $(\pi/2)t$ must be a multiple of $2\pi$. Therefore the four signs have product $+1$.

Construct a real skew-symmetric matrix $C$ with zero diagonal by putting $C_{1j}=1$ for $j>1$ and $C_{ij}=-t_{1ij}$ for $i,j>1$, $i\ne j$. The signs are alternating under permutations, so this is skew-symmetric. The four-face relation gives
$$
C_{ij}C_{jk}C_{ki}=t_{ijk}
$$
for all distinct indices, including those containing index one. Summing this identity over $k$ shows that all distinct rows are orthogonal. Hence $CC^T=5 I_6$ and $\det C=5^3$, impossible because the determinant of an integral skew-symmetric matrix of even size is its integral Pfaffian squared. This proves the theorem.

## Attainment

Let $\omega=e^{2\pi i/3}$. For $j=0,1,2$ take
$$
(1,\sqrt2\,\omega^j,0)^T/\sqrt3,\qquad
(1,0,\sqrt2\,\omega^j)^T/\sqrt3 .
$$
Their projectors sum to $2 I_3$. A triple within one group is dependent. A triple using both groups has two members from one group and one from the other. The squared determinant is $(4/27)|1-\omega|^2=4/9$.
