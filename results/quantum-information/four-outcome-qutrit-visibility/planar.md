# Four arbitrary outcomes with a common invariant line

**Theorem.** Among all qutrit POVMs with at most four outcomes commuting with some rank-one projector, the minimum projective simulation visibility is $V_*$ from [the merged-flag theorem](four.md). In particular the ordinary columns need no symmetry.

## Reduction to three directions in a complex line

Suppose a noisy measurement at $V_*$ were strictly separated from mixtures of labelled orthonormal bases. Average the separating functional with its conjugate by a sign flip on the common line. It remains a strict separator since the noisy measurement is unchanged and the simulation set is invariant. Minimize the averaged functional over all POVMs after depolarization. Dephasing between the plane and line preserves this functional, so take a block-diagonal minimizer that is extreme within the block-diagonal POVMs. The usual semidefinite dual, as in [the separation argument](separation.md), gives block-diagonal positive costs annihilating the minimizing effects with strict positive loss on every labelled basis. One may average the common shift in this dual over the same sign flip. Here the shifted loss of column $R$ at label $i$ is $\operatorname{tr}(A_iR)-\alpha\operatorname{tr}(A_i)$, $\alpha=(1-V_*)/3$.

The line is assigned to one label $f$ since the block-diagonal convex set is a product. In the plane the extreme POVM is either a single identity or has only rank-one nonzero effects. A rank-two effect with a second nonzero effect allows a two-sided transfer of a small projector. The case of at most three planar rays is handled separately below. Assume first there are four planar rays, one at $f$ together with the line. No cost vanishes by a constant assignment. Normalize the cost at $f$ to the projector $Z$ onto the first coordinate in the plane.

To handle ordinary contacts with a zero first coordinate, perturb the original planar column factors by an arbitrarily small generic unitary **on their four column indices**. The resulting two rows remain orthonormal. Choose the perturbed first coordinate perpendicular to the new planar component of $f$. No ordinary ray then has zero first coordinate, since no two columns are parallel for generic orthonormal rows. Rotate each cost with its own planar contact ray and keep the line fixed. Strict inequalities persist because the basis/label domain is compact. This reduces to the nonzero case.

Write the ordinary rays as $(1,r_i e^{i\theta_i},0)$ before normalization, and the corresponding effects as their outer products times $p_i>0$. Then
$$
\sum p_i=1,\qquad \sum p_i r_i e^{i\theta_i}=0,\qquad \sum p_i r_i^2\le1.
$$
The cost of ordinary label $i$ is $d_i P(w_i)+h_i F$ with $w_i=(r_i,-e^{i\theta_i},0)^T/\sqrt{1+r_i^2}$, $d_i,h_i\ge0$, and $F$ projecting onto the common line.

Use $W=.83079597293>V_*$ and $A=(1-W)/3<\alpha$ when proving sufficient strict exclusions away from the critical point. Each $r_i>Q=.658$. Indeed, if $r_i\le Q$, take one column in its planar direction at angle $\arcsin(.3358)$ from the first axis, or the contact itself if its angle is smaller. Give this column label $i$ and both others $f$. The line loss coefficient at $i$ is nonpositive, the planar error is at most $A$, and the flag error at most $2A$ by direct squaring in the checker.

## Which two ordinary labels suffice

For a pair write $d=-\cos(\theta_i-\theta_j)$, $P=r_i r_j$. We prove below that any of these conditions rules out strict loss.

| Lower bound on $d$ | Additional conditions |
|---|---|
| .50 | $P\le1.35$, or $P\le1.58$ and $\min(r_i,r_j)\le.92$ |
| .55 | $P\le1.58$ |
| .60 | $P\le1.73$ |
| .70 | $P\le2.00$ |
| .80 | $P\le2.30$ |
| .90 | $P\le2.60$ |
| .474 | One radius in $[Q,.77]$, the other in $[.92,1.72]$ |

