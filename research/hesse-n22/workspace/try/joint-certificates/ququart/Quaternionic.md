# A ququart theorem for POVMs with a quaternionic symmetry

Every ququart POVM whose effects commute with a fixed antiunitary $J$ satisfying $J^2=-I$ has critical projective visibility at least $98/125=0.784$. This is strictly above the exact flagged-Hesse threshold and applies even when the effects have no common complex invariant subspace. A regular six-outcome example below has exact visibility $3/\sqrt{10}$.

## Five real coordinates and a projective tetrahedron

A basis made of two orthogonal Kramers pairs puts $J$ in the form $\operatorname{diag}(i\sigma_y,i\sigma_y)K$, with $K$ entrywise conjugation. The fixed Hermitians are $tI+d\cdot\Gamma$ with $d\in\mathbb R^5$. Explicit anticommuting Hermitian involutions are $\operatorname{diag}(I_2,-I_2)$ and the four matrices with zero diagonal blocks and upper right block respectively $I_2,i\sigma_x,i\sigma_y,i\sigma_z$, lower left blocks their adjoints. This follows by imposing the two-by-two quaternionic block equations on a Hermitian matrix. The eigenvalues are $t\pm |d|$, each twice. Depolarization changes $d$ to $vd$.

Every unit Bloch direction $m\in\mathbb R^5$ can be reported twice by a projective basis, using both columns in the upper eigenspace of $m\cdot\Gamma$ and both in the lower eigenspace for $-m$. There is also a four-direction strategy: for **every regular tetrahedron** of unit directions $m_1,\dots,m_4$ with pairwise inner product $-1/3$, there is one complex ONB whose individual columns have these five-component Bloch vectors.

To prove this, restrict the Clifford matrices to the three-dimensional real span of the tetrahedron. After choosing oriented axes, the chirality involution $i\Gamma_1\Gamma_2\Gamma_3$ commutes with those three matrices and anticommutes with a fourth. Hence the two chirality sectors have dimension two. On each sector two anticommuting generators give Pauli matrices in a qubit basis, and the third has opposite handedness on the other sector. Thus the upper projector of $m_j\cdot\Gamma$ has form $P_j\oplus\overline{P_j}$ in coordinated bases, where $P_j=\phi_j\phi_j^*$ is the corresponding pure qubit ray. Set $g_{ij}=\phi_i^*\phi_j$. The overlaps have $|g_{ij}|^2=1/3$. The Pauli trace identity gives
$$
 \Re(g_{ij}g_{jk}g_{ki})=(1+m_i\cdot m_j+m_j\cdot m_k+m_k\cdot m_i)/4=0 .
$$
The ratios $-g_{ij}/\overline{g_{ij}}$ multiply to one around every triangle. There are unit phases $\omega_i$ with $\bar\omega_i\omega_j=-g_{ij}/\bar g_{ij}$, obtained from the ratios at one vertex. The four vectors $(\phi_i,\omega_i\bar\phi_i)/\sqrt2$ are orthonormal. Each lies in the designated upper eigenspace, so its Bloch vector is exactly $m_i$: every perpendicular generator anticommutes with $m_i\cdot\Gamma$ and has zero expectation in this eigenvector.

## A ball argument and four-ray selection

It suffices to test witnesses fixed by $J$: average each witness with its antiunitary conjugate, preserving its score on a fixed input and weakly decreasing its projective support. Write the useful witness components as $t_iI+d_i\cdot\Gamma$. Let $4T$ be an upper bound on the projective support. Constant-label strategies imply $r_i=T-t_i\ge0$. We can first take the bound strictly larger than the support to ensure all radii positive, and let it decrease at the end. It is enough to show that the balls with centers $d_i$ and radii $r_i/u$ intersect at $u=98/125$. A common point $z$ supplies the trace-$4T$ Helstrom majorant $TI+uz\cdot\Gamma$ for every depolarized witness.

Let $z$ minimize the dilation $\kappa=\max_i |d_i-z|/r_i$. If $\kappa>1/u$, the active unit radial directions $n_i=(d_i-z)/(\kappa r_i)$ have zero in their convex hull, by the first-order optimality condition for this finite convex maximum. Choose a positive convex representation of zero with at most six directions, weights $p_i$. A two-label basis has score $2(t_i+t_j)+2|d_i-d_j|$. For $x=n_i\cdot n_j$ one has
$$
 |r_i n_i-r_j n_j|^2=(r_i+r_j)^2(1-x)/2+(r_i-r_j)^2(1+x)/2 .
$$
Consequently every distinct pair must have $x>-a$, where $a=2u^2-1<1/4$: otherwise the two-label score exceeds $4T$. Dot the barycentric identity with $n_i$ to obtain $p_i\le a/(1+a)<1/5$. There must be exactly six active directions.

Choose the four largest weights and form the real $5$-by-$4$ matrix $N$ of their unit columns. Put $b=1+a$ and $H=I-\mathbf1\mathbf1^T/4$. The Gram matrix is
$$
 G=N^TN=bI-a\mathbf1\mathbf1^T+D
