# Four rank-one effects by direct simulation

**Theorem.** Every qutrit POVM with at most four rank-one nonzero effects is projective-simulable at visibility
$$
V_0=\frac{16+18\sqrt2}{49}=0.84603763515746\ldots .
$$
Up to simultaneous unitary conjugation and relabelling, the only minimizer in this class is the planar trine with a separate flag. This theorem is used in the [six-contact deletion bound](six.md). It concerns the simulation of the actual effects, hence it can be applied after a nonunitary normalization changes the rays. The [four-ray contact lemma](rays.md) has a different hypothesis on the costs.

## Direct lower bound

Use the [four-ray coordinates](rays.md) and label the columns $0,1,2,3$ in their listed order. Thus on the tetrahedron $1\ge x\ge y\ge z\ge0$ put
$$
v_0=(-x,-y,-z)^T,\quad v_1=(1,-z,y)^T,\quad
v_2=(z,1,-x)^T,\quad v_3=(-y,x,1)^T.
$$
The four target effects before depolarization are $v_i v_i^T/(1+x^2+y^2+z^2)$. Three nonzero columns already form a basis, also covered at the origin.

For two vertices $p,q$ and $V=V_0$ put
$$
H=1+p\cdot q,\qquad
B_i=\tfrac V2\big(v_i(p)v_i(q)^T+v_i(q)v_i(p)^T\big)
   +\tfrac{1-V}3 (v_i(p)^Tv_i(q)) I .
$$
They sum to $HI$. We check that $B_i/H$ is a simulation at every pair of vertices of each retained tetrahedron, including coincident vertices. For barycentric weights $l_p$, the sum of $l_p l_q B_i(p,q)$ over all ordered pairs is precisely the unnormalized depolarized input since the columns are affine functions. Dividing by the corresponding sum of $l_p l_q H(p,q)$ proves simulability throughout.

Here are the experiments checked for each vertex pair.

* For $(i,j)=(0,3),(1,3),(2,3),(3,2)$ the binary experiment specifies a positive matrix $C$ of trace $t$. Label $i$ receives $C$, and $j$ receives $tI-C$. A spectral decomposition of $C$ realizes this as bases with one copy of $i$ and two of $j$. Subtract these contributions from the $B_i$ and subtract the masses $t$ from $H$ before the next step.
* For each omitted label $j$ the total weight is $w_j=H-\operatorname{tr} B_j$ with the updated values. For $i\ne j$ let $M_{ij}$ be positive semidefinite of trace $w_j$. The column sums must be $w_jI$ and the row sums $B_i$. Each column thus gives a ternary experiment by the [balanced triple lemma](cyclic.md). If $p$ is the origin only one ternary experiment is needed, on labels $1,2,3$.

The table `direct_rays.txt` stores the two vertex triples in lexicographic order, scaled by $65536$, then 49 integers scaled by $10^{14}$. The first 24 encode the four binary matrices in order, as diagonals then upper off-diagonals in lexicographic order. Of the twelve matrices $M_{ij}$, seven are fixed by the row and column sums. The five stored matrices have indices $(0,2),(0,3),(1,0),(2,3),(3,1)$, each omitting the third diagonal entry which is determined by the trace. The remaining seven are recovered successively by subtraction. All traces, sums and positivity tests are checked with integers. Numerical semidefinite optimization supplied the records, and plays no role in the verification.

Run `python3 -IS check_direct_rays.py` from this folder. The checker uses bisection on a longest edge, avoiding the edges through the origin when all coordinates are at most $1/4$. It covers 278 tetrahedra, including those handled in the critical patch below. All field operations are exact in $\mathbb Q(\sqrt2)$, with signs decided by rational squaring after checking signs of the coefficients. The choice of edges affects efficiency only.

## Sharp patch at the trine

Here $1-y+z\le 1/16$, so write
$$
u=1-x,\quad v=x-y,\quad w=z,\qquad u,v,w\ge0,\qquad u+v+w\le1/16.
$$
Write $h=(1,x,y,z)$ and $P(a)=aa^T$. Put $B_i=V_0 P(v_i)+(1-V_0)\|v_i\|^2 I/3$, using a single argument for the columns. Use only ternary experiments, with weights $h_k^2$ omitting label $k$. We construct their matrices as quadratic polynomials with the correct row and column sums. The following prescription gives every coefficient from the short file `direct_patch.txt`.

Let $n_i$ be the four columns at $(x,y,z)=(1,1,0)$. Thus $n_0,n_1,n_2$ are a planar trine of norm $\sqrt2$ and $n_3$ is orthogonal to them with norm $\sqrt3$. Set $F=P(n_3)/3$, $g=(1+2\sqrt2)/7$ and $t=2(1-V_0)/3$. For $i=0,1,2$ let $k=i+1$, $l=i+2$ modulo three. Take
$$
M_{i3}=z^2(P(n_i)+F)/3,\qquad
M_{ik}^{(0)}=P(-3g n_k+n_i-n_l)/12+tF/2 .
$$
For each such $i$ add a symmetric correction to $M_{ik}^{(0)}$ with entries $11,22,12,13,23$ specified by the table. The remaining entry $33$ makes its **corrected** trace $h_k^2$. The table holds 135 pairs of rationals $(a,b)$ representing $a+b\sqrt2$, first ordered by monomial in
$$
X, Y, z, X^2, XY, Xz, Y^2, Yz,z^2,\qquad X=x-1,\quad Y=y-1,
$$
then by $i$, then entry in the order above. Set $M_{il}=B_i-M_{i3}-M_{ik}$. In columns $k=0,1,2$ obtain $M_{3k}$ by subtraction from $h_k^2 I$. The checker compares all polynomial traces and sums.

