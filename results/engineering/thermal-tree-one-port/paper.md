# Generic one-port identification of an insulated thermal tree

**Manuscript draft**

## Abstract

We study an insulated lumped thermal network whose unknown conductance graph is a tree. The vertex heat capacities are known, labeled, and pairwise distinct. For almost every choice of positive conductances, the driving-point response at one known vertex identifies every edge and its conductance. The reconstruction uses two invariants of each branch transfer function: its derivative at zero gives the total heat capacity of the branch, while its high-frequency expansion gives the capacity of its first vertex. A family of exact aliases shows why a genericity hypothesis is necessary. For $n\ge 2$, $2n-3$ exact readings at distinct positive times after a unit power step suffice for the same generic conclusion.

## 1. Model and theorem

Let $V$ be a finite labeled set and fix a known vertex $r$. The parameters $C_v>0$ are known and pairwise distinct. The unknown graph $T$ is a tree on $V$ with positive conductance $g_{uv}$ on each edge. There is no leakage to ambient, and the initial temperature deviation is zero. With $C=\operatorname{diag}(C_v)$ and $L$ the conductance Laplacian, temperature deviations satisfy

$$
C\dot{\boldsymbol T}+L\boldsymbol T=P(t)e_r.
$$

We measure the temperature at $r$ in response to applied power $P$ at $r$. For positive Laplace variable $s$, its transfer function is $Z_r(s)=e_r^\top(sC+L)^{-1}e_r>0$; its reciprocal $Y_r$ is the driving-point admittance.

**Theorem.** For every fixed underlying tree, outside a Lebesgue-null subset of its positive conductance vectors, $Y_r$ uniquely determines the labeled tree and all edge conductances among all insulated trees on the given capacity catalog.

The statement concerns exact data. It does not assert that pole extraction or recovery remains stable under arbitrary noise, parasitic losses, or uncertainties in the capacities.

## 2. Branch identities

Root the tree at $r$. If $j$ is a child of $v$, let $g_j=g_{vj}$ and let $Y_j$ be the admittance of the isolated subtree at $j$, calculated after removing its parent edge. The contribution to $Y_v$ through this edge is $F_j$, where

$$
Y_v(s)=C_vs+\sum_jF_j(s),qquad
F_j(s)=\frac{g_jY_j(s)}{g_j+Y_j(s)}.
$$

Each $F_j$ is a finite sum of terms $a_i s/(s+\lambda_i)$ with $a_i,\lambda_i>0$, and the $\lambda_i$ within a branch may be taken distinct. Indeed, the leaf case is immediate. In the induction step $Y_j$ has negative real poles with negative residues and is strictly increasing away from them, since the derivative of a term $a s/(s+\lambda)$ is $a\lambda/(s+\lambda)^2$. Thus $g_j+Y_j$ has a simple negative zero in every interval between the poles, before the first pole, and between the last pole and zero. At these zeros $F_j=g_j-g_j^2/(g_j+Y_j)$ has negative residues; at the poles of $Y_j$ it is regular. The identity $F_j(0)=0$ fixes the constant part of the claimed partial fractions. Coincident poles in different branches can merge, but their residues cannot cancel.

The number of poles of $F_j$ is at most the number of vertices in branch $j$. Full counts and absence of sibling coincidences occur generically. To see this, construct one simultaneous full-count example by induction: once each branch has full count internally, independently scale all conductances in each branch, including its attachment. This scales its poles and avoids the finitely many coincidences between branches. The denominator of each response can be computed using the principal generalized Laplacian of the corresponding subtree, with its attachment adding a ground conductance when computing $F_j$. Degenerate eigenvalues and cancellations are detected by polynomial discriminants and resultants of its characteristic denominator and numerator; equality between poles of two branches is detected by the resultant of their denominators. The full-count examples certify that the relevant polynomials are not identically zero. Applied recursively, this gives full counts at all true vertices outside a null set.

The needed low- and high-frequency identities are

$$
F_j'(0)=\sum_{u\text{ in branch }j}C_u,qquad
F_j(+\infty)=g_j,qquad
\lim_{s\to+\infty}s\bigl(g_j-F_j(s)\bigr)=\frac{g_j^2}{C_j}.
$$

The first follows from $F_j'(0)=Y_j'(0)$ and induction. The last uses $g_j-F_j=g_j^2/(g_j+Y_j)$ and $Y_j(s)/s\to C_j$.

## 3. Reconstruction and generic uniqueness

At a true vertex $v$, the modal terms of $Y_v(s)-C_v s$ are determined as a rational function and have unique, positive coefficients $a_i$. It is enough to reconstruct which of these terms go in each branch. Any competing subtree with the same vertex count must also use the full modal budget, so none of its branch poles can disappear or be counted twice.

Let $b_i=a_i/\lambda_i$ be the contribution of term $i$ to the derivative at zero. Any candidate branch must have a sum of its selected $b_i$'s equal to a subset sum of the known capacity catalog. Outside a null set, such a candidate group cannot cut any true branch into two nonempty pieces. To prove this, keep fixed the interior conductances of a branch $j$ and all other branches, and vary the attachment $g=g_j$. Within $F_j$ the ordered poles and coefficients are real-analytic in $g>0$, by the simple-zero formula above. As $g\downarrow0$, the pole nearest zero satisfies

