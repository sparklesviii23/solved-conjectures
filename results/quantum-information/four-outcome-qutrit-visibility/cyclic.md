# Exact four-outcome minimum for two independent cyclic amplitudes

This extends the [merged-flag theorem](four.md) from a one-parameter planar family to measurements with three independent ordinary columns. The equality case itself is planar. The universal lower bound is proved in the [angular argument](angular.md).

Let $U=\operatorname{diag}(1,\omega,\omega^2)$ with $\omega=e^{2\pi i/3}$. Write $v=(1,x,y)^T$, $0\le x,y\le 1$. Consider
$$
E_i=U^ivv^*U^{-i}/3\quad(i=0,1,2),\qquad E_f=\operatorname{diag}(0,1-x^2,1-y^2).
$$

**Theorem.** The minimum projective simulation visibility is exactly $V_*$ from the merged-flag theorem, approximately $0.83079597291900137315$. It is attained just when $\{x^2,y^2\}=\{b_*,0\}$.

This class has an intrinsic description. Suppose a qutrit POVM consists of three rank-one ordinary effects of equal trace and a fourth effect annihilating a unit vector $e$. Suppose also the three ordinary effects have equal expectation on $e$. They then have the form displayed above up to changes of basis and labels. Indeed the three column factors can be rephased to $(e+z_i)/\sqrt3$ with $z_i\perp e$. Completeness implies $\sum_i z_i=0$, and their norms coincide. The real parts of their pairwise inner products are therefore all equal. The imaginary parts in cyclic order are likewise equal by the zero sum. Thus the Gram matrix is circulant. Its constant Fourier mode vanishes, and the two other Fourier components of the $z_i$ are orthogonal. Their squared amplitudes $x^2,y^2$ cannot exceed one by positivity of the fourth effect.

## A sufficient test in three matrices

A triple of positive semidefinite qutrit matrices of trace one summing to identity lies in the convex hull of ordered orthonormal bases of projectors. For if all ranks are at least two, the direct sum of the spaces of traceless Hermitian perturbations supported on the three respective ranges has real dimension at least nine. Their sum lies in an eight-dimensional space, so some nonzero perturbation preserves every trace and the total. Both signs work for sufficiently small steps, ruling out extremality. If one effect has rank one, the other two are complementary trace-one matrices on its two-dimensional orthogonal complement. Diagonalizing them gives a mixture of two bases. This proves the assertion by finite-dimensional convexity.

Write $b=x^2,c=y^2$ and let $M=Vvv^*+A(1+b+c)I$, $A=(1-V)/3$. This is three times the desired noisy ordinary effect at label zero. A sufficient simulation criterion is the existence of a Hermitian $Y$, real symmetric $R,C$ and scalar $r$ with
$$
Y\succeq0,\quad q=\operatorname{tr}Y,\quad qI-2\Re Y\succeq0,\quad
R\succeq0,\quad \operatorname{diag}R=(r,r,r),
$$
$$
C=M-2\Re(U^*YU)-R\succeq0,\qquad q+2r\ge b+c .
$$

For sufficiency, use the following experiments and average each over the simultaneous shift of ordinary labels and conjugation by $U$. The contribution to $M$ is measured by rotating each ordinary effect back to label zero and summing.

* With probability $\operatorname{tr} C$, use one ordinary column at label zero and two flags. A spectral decomposition realizes $C$ in this convention.
* With probability $q$, use labels $1,2,f$ and the triple $(Y,\overline Y,qI-2\Re Y)/q$. The preceding trace-one observation realizes it. This contributes $2\Re(U^*YU)$.
* With probability $r$, use ordinary labels $0,1,2$ and the triple $(U^i R U^{-i}/(3r))_{i=0}^2$. This contributes $R$.
* Assign any unused probability to three flags. The probabilities sum to one since $\operatorname{tr}C+q+r=1+b+c-q-2r\le1$ before the unused probability is added. Zero-probability experiments are omitted.

The fourth effect follows automatically.

## A central neighborhood including the equality case

