# A uniform neighborhood of the entire phased SIC family

Let the nine projectors of a phased SIC be $P_i$, in any common unitary coordinates and with any common labeling. Suppose $P'_i$ form an equal-weight nine-ray qutrit Parseval frame and
$$
 d=\max_i\|P'_i-P_i\|_{\rm op}\le 1/12000.
$$
Then the clock library computed **on the perturbed rays** simulates $D_{3/4}(P'_i/3)$ exactly for every label. The proof gives a classical stochastic postprocessing. The radius allows complex symmetry-breaking perturbations.

## Transporting the basis ensemble

Use the primal decomposition in [Clock-theory.md](Clock-theory.md) at its attained visibility $h\ge(1+4\cos(\pi/9))/6>79/100$. It uses the two-row triples and the first two three-row sectors, up to symmetries. They are nonsingular even at the endpoints. These triples have polar contrast eigengap $\sqrt3$, since for an equiangular triple the clock polar has spectrum $1,\omega,\omega^2$ up to a common phase. In the cyclic-Gram coordinates the two positive matrices $G^{1/2}$ and $D^*G^{1/2}D$, with $D=\operatorname{diag}(1,\omega^2,\omega)$, are circulant and commute. Consequently the polar contrast in the ray polar basis is exactly $D$.

For a two-row triple, $\det G=3/8$ and the product of its two largest eigenvalues is at most $9/4$ by the trace. In either selected three-row sector the eigenvalues of $G$ are $1+\cos(\delta+2k\pi/3)$, with $ |\delta|\le2\pi/9$. Thus the least is at least $1-\cos(\pi/9)>1/20$. This gives $s_{\min}(C)\ge1/20$ in both cases from $C=XDX^*$, where $X$ contains the three selected rays.

For any used contrast $\|C'-C\|\le3d$. Write $C=UH, C'=U'H'$ in right polar form. For $Z=I-U^*U'$ one has $HZ+ZH'=U^*(C-C')-(C-C')^*U'$. The Sylvester inverse is the integral of left and right multiplication by $e^{-tH}$ and $e^{-tH'}$, giving
$$
 \|U'-U\|\le 6d/(1/10-3d)<61d \quad (d>0).
$$
The same bound holds throughout the linear interpolation of the contrasts. Normal resolvent inclusion places each eigenvalue in one of the three disjoint closed disks of radius $61d$ about the original spectrum. Continuity along the interpolation keeps one in each disk. For each matched eigenvector of $U'$, project its eigenvalue equation onto the two other eigenspaces of $U$. The distance from its eigenvalue to either other original eigenvalue exceeds $17/10$. Thus the sine of its angle with the matched eigenline is at most $61d/(17/10)<36d$. This is the operator distance of the rank-one projectors. The case $d=0$ is exact.

Transport the original simulator with the same weights and intended labels to these matched projectors. Denote its old and new effects by $F_i=D_h(P_i/3)$ and $F'_i$. Every reported column has trace one, so its total probability mass for each label is $1/3$ at both frames. Therefore $\|F'_i-F_i\|\le36d/3$.

## Exact correction by relabeling

For traceless Hermitian $X$, define $b_j(X)=4\operatorname{Tr}(P_jX)/h$. The SIC Gram entries are 1 on the diagonal and $1/4$ elsewhere. Hence the nine $P_j$ form a real Hermitian basis, $\sum_j b_j(X)=0$, and $\sum_j b_j(X)F_j=X$. In particular $\|b(X)\|_\infty\le 4\|X\|/h$.

The map $T(X)=\sum_j b_j(X) F'_j$ preserves tracelessness and $\|T-I\|\le12\cdot36 d/h$ in operator norm on that real space. Its Neumann-series inverse exists. Set $p=(3/4)/h$ and $R_i=D_{3/4}(P'_i/3)-pF'_i-(1-p)I/9$. The residuals are traceless, sum to zero, and satisfy $\|R_i\|\le (1+36)d/3$. Follow the transported simulator by the postprocessing matrix
$$
 K_{ij}=p\delta_{ij}+(1-p)/9 + b_j(T^{-1}R_i).
$$
Each input column sums to one. The last term is bounded in absolute value by $37/6786$ at the stated radius, while the reserve $(1-p)/9\ge 4/711>37/6786$. Thus every entry is nonnegative and $\sum_j K_{ij}F'_j=D_{3/4}(P'_i/3)$ exactly. All single-basis stochastic labelings are mixtures of deterministic ones. Every measurement used belongs to the perturbed frame's clock library.

[Exact constants](certify_tube.py)