$$
\lambda=\frac{g}{C_{\mathrm{tot}}}+O(g^2),qquad C_{\mathrm{tot}}=Y_j'(0).
$$

Its derivative weight is $g^2/(\lambda^2Y_j'(-\lambda))$, which tends to $C_{\mathrm{tot}}$. All other weights tend to zero by positivity and their fixed total. The sum of any proper nonempty selection of weights is strictly between zero and $C_{\mathrm{tot}}$ at every positive $g$, yet its limit at $g=0$ is one of those endpoints. The selection is therefore nonconstant in $g$. Adding fixed contributions from other branches does not change this. Equality to any of the finitely many catalog subset sums then holds on a null set by Fubini. The argument uses the ordering of poles within each branch, so crossings between different branches do not create exceptions in the analytic argument.

A candidate grouping made of whole true branches cannot fuse multiple ones, generically. If it fuses branches in a set $J$, the high-frequency data would force the head capacity of this single branch to be

$$
\frac{(\sum_{j\in J}g_j)^2}{\sum_{j\in J}g_j^2/C_j}.
$$

For $|J|\ge2$ this is nonconstant as any one attachment varies independently: holding the others fixed gives $(g+G)^2/(g^2/C+D)$ with $G>0$. It can equal a known capacity only on a null set. Therefore every admissible group is exactly one true branch. Notice that catalog subset sums need not be distinct.

The attachment conductance is recovered as $F_j(+\infty)$, the child label is identified from its capacity recovered by the high-frequency formula, and its isolated response is obtained by

$$
Y_j=\frac{g_j F_j}{g_j-F_j}.
$$

Repeat on each child. A matching candidate branch must have the same number of vertices as the corresponding true branch because both use their full modal budgets. This justifies the inductive comparison without assuming the competing branch's remaining labels are already known. All excluded sets are finite unions of null sets indexed by the vertices and the pole and capacity selections. This proves the theorem.

## 4. Exceptional topologies really can agree

Use capacities $C_r=2$ and $1,3$ on the other two vertices. In a fork rooted at $r$, connect both other vertices directly to $r$ by unit conductances. Its admittance is $2s+F(s)$ with

$$
F(s)=\frac{s}{s+1}+\frac{s}{s+1/3}.
$$

In a chain rooted at $r$, connect $r$ to the capacity-$3$ vertex with conductance $2$, then connect that vertex to the capacity-$1$ vertex with conductance $1/2$. The isolated capacity-$3$ subtree has

$$
Y(s)=3s+\frac{s}{2s+1}=\frac{2F(s)}{2-F(s)}.
$$

The chain has exactly the same one-port admittance. It agrees for every waveform with zero initial deviation, despite its different rooted labeled topology and full modal count. Add the same capacity-$4$ leaf at $r$ in both trees with conductance $8$; its distinct admittance pole is $-2$, and it adds the same term to both responses. This yields nonisomorphic unrooted topologies, a star and a path, with the same transfer function.

## 5. Finite exact data

**Laplace-axis samples.** The rational function $Y_r(s)-C_rs$ has numerator and denominator degrees at most $n-1$, vanishes at $s=0$, and has no pole at zero. A cross-multiplied difference for two models has degree at most $2n-2$. Thus $2n-2$ distinct positive real Laplace-variable samples, together with the common zero at $s=0$, force equality as rational functions.

**Time samples.** Let $K=C^{-1/2}LC^{-1/2}$. The driving-point impulse response is $e_r^\top e^{-tK}e_r/C_r$. The common constant term is $1/\sum_v C_v$, since the normalized zero eigenvector is proportional to $C^{1/2}\boldsymbol 1$. Each model contributes at most $n-1$ nonconstant exponential modes and the responses have the common initial value $1/C_r$. An impulse difference has at most $2n-2$ nonconstant exponentials and vanishes at zero. A nonzero sum of $m$ distinct real exponentials has at most $m-1$ distinct real zeros, by division by one exponential and Rolle's theorem. Thus $2n-3$ positive-time impulse samples suffice for $n\ge2$. A pair of step responses with $2n-3$ common positive-time samples and both zero at $t=0$ has an impulse difference vanishing at $2n-3$ positive times by Rolle. The common initial impulse value supplies the remaining zero. Hence the same bound applies to readings after a unit power step. The isolated $n=1$ case needs no data.

## Related literature

The result concerns recovery under a fixed catalog of distinct capacities, rather than classical Cauer realization of a transfer function or the general tree interlacing problem. The nearest references checked were [Schulz, Strössner and Grötzbach on Cauer identifiability](https://erickschulz.dev/publications/src/data/publications/identifiability-cauer-thermal-networks/), [Monfared and Shader on prescribed interlaced spectral data](https://k1monfared.com/research/2013_Construction_of_matrices_with_a_given_graph_and_prescribed_interlaced_spectral_data.pdf), and [Jin et al. on differing thermal networks and measurements](https://www.iee.et.tu-dresden.de/iee/eb/forsch/AK-Bipo/2021/10_Jin_TUD_AKB2021_ThermalImpedanceHBT.pdf). No priority claim is made.