Order the lengths $p_i r_i$ decreasingly and divide by the middle one to obtain $z,1,t$. Then $1\le z$, $t\le1$. For the first two labels, vector closure gives $t^2=z^2+1-2dz$, so $z\le2d$ and $d\ge1/2$. Also
$$
z(r_1-1/r_1)+r_2-1/r_2\le t(1/r_3-r_3)\le 1/Q-Q .
$$
For $P>z$, the left side equals $(z-1/P)r_1+(P-z)/r_1$, at least $2\sqrt{(z-1/P)(P-z)}$. The product is $z(P+1/P)-1-z^2$, increasing with $P>1$ and concave in $z$. Thus its minimum in $1\le z\le z_{\max}$ is at one of the two endpoints by concavity. Both endpoint comparisons are checked.

For $d\ge .55$ use each row up through .90 with $z_{\max}$ twice the next threshold, or two in the last case. The product bound forces $P$ below the corresponding limit. For $.50\le d<.55$ it gives $P<1.58$ at $z_{\max}=1.10$. The only remaining case is $P>1.35$ and both radii above .92. The same lower estimate at $P=1.35$ exceeds $1/.77-.77$, forcing $r_3<.77$. Also $r_1<1.58/.92<1.72$. The negative cosine between labels one and three is $(z-d)/t\ge\sqrt{(1-d)/2}>.474$ since this expression is minimized at $z=1$. The last row applies.

## The local certificate

Rotate phases so the selected contacts have arguments $\pm\phi$, $\phi\in[0,\pi/2]$, with $d=-\cos 2\phi$. Label them by signs $s=\pm1$. Use an unnormalized mixture containing one experiment with both signs and $f$, and binary experiments of masses $t_s$ with sign $s$ once and $f$ twice.

Let $T_s$ be the two ordinary trace-one matrices in the first experiment, and $T_f=I-T_+-T_-$. If all are positive semidefinite, they are a mixture of labelled orthonormal bases by the trace-one observation in [the cyclic argument](cyclic.md). Let $C_s$ be the binary ordinary contribution of trace $t_s$, positive and planar, realized by its spectral decomposition. It suffices that
$$
(T_f)_{11}-A+\sum_s((1-2A)t_s-(C_s)_{11})\le0,
$$
$$
(T_s)_{33}\le A(1+t_s),\qquad w_s^*(T_s+C_s)w_s\le A(1+t_s).
$$
These are exactly the coefficients of the flag cost and the ordinary prices $h_s,d_s$. In the central patch replace $A$ by $\alpha$.

In the table file, for each sign in order $+,-$, the seven integers in a row divided by $10^{11}$ give $a,h,o,v,l,g,w$ in
$$
T_s=\begin{pmatrix}a&o-isv&0\\o+isv&h&0\\0&0&1-a-h\end{pmatrix},
\qquad
C_s=\begin{pmatrix}l&w e^{-is\phi}&0\\w e^{is\phi}&g&0\\0&0&0\end{pmatrix}.
$$
The first three entries of each row are the threshold $d_0$ and the two radii as fraction strings. Numerical conic optimization supplied the integers. Only the exact data are needed. Interpolate the seven entries bilinearly in a rectangle of radii. All conditions except the last follow by positivity or linearity at the vertices. The last, after clearing $1+r^2$, requires
$$
[A(1+l+g)-a-l]r^2 + 2r(o\cos\phi+v\sin\phi+w)
 + [A(1+l+g)-h-g]\ge0.
$$
For $d\ge d_0$, the minimum of $o\cos\phi+v\sin\phi$ is at an endpoint of the allowed arc, since both endpoint values are nonnegative and the unit arc lies radially beyond the chord. The endpoints have cosine and sine $(\sqrt{(1-d_0)/2},\sqrt{(1+d_0)/2})$ and $(0,1)$. The polynomial is affine in the other radius and cubic in its own radius. The checker verifies both endpoint phases at each edge by nonnegative cubic Bernstein coefficients. All radii in the table are below four by the product limits and $Q$. Symmetry allows ordering the two radii except in the final row.

## The critical patch

