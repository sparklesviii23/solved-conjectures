# The sharp five-ray determinant and a six-ray deletion bound

Let $[u]=uu^*$, $D_J=|\det(u_j:j\in J)|^2$ on triples, and put
$$
h=\frac{5-\sqrt{13}}2,\qquad l=\frac{3-2h}{3},\qquad
M_5=\frac1{h(3-2h)(2-h/3)}=0.50538374432735\ldots .
$$

**Theorem.** For any resolution $\sum_{j=1}^n a_j[u_j]=I_3$ by unit columns with positive weights and $n\le5$, the maximum $D_J$ is at least $M_5$. Equality holds only on a two-ray group and a three-ray group in intersecting planes, specified below. In particular these extremizers are covered by the [two-circle simulation](circles.md).

For $n=6$, after excluding **any** one label $i$, we have
$$
\max_{J\not\ni i} D_J\ \ge\ M_5\,(1-a_i)\left(\frac3{3-a_i}\right)^3. \tag{1}
$$
This strengthens the [six-ray estimate](max-volume.md) in one direction. For example, if any weight is at most $.4$, there is a triple avoiding it with $D_J>.4658$. If all determinants are at most $.445$, each weight is greater than $.475$. These comparisons follow by squaring or using $3.60555127<\sqrt{13}<3.60555128$ and monotonicity of the right side in $a_i$. The determinant condition alone does not settle the general simulation test.

## Five labels

Split a weight into identical copies if necessary to get exactly five positive weights. Write $a_J=\prod_{j\in J}a_j$ and $A=\prod_j a_j$. The $3\times5$ matrix with columns $\sqrt{a_j}u_j$ has orthonormal rows. Complete it to a unitary, writing $y_j\in\mathbb C^2$ for the last two entries in column $j$. For any pair $j,k$ with complementary triple $J$,
$$
|\det(y_j,y_k)|^2=a_J D_J.
$$
This is the complementary minor identity for a unitary matrix, obtained for instance from Jacobi's identity applied to the inverse.

Choose nonzero real $d_j$ satisfying $\sum d_j=0$ and
$$
\sum_j a_jd_j[y_j]=\mu I_2.
$$
The second condition uses only the three traceless components, for a total of at most four homogeneous constraints on five unknowns. Write $t_j=a_jd_j$ and rescale $d$ so the maximum and minimum of the $t_j$ have product $-1$. Thus $1+t_jt_k\ge0$. Taking determinants of $\sum[y_j]=I_2$ and $\sum t_j[y_j]=\mu I_2$ and adding yields
$$
1+\mu^2=\sum_{j<k}(1+t_jt_k)a_{\overline{jk}}D_{\overline{jk}}.
$$
The sum of the coefficients is
$$
e_3(a)+A\sum_{j<k}d_jd_k
=e_3(a)-\frac A2\sum d_j^2
\le e_3(a)-\frac{A}{a_r a_s},
$$
where $e_3$ is the third elementary symmetric polynomial and $r,s$ attain the extreme $t_j$. Indeed $(d_r^2+d_s^2)/2\ge-d_rd_s=1/(a_ra_s)$.

Order the weights decreasingly. The last upper bound is at most $e_3(a)-a_3a_4a_5$. For fixed $a_1+a_2=2b$ and $a_3+a_4+a_5=3-2b$, this expression equals
$$
a_1a_2(3-2b)+2b(a_3a_4+a_4a_5+a_5a_3)
\le b(3-2b)(2-b/3).
$$
Equality forces equal weights within each group. The derivative of the last cubic is $2(b^2-5b+3)$, so on $3/5\le b\le1$ its unique maximum occurs at $h$. This proves the claimed lower bound.

## Equality

Suppose the maximum determinant is $M_5$. Then the weights are $h,h,l,l,l$. The extreme $t_j$ occur on the two heavy labels since the product of their weights must be maximal. Also $d$ vanishes on the other three labels. Every triple other than the three light labels thus has positive coefficient in the determinant sum and must have determinant $M_5$. These nine triples already contribute one in the original Cauchy–Binet sum, so the three light directions form a dependent triple. In particular no copies could have been split off to reach five labels, since a duplicated pair would force three dependent triples.

The two heavy directions span a plane, and the light directions span another plane. The weighted sums $S_H,S_L$ on these groups add to identity and have rank two. In a common eigenbasis their diagonals are $(2h-1,1,0)$ and $(2-2h,0,1)$, respectively. All cross-overlaps have the same nonzero squared magnitude by the identity
$$
1-|u_j^*u_k|^2=\sum_{m\notin\{j,k\}} a_m D_{\{j,k,m\}},
$$
obtained by projecting onto the perpendicular line to $u_j,u_k$. Nonvanishing follows also from $\operatorname{tr}(S_H S_L)>0$. Since the groups use only the first two and the first and third coordinates, respectively, the central amplitudes have constant modulus in each group. The other phases sum to zero after making the first coordinate positive. Up to phases, a common unitary and permutations, the two groups are therefore
$$
\frac1{\sqrt{2h}}(\sqrt{2h-1},\ \pm1,\ 0)^T,\qquad
\frac1{\sqrt{3l}}(\sqrt{2-2h},\ 0,\ \omega^j)^T,\quad
\omega=e^{2\pi i/3},\quad j=0,1,2.
$$
Conversely these vectors give the required resolution. The two classes of mixed triples, with two heavy labels or one heavy label, have respective squared determinants $(2h-1)/(3h^2l)$ and $(1-h)/(3hl^2)$. They coincide by $h^2-5h+3=0$, so the common value is $M_5$ by Cauchy–Binet.

## Six labels

In fact for any set of at most five unit vectors, even without a resolution, the largest squared determinant is at least
$$
M_5 \max_{b\ge0,\ \sum b_j=3} \det\left(\sum_j b_j[u_j]\right).
$$
If the maximum is positive, take a maximizer and call the matrix $S$. On the positive support the directional derivatives of $\log\det S$ give equal numbers $u_j^*S^{-1}u_j$. Their weighted sum is three, so each equals one. Hence $S^{-1/2}u_j$ on this support are unit vectors resolving the identity with weights $b_j$. Their squared determinants are divided by $\det S$, proving the estimate. A zero maximum is immediate.

Delete label $i$ and use the feasible weights $3a_j/(3-a_i)$ on the remaining five. Their matrix is $3(I-a_i[u_i])/(3-a_i)$, so the estimate gives (1).