$$
with $D$ symmetric, diagonal zero and off-diagonal entries nonnegative. The fourth weight is at least $q=(1-3a/b)/3$, since the first three are at most $a/b$ and the last three at most the fourth. In each selected row the sum of all six weighted off-diagonal residues $x_{ij}+a$ equals $a-bp_i$. Hence the selected unweighted row sum $d'_i$ of $D$ is at most $R=a/q-b$. In particular $\|D\|_{\rm op}\le R$, and the spectrum of $S=HGH$ on the centered subspace is contained in $[L,b+R]$ with $L=b-R>0$.

Use the partial isometry $U=NH S^{-1/2}$, where the inverse acts only on the centered subspace. The four columns $m_i=2UHe_i/\sqrt3$ form a regular tetrahedron. Their alignments obey
$$
 \min_i n_i\cdot m_i\ge
 \frac{\sqrt{3b}}2-\frac{3R}{8\sqrt{3b}}
       -\frac{\sqrt3 R^2}{16L^{3/2}}-\frac{R}{4\sqrt L}>0.792>u .
$$
Indeed the unscaled alignment equals $(\sqrt S)_{ii}+(\mathbf1^TD H S^{-1/2})_i/4$. Since the row sums of $D$ lie in $[0,R]$, their four-dimensional centered vector has Euclidean norm at most $R$ by the elementary range bound on variance. Also $\|He_i\|=\sqrt3/2$. This gives the last error term after multiplication by $2/\sqrt3$. For the first term, the scalar Taylor lower bound on $[L,b+R]$ is $\sqrt x\ge\sqrt b+(x-b)/(2\sqrt b)-R^2/(8L^{3/2})$. Apply it by spectral calculus on the centered subspace. Its $i$th diagonal is bounded using $H_{ii}=3/4$ and $(HDH)_{ii}=-d'_i/2+\sum_j d'_j/16\ge-3R/8$, because the total of all row sums is at least twice any one. The stated strict numerical comparison uses only rational inequalities. [Scalar verifier](verify_spin.py)

Report the four selected labels on the tetrahedral basis. Since $\sum m_i=0$, its score is $\sum_i t_i+\kappa\sum_i r_i n_i\cdot m_i>\sum_i(t_i+r_i)=4T$, a contradiction. This proves the inclusion for all quaternionic-symmetric inputs.

## A complex-irreducible case with exact visibility

Let $n_1,\dots,n_6$ form a regular unit simplex in $\mathbb R^5$, and take $E_i=(I+n_i\cdot\Gamma)/6$. These sum to the identity and have rank two. Their complex commutant is scalar: the $n_i$ span $\mathbb R^5$, and the five generators above generate the full complex matrix algebra (the diagonal sign and off-diagonal quaternion units give all four matrix blocks). Thus the tuple is irreducible.

Use witnesses $W_i=n_i\cdot\Gamma$. The five-vector $s_j$ of expectations of a unit basis column has norm at most one because all directional generators have operator norm one. Also $\sum_j s_j=0$ by the trace identities. For four reported simplex directions with mean $c$, the projective score is therefore at most $\sum_j|n_{i_j}-c|\le4\sqrt{1-|c|^2}$. Pairwise dot products $-1/5$ imply $|c|^2\ge1/10$, with equality for four distinct directions. For such a subset the four normalized deviations $(n_{i_j}-c)/\sqrt{9/10}$ form a regular tetrahedron, so the tetrahedral basis above attains the score. The noisy target score is $4v$, proving the ceiling $v\le3/\sqrt{10}$.

For the matching simulation, average this basis over conjugation by $J$ and over even permutations of the six simplex vertices, accompanied by the same permutations of the outcome labels. The latter act by proper rotations of the five coordinates, each physically implementable by a unitary: a coordinate-plane rotation is implemented by exponentiating a suitable real multiple of $\Gamma_a\Gamma_b$. Antiunitary conjugation of a given basis likewise yields a valid projective basis. The output is quaternionic and the vertex stabilizer fixes only its vertex line in the five-dimensional span (use the coordinates of the permutation representation on the zero-sum subspace of $\mathbb R^6$). Each output thus has form $(I+v n_i\cdot\Gamma)/6$ by transitivity and normalization, and the attained witness score determines $v=3/\sqrt{10}$. In particular this six-outcome example is nonprojective at unit visibility.

The uniform perturbation argument in [the two-plane proof](Two-qubit-blocks.md) also applies to the positive symmetrization $\Pi_J(X)=(X+JXJ^{-1})/2$. The only closure property required there is that, for $J$-fixed remaining effects, whitening by their sum preserves the symmetry. At $h=98/125$, $v=0.782331$ use $\eta=5\times10^{-5}$ and $\beta=15\times10^{-6}$. The exact same residual inequality is positive. Consequently $\sum_i\|E_i-\Pi_J(E_i)\|_{\rm op}\le 3/(4\cdot10^9)$ suffices for projective simulation at $0.782331$, for arbitrary effect ranks and label counts.
