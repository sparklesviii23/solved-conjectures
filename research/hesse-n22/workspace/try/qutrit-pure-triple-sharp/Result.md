# Selection of three pure qutrit costs by volume and two-coordinate projection

**Theorem.** Let $Z_i=z_i z_i^*$ be any finite collection of pure states in complex dimension three. Suppose their convex hull contains a state of purity at most $1/2$. For any nonnegative prices $s_i$ there is an orthonormal basis with projectors $R_j$ and labels $i(j)$ such that
$$
 \sum_{j=1}^3s_{i(j)}\operatorname{tr}(Z_{i(j)}R_j)
 \le {1-U\over 3}\sum_{j=1}^3s_{i(j)} .
$$
Labels can repeat. The following bounds hold. Counting the support of a minimum-purity state instead of the entire collection is sufficient.

| Number of directions | Guaranteed $U$ | Maximum smaller cost eigenvalue fraction for the mixed corollary at $0.79313$ |
|---|---|---|
| at most four | $2\sqrt{2}/3$ (sharp) | $(U-0.79313)/(1+2U)$ |
| at most five | $0.9416$ | $14847/288320$ |
| at most six | $0.9379$ | $14477/287580$ |
| at most seven | $0.9298$ | $13667/285960$ |
| arbitrary | $0.9238$ | $13067/284760$ |

The earlier distinct-draw bound for pure costs under the contact hypothesis was $4/\sqrt{21}$. The theorem uses a volume term, a pair-conditioned inequality, and sparse convex combinations that leave one complex matrix entry zero. The universal endpoint $2\sqrt2/3$ remains open for this argument beyond four directions. The unrestricted Hesse problem includes costs of rank two.

**Contact and mixed corollary.** Assume $\sum E_i=I$, $E_i\succeq0$, $A_i E_i=0$. A zero cost wins by constant assignment. Otherwise let $s_i=\operatorname{tr} A_i$ and take $Z_i$ on a top eigenvector. Restrict to labels with nonzero $E_i$. The minimum-purity point $\rho$ of their hull obeys $\operatorname{tr}(\rho Z_i)\ge t=\operatorname{tr}\rho^2$ by the first variation. If $t>1/2$ then $C=\rho-tI$ has one positive and two negative eigenvalues, except for a pure singleton, which cannot have contact. Indeed the largest eigenvalue strictly exceeds $t$ unless $\rho$ is scalar on its range, and the other two sum to less than $1/2$. For $z_i^* C z_i\ge0$, the restriction of $C^{-1}$ to $z_i^\perp$ is nonpositive by Cauchy–Schwarz in this eigenbasis. Thus $\operatorname{tr} C^{-1}=\sum_i\operatorname{tr}(C^{-1}E_i)\le0$, contradicting
$$
 \operatorname{tr} C^{-1}={(3t-1)(2t-1)\over 2\det C}>0 .
$$
Consequently the theorem applies. If the eigenvalues of $A_i/s_i$ are $1-\epsilon_i,\epsilon_i,0$ with $\epsilon_i\le\epsilon<1/2$, then
$$
 A_i\preceq s_i\big[(1-2\epsilon_i)Z_i+\epsilon_i I\big].
$$
Use prices $(1-2\epsilon_i)s_i$ in the theorem. The resulting basis works at visibility $U-(1+2U)\epsilon$, giving the table. The rational comparison $0.79313>v_H$ follows by substitution in $8x^3-6x-1$ at $x=(6\cdot0.79313-1)/4>1/2$, on the increasing branch containing $\cos(\pi/9)$.

## 1. Tests on two and three labels

Assume positive prices. Write $x_{ij}=\operatorname{tr} Z_i Z_j$, $d_{ij}=1-x_{ij}$. A pair with $d_{ij}\ge U^2$ suffices. In the two-ray plane, the eigenaxes of $Z_i-Z_j$ in exclusion order give error $(1-\sqrt{d_{ij}})/2$ on each ray. Assign the perpendicular axis to the larger price. It adds zero cost and brings the sum of assigned prices to at least $3(s_i+s_j)/2$.

