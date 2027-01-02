# A sharp polar score for balanced six-contact frames

For unit qutrit vectors $u_i$ with $\sum_{i=1}^6[u_i]=2I$, some triple with Gram matrix $G$ satisfies
$$
(\operatorname{tr}\sqrt G)^2\ge T=7.98481705003444075637\ldots .
$$
Here $T$ is the unique root in $(7.9848,7.9849)$ of
$$
\left((T-3)^2/4-3+5/9\right)^2=16T/9 .
$$
Existence and uniqueness follow by endpoint substitution and positive derivative of the difference. The bound is best possible, and only the two trines of [max-volume.md](max-volume.md) attain it, up to unitary transformations, vector phases and permutations.

For context, assigning the polar basis of the selected triple to its matched contacts gives a sum of squared amplitudes at least $T/3$, by Cauchy–Schwarz on the diagonal of $\sqrt G$. Thus a basis suffices for the Hesse cost test when $A_i=I-[u_i]$, even with visibility $(T-3)/6=0.83080284167\ldots$. The sharpness claim concerns the stated trace of the square root, without optimizing over basis assignments. General complementary costs remain outside this result.

## From the polar score to angle bounds

Use $x_{ij},S,R,T_{ijk},B_{ijk}$ from the [balanced sign argument](balanced-volume.md), writing $T$ without indices for the root. Put $D=\det G$, $w=(\operatorname{tr}\sqrt G)^2$, $B=(T-3)^2/4-3$. The eigenvalues of $G$ sum to three and their pairwise products sum to $3-S$. Squaring the sum of their pairwise geometric means gives
$$
(w-3)^2/4=3-S+2\sqrt{w D}.
$$
Suppose every triple has $w\le T$. For each triple it follows that
$$
D\le (B+S)^2/(4T).
$$
Indeed, the difference $(v-3)^2/4-3+S-2\sqrt{vD}$ is convex on $[3,\infty)$, nonpositive at 3 and vanishes at $w$. When $w=3$, $D=0$ directly.

As before complementary triples have identical $S$ and opposite $R$. Therefore
$$
1-S+2|R|\le (B+S)^2/(4T).
$$
Since the right side is increasing and equals $4/9$ at $5/9$, we have $S\ge5/9$. The ten complementary pairs have total $S$ equal to six, hence each $S\le1$. On this range
$$
\frac{(B+S)^2}{4T}=\frac49+(S-5/9)\frac{2B+S+5/9}{4T}
\le \frac49+\frac14(S-5/9).
$$
The final coefficient bound is immediate from the isolating interval. Thus
$$
2|R|\le\tfrac54(S-5/9).
$$
Summing on a fixed edge as in [balanced-volume.md](balanced-volume.md) and using the other six complementary pairs gives
$$
\tfrac19\le x_{ij}\le\tfrac13,\qquad
|R|\le\tfrac58(m-1/9)
$$
where $m$ is the least edge value of the triangle.

## The four-face test

For $x,y,z$ the three edge values of a triangle,
$$
\frac{|R|}{|B_{ijk}|}\le
\frac{5(m-1/9)}{8m^{3/2}}\le\frac{5}{4\sqrt3}<1 .
$$
The function in the middle increases on $[1/9,1/3]$. Also
$$
\frac{\sqrt x}{9}\le |T_{ijk}|\le\frac{\sqrt x}{3}.
$$
For the lower bound write $h=m-1/9$. The estimate
$$
x(yz-1/81)\ge (1/9+h)h(2/9+h)\ge 25h^2/64\ge R^2
$$
uses a quadratic with negative discriminant after factoring $h$ in the second inequality. That inequality is strict for $h>0$. Thus equality in the lower bound forces $y=z=1/9$ and $R=0$. Equality in the upper bound forces $y=z=1/3$ and $R=0$.

Each argument of $B_{ijk}$ differs from $(\pi/2)\operatorname{sign} T_{ijk}$ by at most $\phi=\arcsin(5/(4\sqrt3))$. On any four vertices the sum of the six edge values is one plus the edge value on the remaining two vertices, by counting row sums. It is at most $4/3$, so some edge has value at most $2/9$. Both triangles containing that edge within the four vertices have argument errors at most $\psi=\arcsin(15/(16\sqrt2))$, by substitution of $m=2/9$ in the increasing bound. Since $\sin^2\phi+\sin^2\psi<1$, their four total absolute errors are at most $2\phi+2\psi<\pi$.

The four-face sign identity and Pfaffian contradiction of [balanced-volume.md](balanced-volume.md) now show that some edge has unequal sign counts among its four triangles. Their signed imaginary parts sum to zero. The two magnitude bounds force one term at the upper endpoint and three terms at the lower endpoint. Hence for that edge $ij$ and its exceptional third vertex $k$, we have $x_{ik}=x_{jk}=1/3$ and $x_{il}=x_{jl}=1/9$ for all other $l$. The row sum forces $x_{ij}=1/3$. Thus $S_{ijk}=1$ with $R_{ijk}=0$, and the other nine complementary pairs have $S=5/9$, forcing $R=0$ there too. All determinants are at most $4/9$.

By the [maximum determinant equality proof](max-volume.md), this forces the two trines. They attain $w=T$ on each mixed triple by the eigenvalue formula, since $S=5/9$ and $D=4/9$ and the convex equation is negative at 3. The two remaining triples are dependent and have $w\le6$ by Cauchy–Schwarz. This proves both the bound and the characterization.
