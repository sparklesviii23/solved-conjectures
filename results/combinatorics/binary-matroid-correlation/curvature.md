# Stationarity and second derivatives at equality in McBee's scalar inequality

Use the notation of [the full exchange identity](fibers.md), with all three directions present, $I,S>0$ and positive weights on a fixed support. Suppose $\sum_i r_i=1$. The results here do not assume any local maximum of the odds ratio.

## All three class marginals coincide

Use $a_x,d_x$ for the probabilities that a lower set or upper basis contains ordinary column $x$, respectively. Write $m_x=(a_x+d_x)/2$ and $s_x=(d_x-a_x)/2$. For the intermediate type $i$, denote the corresponding probability by $B_{xi}$.

**Proposition.** At scalar equality,
$$
B_{xi}=m_x\quad\text{for every }x\text{ and every }i.
$$
In particular all three normalized class weights $A_i/\sqrt{IS}$ are stationary in all log weights, and so are the odds ratios for every choice of two distinct marked directions on the same plane.

To see this, rescale to $I=S=t$ as in the paired-column theorem of the full exchange note. Use the same signed lower transfer total $L_i(x)$. Restrict the sum in equation (6) of that note to type $i$ alone. The class total at every lower clique is $r_i$, so
$$
r_i B_{xi}=r_i a_x+L_i(x)=r_i(a_x+s_x).
$$
All $r_i$ are positive. This proves the proposition by division, since the partial derivative of a log mass in a log column weight equals the corresponding inclusion probability. Every choice of the marked pair has a reciprocal odds ratio that is a product of two sums of the normalized class weights.

For example, multiply $w_x$ alone by $1+u$, $u>-1$. The three class masses are all scaled by $1+u m_x$, while $I,S$ are scaled by $1+u a_x$ and $1+u d_x$. Thus the new odds ratio divided by its original value, for **every** marked pair on this plane, is
$$
1-\frac{u^2s_x^2}{(1+u m_x)^2}.
$$
If $s_x=0$, deletion or contraction preserves all the normalized masses whenever the retained event has positive common probability. In the contraction case a nonloop $x$ is outside the plane by [the insertion rigidity result](fibers.md). A scalar-equality violation of least size must therefore have $s_x\ne0$ for every ordinary element.

## A matrix identity for two distinct directions

For each random lower set $D$ define vectors $X_i$ indexed by the ordinary columns and for each random upper basis $E$ define $Y_i$, with entries
$$
X_{i,x}=\frac{w_x\alpha_{Dx}}{r_i}\mathbf1_{i(D+x)=i},\qquad
Y_{i,x}=\frac{\beta_{Ex}}{r_i}\mathbf1_{i(E-x)=i}.
$$
Use entry zero when the incidence does not exist. Sample each level with its conditional product weights. Both vectors have sum one, and their expectations equal $s=(s_x)_x$ by (5) and (6) of the full exchange note. The entries may be signed. Let $A,B_i,D_+$ denote the **second moment matrices** of the ordinary inclusion indicator vectors in a lower set, intermediate of type $i$, and upper basis respectively. In this section $A$ without an index is a matrix, while $A_i$ is still a scalar class weight.

For distinct $i,j$,
$$
K_{ij}:=\mathbb E[X_i X_j^\top]=\mathbb E[Y_j Y_i^\top],
\qquad B_i+B_j=A+D_+-K_{ij}-K_{ij}^\top.\tag{1}
$$
The first equality is termwise on intervals $E=D+x+y$ where the two lower insertions have the indicated distinct types. They use $w_D w_xw_y=w_E$ and the zero swap differences $\alpha_{Dx}=\beta_{Ex}$, $\alpha_{Dy}=\beta_{Ey}$.

For the second equality, take distinct ordinary coordinates $x,y$. The lower balance gives
$$
(B_i-A)_{xy}
=\mathbb E[X_{i,x}\mathbf1_{y\in D}+X_{i,y}\mathbf1_{x\in D}],
$$
and the upper balance gives
$$
(D_+-B_j)_{xy}
=\mathbb E[Y_{j,x}\mathbf1_{y\in E}+Y_{j,y}\mathbf1_{x\in E}].
$$
In the first term of the upper expectation insert the factor $\sum_zY_{i,z}=1$. Match each interval with its lower description. The indicator of $y\in E$ is the sum of those of $y\in D$ and $y=z$ because $x\ne y$. Summing the former gives the first term of the lower expectation, using $\sum_z X_{j,z}=1$ there. The latter gives $(K_{ij})_{xy}$. Interchange $x,y$ for the second terms. The diagonal of (1) follows from the proposition since the two types never use the same insertion at a fixed lower set.

## Curvature and a quantitative test

Let $H_i$ denote the Hessian of $\log(A_i/\sqrt{IS})$ with respect to the ordinary log weights. The Hessian of a log mass is its inclusion covariance. Consequently (1) gives
$$
H_i+H_j=2ss^\top-K_{ij}-K_{ij}^\top.
$$
Every first derivative of the normalized class weights vanishes. Thus with $H$ the Hessian of $\sum_i r_i-1$,
$$
H=\sum_i r_i(1-r_i) H_i
=\sum_i r_i^2\operatorname{Cov}(X_i)-
\operatorname{Cov}\!\left(\sum_i r_i X_i\right)\succeq0.\tag{2}
$$
Here $r_i(1-r_i)=\sum_{j\ne i}r_i r_j$, and positive semidefiniteness follows from scalar nonnegativity at all weights. The same formula holds with $Y$ instead of $X$.

One can also retain the span and representation costs of [the discrepancy bound](fibers.md). For direction $i$ let $V_i^H(x)$ denote the variance, under the common hyperplane marginal, of the conditional difference
$$
\Pr(x\in B\mid H(B)=H',\ i(B)=i)
-\Pr(x\in D\mid\langle D,i\rangle=H').
$$
Let $V_i^C(x)$ be the analogous variance under the common representation marginal, comparing the intermediate and upper sets. Then
$$
\sum_i r_i^2(1-r_i)\big(V_i^H(x)+V_i^C(x)\big)
\le s_x^2\sum_i r_i(1-r_i).\tag{3}
$$
Indeed, for the one-coordinate perturbation the normalized class weights are all multiplied by $(1-u^2 s_x^2/(1+um_x)^2)^{-1/2}$. The scalar slack divided by $u^2$ tends to $\tfrac12s_x^2\sum_i r_i(1-r_i)$. For a fixed hyperplane event, the derivative of its probability under a level distribution is the probability times the centered conditional inclusion probability of $x$. At scalar equality the two hyperplane marginals agree. Thus the divergence $D_i^H$ of the exchange note divided by $u^2$ tends to $V_i^H(x)$, since the denominator tends to that common probability and the conditional difference has mean $m_x-a_x$. Zero-probability events stay absent on the fixed support. The representation divergence works identically with mean $m_x-d_x$. Applying the all-three-class discrepancy inequality proves (3).

These identities describe the scalar equality case and its perturbations. They do not prove that a general maximizer must have scalar equality.