For a triple and probabilities $q_i$ on its three slots let
$$
 T=\sum q_i Z_i,\qquad L={(\sum\sqrt{q_i})^2\over3},\qquad
 H=\big[\sqrt{\lambda_1(T)}-\sqrt{\lambda_2(T)}-\sqrt{\lambda_3(T)}\big]_+^2
$$
in decreasing eigenvalue order. A sufficient condition is $H\le(1-U)L$.

Here are details of the three-state argument, included to specify the normalization with unequal prices. First assume the rays are independent. The minimum $h$ of $\sum_i s_i\operatorname{tr} Z_i F_i$ over three positive effects summing to $I$ is the maximum of $\operatorname{tr}Y$ subject to $Y\preceq s_iZ_i$ for each slot, by strict feasibility on both sides. If $h>0$ the optimal $Y$ has one positive eigenvalue and no zero eigenvalue. Indeed any kernel vector with nonzero overlap with any $z_i$ could be added to a positive eigenvector to put it in $z_i^\perp$ without changing its positive quadratic form. Each slack has nullity at most one by the rank-one update. Complementary slackness forces three rank-one effects, hence a basis.

If $h=0$, let $V$ have columns $z_i$. Then $V^*F_i V$ each have row and column $i$ zero and sum to the Gram matrix $G=V^*V$. An orthogonal pair wins immediately. Otherwise their supported diagonal pairs can be written as $(r,s)$ on $(2,3)$, $(t',1-s)$ on $(1,3)$ and $(1-t',1-r)$ on $(1,2)$, with entries strictly between zero and one. Their three products dominate $x_{23},x_{13},x_{12}$. Decrease $s$ to $x_{23}/r$ and then $t'$ to $x_{13}/(1-s)$. Increase $r$ continuously to one following these formulas. The third product starts at least $x_{12}$ and ends at zero. At equality all three blocks, with the original off-diagonal entries, have rank one. Their row factors give a square matrix with zero diagonal and Gram $G$. A left unitary takes $V$ to this matrix, giving a basis with zero cost.

For $h>0$ let the eigenvalues of $Y$ be $a,-b,-c$. By the determinant formula for the slacks, $z_i^*Y^{-1}z_i\ge1/s_i$. In this eigenbasis let $p,r,s$ be the diagonal of $T$, and $M=\sum q_i/s_i$. Then
$$
 p/a\ge M+r/b+s/c\ge M+(\sqrt r+\sqrt s)^2/(a-h).
$$
Minimizing over $a>h$ gives $\sqrt p\ge\sqrt{Mh}+\sqrt r+\sqrt s$. Since $\lambda_1(T)\ge p$ and $\operatorname{tr}\sqrt T\le\sqrt p+\sqrt r+\sqrt s$ by concavity, $Mh\le H$. Now $M\sum s_i\ge3L$. This proves the claimed sufficient test. The bound on the minimum labelled basis cost extends by continuity to dependent rays and repeated slots.

Whenever $H>0$, expansion gives
$$
 (1-H)^2/4=(1-\operatorname{tr}T^2)/2+2\sqrt{H\det T}.
$$
Hence either of the following suffices, with $K=9U^2/4$, $w=\sqrt{12(1-U)}$ and $D_{ijk}=\det G$.

* For general $q$, $\operatorname{tr}T^2\le 1-[1-(1-U)L]^2/2$.
* For equal $q$, $d=d_{ij}+d_{jk}+d_{ki}$ satisfies $d+w\sqrt{D_{ijk}}\ge K$. Indeed $(1-\operatorname{tr}T^2)/2=d/9$ and $\det T=D_{ijk}/27$.

## 2. Conditioning on a pair

Suppose all strategies fail. In any subset choose its minimum-purity state, now denoted by $\rho$, with purity $t$. Write $\rho=\sum p_i Z_i$ with $p_i>0$ on its support. Every active ray has $\operatorname{tr}(\rho Z_i)=t$, hence $\sum_j p_j d_{ij}=1-t$. A singleton has purity one. A two-point minimum has purity $1-d_{ij}/2>1-U^2/2$.