Each $M_{i3}$ is manifestly positive semidefinite. For every other matrix the trace is strictly positive. Write $e_2$ for the sum of its three principal minors of order two. It suffices to have $e_2>0$ and determinant nonnegative. Indeed the characteristic polynomial evaluated on negative real numbers is then negative. The checker verifies $e_2>0$ and that the determinant is strictly positive off the center, with no terms below degree two.

Specifically, put $(u,v,w)=r(a,b,c)$ with $(a,b,c)$ in the probability simplex. After factoring $r^o$ with $o=0$ for $e_2$ and $o=2$ for the determinant, use Bernstein degree eight on the simplex and degree $\deg p-o$ in $16r\in[0,1]$ for the remaining polynomial $p/r^o$. A monomial of exponent triple $e$, total degree $k$, contributes in the direction with Bernstein multi-index $j$ the factor
$$
\frac{\prod_i (j_i)_{e_i}}{(8)_k},
$$
where $(x)_s$ denotes the falling factorial. This follows by multiplying the directional monomial by $(a+b+c)^{8-k}$. In the radial variable it multiplies $(16r)^{k-o}$ by $16^{o-k}$. The checker converts the resulting powers to Bernstein coefficients by the usual binomial ratios. Every tested coefficient is strictly positive. For discovery, the starting matrices were taken from the optimal trine basis. The linear corrections make every determinant stationary, and quadratic corrections were selected to give positive curvature. These discovery choices require only the exact checks just described.

## Strictness

In the patch away from the trine, the nine matrices in columns $0,1,2$ are positive definite. The target $B_i$ depends continuously on visibility with constant trace. Keep the matrices in column three and the specified corrected $M_{ik}$ fixed and repeat the two subtractions for slightly higher visibility. All sums and traces persist, and strict positivity is open. In the rest of the atlas all twelve ternary matrices and the binary matrices are positive definite at every used pair of nonzero vertices. Again the traces are independent of visibility, so the same free entries and subtractions work at slightly larger visibility. Pairs with one vertex the origin have positive definite matrices on their three present labels throughout a neighborhood in visibility. Finitely many such strict improvements suffice for any one tetrahedron. Thus only the trine can attain equality.

## The trine with separate flag

Take the three planar unit directions at angles $0,2\pi/3,4\pi/3$ with effects $2P_i/3$ and the orthogonal line with effect $F$, labelled $f$. Write $W_i=I-F-P_i$. Put
$$
t=\frac{22-12\sqrt2}{49},\qquad
d=\frac34-\frac{\sqrt3}{4\sqrt{1-t}},\qquad c=d/2.
$$
Then $V_0=1-3t/2$ and $1-7t/4=\sqrt{3(1-t)}/2$. For ordinary labels use costs $W_i+cF$ and for the flag use $c(I-F)$. The cost of the depolarized measurement at visibility $v$ is $2(1-v)(1+d)/3$. We show the minimum cost of a labelled basis equals $(1+d)t$. The elementary bounds $.102<t<.103$ and $.29<d<.30$ imply $c>(1+d)t$.

With no flag labels the line already costs $c$. With at least two flag labels those columns charge at least $c$. With one flag and two identical ordinary labels, the two ordinary columns have cost at least $c$ by the two least eigenvalues of their cost. It remains to consider two distinct ordinary labels and one flag.

Let $N$ be the planar compression of the flag column, of rank at most one with trace $u\in[0,1]$. Write $S=I_2-N$ for the remaining planar sum. The flag cost and ordinary line cost total $du$. For $0\le u\le 1/2$, the planar cost of the two remaining columns is at least
$$
\operatorname{tr}((W_i+W_j)S/2)-
\tfrac12\|S^{1/2}(W_i-W_j)S^{1/2}\|_1
\ \ge\ 1-3u/4-\tfrac{\sqrt3}{2}\sqrt{1-u}
$$
where all operators in this display are planar. The first inequality minimizes over planar effects summing to $S$, using the negative eigenvalue of the compressed difference. For the second, put $b=\langle n,(W_i+W_j)n/2\rangle$ and $a=\langle n,(W_i-W_j)n\rangle$, where $N=u[n]$. In a basis diagonalizing the average, its eigenvalues are $3/4,1/4$ and the difference is off-diagonal of modulus $\sqrt3/2$. Consequently $a^2\le 12(3/4-b)(b-1/4)$ and the trace norm in the first expression is $\sqrt{3(1-u)+u^2a^2}$. The displayed lower bound follows for $0\le u\le1/2$, since $3u(b-1/4)\le\sqrt{3(1-u)}$ in that range and one can square the proposed inequality. For larger $u$ the flag and line costs alone exceed $(1+d)t$ as $d/2=c$.

The resulting scalar function $1+(d-3/4)u-\sqrt{3(1-u)}/2$ is convex and stationary at $t$, where its value is $(1+d)t$. This proves the claimed obstruction above $V_0$. Equality is achieved by taking $u=t$, choosing $n$ on the larger eigenvalue of the average and choosing the two remaining planar effects by the minimizing spectral split. Each of the three planar matrices has rank one, so completing the two orthonormal rows gives a basis. Average this experiment over the planar symmetries permuting the trine and a sign change on the line. The flag then has planar trace $t$ and line weight $1-t$. Each ordinary label has trace $2/3$, line weight $t/3$, and planar complementary weight $t/3$ since their summed complementary cost is $t$. Reflection symmetry removes the planar cross term. These are precisely the depolarized effects at $V_0$.
