# Gear 1 on isotropic Hesse

**DROP.** The sum-and-difference Horn LP has exact visibility ceiling $\sqrt3/4=0.433012701892219\ldots$. Adding the three individual cost spectra and a shared center spectrum raises the ceiling to $\sqrt3/4+(1-\cos(2\pi/9))/6=0.472005294705723\ldots$. Both ceilings are attained among the 84 distinct triples.

## Linear programs

Let $P_i$ be the Hesse ray projectors. The costs are $A_i=(I-P_i)/2$, with unit traces, and $T_i=(I/3-P_i)/2$. Relabel a selected triple by $1,2,3$. For the traceless center $X$, write $M_i=X-T_i$, $S=\sum_i T_i$, $D_{ij}=T_i-T_j$, $B_{ij}=M_i+M_j$, and $U=\sum_i M_i$. Each unknown matrix label has a variable ordered, traceless spectral triple. Negation reverses and negates the spectrum, and multiplication by three scales it.

The basic LP imposes all dimension-three Horn inequalities for $M_j+(-M_i)=D_{ij}$, $M_i+M_j=B_{ij}$, $B_{ij}+M_k=U$, and $U+S=3X$, for each pair $i<j$ and its remaining index $k$. The strengthened LP also imposes all Horn inequalities for $M_i+T_i=X$ for $i=1,2,3$. With eigenvalues $\alpha,\beta,\gamma$ in decreasing order for the summands and result, the full list consists of trace equality, $\gamma_{i+j-1}\le\alpha_i+\beta_j$ for $i+j\le4$, and $\gamma_{i+j-3}\ge\alpha_i+\beta_j$ for $i+j\ge4$, with $1\le i,j\le3$. The same variable spectrum is used every time a label occurs. The minimum of $F=\sum_i\lambda_1(M_i)$ bounds $3L(q)$ from below for the uniform weight $q$ on the selected triple. The objective is already in visibility units since the costs have unit trace.

## Hesse spectra

Put $d=\sqrt3/4$. Each $T_i$ has spectrum $(1/6,1/6,-1/3)$, and each $D_{ij}$ has spectrum $(d,0,-d)$ by the common squared overlap $1/4$. The rays can be written as the cyclic coordinate shifts of $(0,1,-\omega^k)/\sqrt2$, with $\omega=e^{2\pi i/3}$ and $k=0,1,2$. Every off-diagonal inner product is minus a cube root of unity divided by two. The real part of the product around a triangle is thus $-1/8$ or $1/16$. Its Gram determinant is $0$ or $3/8$ respectively. The frame operator is $3I$, so Cauchy–Binet gives 72 independent triples and 12 dependent triples.

Write $\sigma=(\sigma_1,\sigma_2,\sigma_3)$ for the ordered spectrum of $S$. If $G$ is the triple Gram matrix, $\sigma$ consists of the eigenvalues of $(I-G)/2$. For the dependent triples $\sigma=(1/2,-1/4,-1/4)$. For the independent triples the characteristic polynomial of $(I-G)/2$ is $t^3-3t/16+1/64$, giving

$$
\sigma=\tfrac12\bigl(\cos(2\pi/9),\cos(4\pi/9),\cos(8\pi/9)\bigr).
$$

## Exact certificates

**Dual bounds.** Write $x_i=\lambda_1(M_i)$ and $y_i=\lambda_2(M_i)$. The six ordered top Weyl inequalities for the differences are $d\le x_j+x_i+y_i$. Summing gives $3d\le 2F+\sum_i y_i\le3F$. In the strengthened LP, lower Weyl for $M_i+T_i=X$ gives $y_i+1/6\le\lambda_1(X)$. Top Weyl for $U+S=3X$ and the sum defining $U$ gives $3\lambda_1(X)\le F+\sigma_1$. Combining yields $F\ge d+(1/2-\sigma_1)/3$.

**Basic primal.** Put $w=d/3$ and assign $M_i=wI-dP_i'$ with $P_i'$ three mutually orthogonal rank-one projections. The differences have the prescribed spectra, $U=0$, and $X=S/3$ satisfies the remaining sum relation. The objective is $d$.

**Strengthened primal for dependent triples.** Assign spectrum $m=(w,w,-2w)$ to each $M_i$, $2m$ to each $B_{ij}$, $3m$ to $U$, and $(3m+\sigma)/3$ to $X$, using entrywise addition. Within a difference relation, swap the extreme eigenaxes to obtain $(d,0,-d)$. The $B_{ij}$, $U$, and $3X$ sum relations use commuting spectra in matching order. For $M_i+T_i=X$, share an axis of eigenvalues $w$ and $1/6$ to attain $\lambda_1(X)=w+1/6$. In the remaining two-dimensional block, the desired top eigenvalue $w-1/12$ lies between $\max(w-1/3,-2w+1/6)$ and $w+1/6$, since $d>1/4$. Rotation between the two eigenvector alignments attains every top eigenvalue in that interval. The trace fixes the bottom eigenvalue. The objective is $d$.

**Strengthened primal for independent triples.** Set $x=(d+(1/2-\sigma_1)/3)/3$. Assign the following ordered spectra, with the last row evaluated entrywise.

| Label | Spectrum |
| --- | --- |
| $M_i$ | $(x,d-2x,x-d)$ |
| $B_{ij}$ | $(2x,d-5x/2,x/2-d)$ |
| $U$ | $(3x,-3x/2,-3x/2)$ |
| $X$ | $((3x,-3x/2,-3x/2)+\sigma)/3$ |

The extreme-axis swap again realizes the differences. For $M_i+M_j=B_{ij}$, share the top axis. The target second eigenvalue $d-5x/2$ is the midpoint of the two-dimensional block's attainable top interval $[-x,2d-4x]$. For $B_{ij}+M_k=U$, align top axes and cross the other two axes. The $U+S=3X$ relation aligns the spectra in order.

For $M_i+T_i=X$, share the middle axis of $M_i$ and a top axis of $T_i$. Their sum is $d-2x+1/6=x+\sigma_1/3=\lambda_1(X)$. The remaining top eigenvalue $-x/2+\sigma_2/3$ lies in $[x-d+1/6,x+1/6]$, the attainable interval for the two-dimensional block. For example, $0.43<d<0.44$, $0.15<x<0.17$, and $0.08<\sigma_2<0.09$ establish the two inequalities. The bounds on $\sigma_1,\sigma_2$ follow by bracketing the cubic roots in $(0.38,0.39)$ and $(0.08,0.09)$. The objective $3x$ equals the strengthened dual bound.

Each realization above certifies one Horn sum relation of the LP. A common matrix realization across all relations would impose additional geometry beyond the shared eigenvalue variables. The numerical sweep in [horn.py](horn.py) reproduces both exact optima.