For at least three active points and any two distinct indices put $P=p_i+p_j$. The weighted sum of $K-d$ over third indices different from both is strictly positive, so
$$
 0<K-3+2t+x_{ij}-P(K-2+2x_{ij}).
 \tag{1}
$$
The coefficient $K-2+2x_{ij}>U^2/4$ by binary failure. If $P\ge1/2$ then (1) requires $t>1/2+(2-K)/4$. Thus **any** mixture on at most four labels of purity at most $1/2+(2-K)/4$ suffices, since the two largest active probabilities total at least $1/2$ and $1-U^2/2\ge1/2+(2-K)/4$. This proves the four-label result at $K=2$. Sharpness is established below.

Return to the full set, $t\le1/2$. If $\rho=I/3$, three independent draws have mean $d=2$, already sufficient. Otherwise the active trace equality puts the support in an affine hyperplane of dimension seven or less, so it can be reduced to $m\le8$ by Carathéodory. We only need $5\le m\le8$. By (1), $P<1/2$. Inserting $x_{ij}\le1$ then gives $P<1-2(1-t)/K$.

## 3. Distinct triples with volume

For Gram matrices, $D\le d-2+2(1-d/3)^{3/2}$ by the arithmetic-geometric mean applied to the three squared overlaps. This upper bound increases with $d$. For each table row the checker bounds $\sqrt D\le y$ under $d+w\sqrt D<K$, by testing at $d=K-\underline w y$ with $\underline w\le w$. Hence every distinct triple satisfies $d+kD<K$ with $k=\underline w/y$.

Put $A=\sum p_i^2$, $B_3=\sum p_i^3$, $u=1-t$. For three independent draws the probability of distinct labels is $1-3A+2B_3$. The contributions to the mean of $d$ from exactly two equal labels total $6uA$ by the active row equations. The mean of $D$ is $6\det\rho$ by Cauchy–Binet, and repeated labels give zero. Therefore
$$
 6k\det\rho<K(1-3A+2B_3)-3u(1-2A).
$$
The right side is maximized at uniform weights under our pair bounds. Replacing the largest and smallest weights by their mean preserves the pair bounds, since the sum of the two largest cannot increase. The variable part is a sum of $f(p)=(6u-3K)p^2+2Kp^3$. For a pair of fixed sum $P<1-2u/K$, the second derivative of $f(x)+f(P-x)$ is $12(2u-K+KP)<0$. Repeated averaging converges to the uniform point by variance decrease. Consequently
$$
 {3(1-t)m\over m-1}+ {6k m^2\det\rho\over(m-1)(m-2)} < K . \tag{2}
$$
Both multipliers decrease with $m$, so the stated row limit can replace $m$.


## 4. Sparse mixtures and the two spectral ranges

Fix one row and the rational numbers $\ell,T_0,B,H_4$ specified in [constants.py](constants.py). They satisfy
$$
 0<\ell<1/4,\quad 1/4<B<H_4<1/2,\quad
 1/2+2(1/2-B)^2\le T_0,\quad
 2(1/2-H_4)^2\le(2-K)/4.
$$
With $r=(\ell/(1-\ell))^2$ and $L_0=(\sqrt{1/2}+\sqrt{1/2-\ell}+\sqrt\ell)^2/3$, the checker verifies
$$
 T_0+(1-T_0)r\le1-U^2/2,\qquad T_0\le1-[1-(1-U)L_0]^2/2.
$$
In particular any mixture of at most three labels with purity at most $T_0$ suffices. To see this, minimize purity on that subset. For three active points the centered projectors have equal Frobenius norm and average zero, so each probability is at most $1/2$. If the smallest is $p\le\ell$, deleting it and rescaling gives purity $t'+(1-t')(p/(1-p))^2$, where $t'\le T_0$ was the subset minimum. The pair test applies. Otherwise the three probabilities are majorized by $(1/2,1/2-\ell,\ell)$ and the general three-slot test applies by concavity of square root.