Here $d\ge1/2$, both radii lie in $[.72325,.72425]$, and $A$ is replaced by $\alpha$. Write $R=\sqrt{b_*}$, $r_s=R+h+s k$, $b=b_*+3h$, $p=p_*+2h/25$, $u=\alpha(1+b)$. Put
$$
X=\sqrt{(u-p)/b},\qquad Y=\sqrt{p/b},\qquad Z_0=\sqrt{(b-u)/b},\qquad L=\sqrt{1-X^2}.
$$
The unit vector $n=(X,-Y,Z_0)^T$ and the two vectors $a,\overline a$ form an orthonormal basis, where
$$
a=\tfrac1{\sqrt2}(L,(XY+iZ_0)/L,(-XZ_0+iY)/L)^T .
$$
Set $t=21k/4$, $\eta=(1+5ik)/(1-5ik)$. Use the unitary rotation of the last two columns to
$(a+i t\overline a,\overline a+i t a)/\sqrt{1+t^2}$. Multiply the second coordinate of **all** columns by $\eta$. Use the two rotated columns for signs $+,-$, the remaining one for $f$. Dephase the common line.

For each sign put $m=s k$, $j=21m/4$, $a_0=2j/(1+j^2)$, $c_0=(1-j^2)/(1+j^2)$. The corresponding $T_s$ has entries
$$
T_{11}=(1-X^2)/2,\quad
T_{22}=(X^2Y^2+Z_0^2+2a_0XYZ_0)/(2L^2),\quad
T_{33}=(X^2 Z_0^2+Y^2-2a_0XYZ_0)/(2L^2).
$$
Its $(2,1)$ entry, conjugated for the minus sign, is $o+iv=(XY+a_0Z_0+i c_0 Z_0)(1+5im)/(2(1-5im))$. The checker proves $v>(o+\sqrt3v)/2>0$. The worst endpoint is therefore $\phi=\pi/3$. Put
$$
D_s=\frac{r_s^2T_{11}+T_{22}-r_s(o+\sqrt3v)}{1+r_s^2},\qquad
t_s=T_{33}/\alpha-1,\qquad e_s=(T_{33}-D_s)/t_s .
$$
Both $t_s$ are positive and $0<e_s<r_s^2/(1+r_s^2)$. For the binary column take the same phase as the contact and the angle $\arctan(r_s)-\arcsin\sqrt{e_s}$ from the first axis. Both ordinary inequalities hold by construction. The remaining flag inequality is equivalent to
$$
J=\alpha-X^2+\sum_s t_s\left(2\alpha-
\frac{(r_s\sqrt{1-e_s}-\sqrt{e_s})^2}{1+r_s^2}\right)\ge0.
$$

At the center $J=0$ by the merged-flag simulation. To check stationarity, first take $k=0$, keeping $r_s=R$ and varying $b,p$ freely near the center. Then $J\le0$ by the matching witness in the merged-flag theorem. Indeed at phase $\pi/3$ the ordinary inequalities are equalities, so its shifted loss is $-J$. Next vary the common radius $r$ taking $b=r^2$ and $p=p_*$. In the merged-flag construction rescale the two ordinary contributions by dividing by $2b$. The binary mass per sign is $(1-b)/(2b)=t_s$, and the binary planar squares are $(y,z)/(2b)$ in that theorem's notation. They give zero flag loss for each such $r$. Their ordinary planar slack per sign is $rG(b,p,V_*)/[b(1+r^2)]$ by substituting the total diagonals and coherence. This vanishes to first order since $G=G_b=0$ at the root. The binary angles are strictly between zero and the contact angle there, so enforcing exact zero planar slack changes the angle by a quantity with zero value and derivative at the center. Consequently the derivative of $J$ along this radius variation is zero as well. Together with stationarity in $b,p$ this gives $J_h=0$. Exchanging the signs gives $J_k=0$ by evenness.

Finally the interval checker differentiates the displayed formulas to second order and verifies a positive definite Hessian of $J$ throughout $|h|\le.00055$, $|k|\le.0005$. This proves $J\ge0$ on the critical patch. Thus no strict separator exists. The merged-flag example supplies equality in the class.

## Three planar rays and a separate line