Exchange the two nonconstant coordinates if necessary, so $0\le y\le x\le1$. For $.71\le x\le .74$ and $0\le y\le .2$ put $V=V_*$, $K=1/10$, $L=7/10$ and
$$
q=b+c,\quad p=p_*+Lc,\quad w=A(1+q)+(V-K)c-p,\quad j=q-w-p.
$$
Use $R=0$ and let $n=(\sqrt w,\sqrt p,\sqrt j)^T$, $[n]_\times z=n\times z$. For the two choices of sign on the third entry of $n$, form
$$
Y(n)=\tfrac12(qI-nn^T+i\sqrt q[n]_\times).
$$
Each is positive semidefinite of trace $q$ because $\|n\|^2=q$ and the cross product acts as a scaled quarter-turn on its orthogonal plane. Also $qI-2\Re Y(n)=nn^T$. Mix the two choices with mean sign $\tau\sqrt c$, where $\tau$ is specified below. In the aligned pair contribution the first two diagonal entries are $q-w,q-p$, the third is $p+w$, and the three off-diagonals in order $12,13,23$ are
$$
\tfrac12(\sqrt{wp}+\sqrt{3qj}),\qquad
\tau\sqrt c\, l,\qquad \tau\sqrt c\, m,
$$
where $l=(\sqrt{wj}+\sqrt{3qp})/2$, $m=(\sqrt{pj}+\sqrt{3qw})/2$.

Put
$$
a=V+A(1+q)-q+w,\quad z=Vb+A(1+q)-q+p,\quad H=V\sqrt b-(\sqrt{wp}+\sqrt{3qj})/2.
$$
Choose $\tau=V(\sqrt b-H/a)/(m-lH/a)$ so that $V\sqrt b-\tau m=(V-\tau l)H/a$. With $J=V-\tau l$ the remaining matrix is
$$
C=\begin{pmatrix}
a&H&J\sqrt c\\
H&z&J\sqrt c\, H/a\\
J\sqrt c&J\sqrt c\, H/a&Kc
\end{pmatrix}.
$$
The Schur complement at $a$ is diagonal. The checker verifies throughout the central rectangle that $w,p,j,a,z,H,m-lH/a$ are positive, $\tau^2c<1$, $J^2<Ka$, and $\partial_c(az-H^2)>0$. The derivative uses $w'=A+V-K-L$, $p'=L$, $j'=1-A-V+K$ and
$$
H'=-\tfrac14\left(\frac{Lw+pw'}{\sqrt{pw}}+\frac{3(j+qj')}{\sqrt{3qj}}\right).
$$
At $c=0$ the merged-flag proof gives $\sqrt{az}\ge H$, with equality only at $b=b_*$. Therefore $C\succeq0$. For $c>0$ the strict comparisons persist as $V$ increases slightly at each fixed pair $(b,c)$, giving strict improvement. For $c=0$ use the equality characterization already proved.

## The rest of the square

Use $V=W=.83079597293>V_*$ and $A=(1-W)/3$. If $b+c\ge1.85$, put $q=2-b-c$, $r=1-q$. Choose $2Y$ diagonal with entries $M_{ii}-r$ and set $R=M-2Y$, $C=0$. Indeed $M_{ii}\le1$ and
$$
M_{ii}-r\ge W(1-q)+A(3-q)-(1-q)=2Aq\ge0.
$$
So $0\preceq2Y\preceq qI$, $\operatorname{tr}Y=q$ and $R\succeq (2.85A-.15)I\succ0$.

For the other regions interpolate in $x,y$. On an axis-parallel rectangle of widths $\Delta_x,\Delta_y$, check the matrix criterion at each vertex with the stronger requirement
$$
C\succeq (W+A)(\Delta_x^2+\Delta_y^2)I/4 .
$$
Mix vertex data by independent barycentric coordinates of the two axes. The mean vertex $M$ exceeds the desired $M$ by $W\operatorname{Cov}(v)+A\operatorname{tr}(\operatorname{Cov}(v)) I$. The trace of the covariance is at most $(\Delta_x^2+\Delta_y^2)/4$. Thus the strengthened $C$ comparison leaves a positive semidefinite residual, and the inequality $q+2r\ge b+c$ continues to hold because the mean vertex value of $b+c$ only increases. All other constraints are convex.

## Reproduction

Run `python3 -IS check_cyclic.py` from this folder. This uses the interval routines and root isolation from `check_family.py`. It checks 199 central cells and 206 interpolation rectangles. The file `cyclic.jsonl` contains 281 rows of candidate matrices obtained by numerical semidefinite optimization. The proof uses only their exact rational entries. Each row gives the vertex $x,y$ as fraction strings, then 13 integers scaled by $10^{-11}$. These encode the three diagonal entries of $Y$, the real and imaginary upper off-diagonals of $Y$ separately, the three upper off-diagonals of $R$ and $r$, all in lexicographic order. The checker uses leading principal minors for strict positive definiteness and directed interval arithmetic for terms involving $\sqrt3$. It constructs the covering recursively and requires every retained rectangle to pass at every vertex.