Let $a\ge b\ge c$ be the eigenvalues of the full $\rho$. Then $1/6\le b\le1/2$ since $t\le1/2$ forces $a\le2/3$. Work on the active rays in this eigenbasis. A positive trace-one matrix with entry $(1,2)$ zero and diagonal $a',b',c'$ has purity at most
$$
 (a')^2+(b')^2+(c')^2+2c'\max(a',b')
 =1/2+2(1/2-\min(a',b'))^2 .
$$
This follows by the Schur complement and extends to zero diagonal entries by continuity.

First preserve all diagonals and the zero complex entry $(1,2)$. Besides normalization, only one independent diagonal equation is required because the active hyperplane fixes $aa'+bb'+cc'=t$ and $\rho\ne I/3$. An extreme feasible mixture thus uses at most four rays by linear dependence. If $b\ge H_4$ the four-label test applies. Hence $b<H_4$.

Next suppose $b\ge B$. Retain the zero complex entry and minimize the third diagonal $c'$, choosing an extreme solution on at most three labels. It has $c'\le c$. When $a>b$ the active hyperplane gives
$$
 b'\ge b,\qquad a'=a-{(b-c)(c-c')\over a-b}\ \ge {t-b\over a-b}.
$$
If $t-b\ge B(a-b)$ this contradicts failure by the three-label test. When $a=b$, $t<b$ since the scalar case and $b=1/2$ have been removed. Hence throughout $B\le b<H_4$,
$$
 t-b<B(a-b). \tag{3}
$$

Put $d_0=1/2-b$, $f=1/2-t\ge0$. The identity $ac=d_0^2+f/2$ gives $\det\rho=b(d_0^2+f/2)$. Two checks now contradict (2).

1. If $b<B$, the function $b(1/2-b)^2$ is decreasing on $[1/6,1/2]$. Use $b=B$, $f=0$ on the left side of (2) to get a lower bound.
2. If $b\ge B$, write $e=a-1/2$. Then $t-b=e+2(d_0^2-d_0e+e^2)\ge e+3d_0^2/2$. From (3),
$$
 f>d_0-B(e+d_0)>
 d_0\,{1-2B+3B d_0/2\over1-B}.
$$
The last expression, and also its product by $b$, increase with $d_0$ since $0<d_0<1/4$. Thus use $b=H_4$ and the displayed last expression at $d_0=1/2-H_4$ for a lower bound on both $1-t$ and $\det\rho$.

In each case the lower bound exceeds $K$. All comparisons are rational. See [the log](proof.log) for the positive margins, rounded for display only.

## 5. Sharpness with four directions

Use four unit Bloch vectors at the vertices of a regular tetrahedron in a qubit plane and the corresponding pure projectors $Z_i$ extended by zero on the third line $F$. Give them unit prices. The mean is half the plane identity. Contact holds with $E_i=(I_2-Z_i)/2+F/4$. Every basis uses at most three labels, contained in a face with Bloch center $b_0$. With $U=2\sqrt2/3$ the qubit matrix $Y=((1-U)I_2+b_0\cdot\sigma)/2$ satisfies $Y\preceq Z_i$ on that face since the three Bloch distances to $b_0$ equal $U$. The compressed columns sum to $I_2$, so total cost is at least $\operatorname{tr}Y=1-U$. This proves equality in the four-label result.

## Replay and scope

~~~sh
python3 -IS constants.py
~~~

The analytic argument proves the matrix and convexity reductions. The script certifies the scalar inequalities. It uses no numerical optimizer. For a separate floating-point search with NumPy and SciPy, run

~~~sh
for n in 5 6 8
do
  python3 adversary.py "$n" 12
done
python3 grid.py
~~~

The search minimizes the maximum equal-slot score $d+w\sqrt D$ at the sharp four-direction endpoint under the exposed equations at purity $1/2$. It approached planar degeneracies. Residuals are printed, and some trials did not converge. Neither those trials nor the preliminary spectral grid establish a theorem. The grid uses a fixed weight split of $1/10$ and is independent of the rational checker.