Here is the remaining small-rank case, independent of any previous four-ray certificate. Split the line from its assigned effect if necessary, duplicating that cost. For a planar identity assigned to one label or a planar projective measurement the contacts give a basis immediately. Otherwise the three planar column factors form a two-row isometry, with column Gram projection $I-uu^*$. Rephase to take $u_i=\sqrt{b_i}$ nonnegative. Then $\sum b_i=1$ and the three columns are real in suitable coordinates. Write their unit directions as $v_i$, so $\langle v_i,v_j\rangle=-\sqrt{b_i b_j/((1-b_i)(1-b_j))}$. A vanishing column reduces to the projective case.

Use $A_0=.0564<\alpha$. If $b_k\ge.37$, the absolute overlap of the other two is at most $.63/1.37$ by maximizing it at equal $b_i,b_j$ for fixed sum. Rotate them equally to orthogonal rays in the plane and assign the common line to its own label. The squared error per planar column is at most $A_0$ since $(.63/1.37)^2<4A_0(1-A_0)$.

Otherwise all $b_i$ are in $[.26,.37]$. Combine the following experiments, with weights that need not sum to one since strict loss is homogeneous.

* For each pair $i,j$ with remaining index $k$, use weight $b_k-A_0$. Write $u=|\langle v_i,v_j\rangle|$, $v=\sqrt{1-u^2}$ and $t=.19(b_i-b_j)$. Use two orthogonal planar columns obtained by correcting the angular excess $\arcsin u$ over a right angle. Charge angle $\tfrac12\arcsin u-\arctan t$ to $i$ and the remainder to $j$. Assign the common line to its own label. The squared error on $i$ is
$$
e_{ij}=\frac{(1-v)/2-ut+(1+v)t^2/2}{1+t^2}.
$$
* With weight $2A_0$ use the three ordinary labels. Construct a second planar isometry with kernel entries $\sqrt{c_i}$, $c_i=(1-b_i)/2$. Complete the two rows to an orthogonal matrix using this kernel as third row. Its columns have line weight $c_i$ and planar weight $1-c_i$. Orient the new planar directions so that each angle displacement $\delta_i$ from $v_i$ is bounded in absolute value by $|b_j-b_k|$.

For the last assertion orient both triples in the same cyclic order. Each consecutive gap is $\pi/2+f(b_i,b_j)$, where $f(b,x)=\arcsin\sqrt{bx/((1-b)(1-x))}$, or the same expression for the $c$'s. This follows because the kernel is strictly positive, so each gap is below $\pi$. Rotate the new triple so the three displacements sum to zero. Then $3\delta_i$ is, up to sign, the difference between the changes of the two gaps adjacent to $i$. The partial derivative
$$
f_x=\frac{\sqrt b}{2(1-x)\sqrt{x(1-b-x)}}
$$
is less than two along the intervals from $b_j$ to $b_k$ at fixed $b_i$, and likewise for the $c$'s. Indeed all three arguments $b,x,1-b-x$ stay in $[.26,.37]$. The mean value bound $2|b_j-b_k|+2|c_j-c_k|=3|b_j-b_k|$ proves the assertion.

The total occurrence weight at $i$ is $1-b_i$. The line error is $2A_0 c_i=A_0(1-b_i)$. For the planar error the checker verifies
$$
(b_k-A_0)e_{ij}+(b_j-A_0)e_{ik}+A_0(1+b_i)(b_j-b_k)^2<A_0(1-b_i),
$$
using $\sin^2\delta_i\le\delta_i^2$. The line label itself always gets the correct column when present. Since every cost is block diagonal, the combined shifted loss cannot be positive.

## Replay

Run `python3 -IS check_planar.py` and `python3 -IS check_curvature.py` from this folder. The first uses exact fractions and 7,237 vertices from `planar.jsonl`. The second uses the same fixed-point intervals as the family checker, with 256 curvature cells. The algebraic root and matching witness used here are those of the merged-flag proof. Run `python3 -IS check_flag.py` for the separate-line case, covering 2,450 cells. The mathematical reductions are separate from these arithmetic checks.
