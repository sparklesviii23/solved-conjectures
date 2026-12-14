# Weighted polar rounding gives $v_4\ge 5/8$

**Theorem, exact and computer-assisted.** Every finite measurement on $\mathbb C^4$ is projectively simulable after depolarization to visibility $5/8$. This improves the [previous 0.620](../ququart-spare-turn/Result.md). Global extremality of flagged Hesse remains open.

The key change is an orthogonalization that depends on the costs of all the labels. First move each complementary column freely along the pivot. Then apply polar decomposition to the columns scaled by their individual prices. A positive matrix bounds the total price of repairing orthogonality. This works even for very different prices.

## 1. Weighted polar lemma in every dimension

Let $[u,E]$ be unitary with $E=[e_1,\ldots,e_n]$. Suppose $0\preceq C_l\preceq M_l I$ with $M_l>0$. Put
$$
 \kappa_n=(1+\sqrt n)/2,\quad g_l=e_l^*C_l u,\quad z_l=u^*C_l u.
$$
There is an isometry $V$ of the same size as $E$ such that
$$
 \sum_l(V_l^*C_l V_l-e_l^*C_l e_l)
 \ \ge\ \sum_l\frac{|g_l|^2}{\kappa_n M_l-z_l}. \tag{1}
$$
A zero denominator implies $g_l=0$, since then $n=1$ and $C_l u=M_l u$. Use a zero summand in that case.

**Proof.** Write $M=\operatorname{diag}(M_l)$ and choose an arbitrary complex vector $r$. Put $B=E+ur^*$, and take the rectangular polar decomposition
$$
 BM=V(MB^*BM)^{1/2},\qquad T=(M^2+Mrr^*M)^{1/2}-M.
$$
$B$ has full column rank. Operator monotonicity of the square root gives $T\succeq0$. For instance, integrate the increasing functions $X\mapsto I-t(X+tI)^{-1}$ against $dt/(\pi\sqrt t)$ for $t>0$. Write $K=TM^{-1}$. Then $B=V(I+K)$, $K_{ll}\ge0$, and $|r_l|^2=2K_{ll}+\|K_l\|^2$ where a subscript on a rectangular matrix or a single subscript on $K$ denotes a column. Centering $C_l$ at $M_l I/2$ bounds the cross term and gives
$$
 B_l^* C_l B_l-V_l^*C_l V_l\le M_l(K_{ll}+\|K_l\|+\|K_l\|^2).
$$
But
$$
 \sum_l M_l\|K_l\|=\sum_l\|T_l\|\le\sqrt n\,\|T\|_F
 \le\sqrt n\,\operatorname{tr}T=\sqrt n\sum_l M_l K_{ll}.
$$
Thus the total loss in passing from $B$ to $V$ is at most $\kappa_n\sum_l M_l |r_l|^2$. The increase from $E$ to $B$ is $\sum_l (2\operatorname{Re}(\overline{r_l}g_l)+z_l|r_l|^2)$. Take $r_l=g_l/(\kappa_n M_l-z_l)$, with zero in the exceptional case. This proves (1).

## 2. Application to the planted basis

Use the [contact reduction, Sections 2 and 6](../ququart-spare-adaptive/basis.tex). Under failure at $v=5/8$ put $\alpha=(1-v)/4$. There are at most 16 unit-ray projections $P_i$, weights $p_i>0$ with $\sum p_iP_i=I/4$, and costs $A_i\succeq0$, $A_iP_i=0$, $s_i=\operatorname{tr} A_i>0$, $\sum p_i s_i=1$. The sum of $\alpha s_i-\operatorname{tr}(A_iR)$ over a labelled basis of projectors $R$ is its surplus, strictly negative for every such basis under failure.

By assigning three columns to $i$ and one to $j$ and varying the one column, we have
$$
 A_i-A_j\preceq h_{ij}I,\qquad h_{ij}=(v+\alpha)s_i-\alpha s_j .
$$
For any basis containing a pivot $u$ spanning $P_i$, assign the pivot to $i$ and the remaining columns to arbitrary labels $j_l$, with repetitions allowed. Set
$$
 C_l=h_{j_l i} I-A_{j_l}+A_i,\qquad M_l=v(s_i+s_{j_l}).
$$
The two binary bounds give $0\preceq C_l\preceq M_l I$. A change of basis preserving labels changes surplus by exactly the change in $\sum e_l^* C_l e_l$, using the invariance of the full trace of $A_i$. Complete $V$ from (1) by an orthogonal unit vector for the new pivot. Since $A_i u=0$ we obtain the gain
$$
 \sum_l \frac{|e_l^* A_{j_l} u|^2}{\kappa v(s_i+s_{j_l})},
 \qquad \kappa=136603/100000>\kappa_3, \tag{2}
$$
as a lower bound. We dropped the nonnegative $z_l$ in (1). The coefficient check is $(2\kappa-1)^2>3$.

Use [the previous marginal calculation](../ququart-spare-turn/Result.md#2-only-marginal-effects-are-needed). At pivot $i$ the qutrit simulator on $Q_i=I-P_i$ produces
$$
 E_j=4p_j\{v_3 Q_iP_jQ_i+b(1-x_{ij})Q_i\},\quad
 x_{ij}=\operatorname{tr}P_iP_j,\quad a_{ji}=\operatorname{tr}A_jP_i
$$
with $v_3=763/1000$, $b=(1-v_3)/3$ and $K_3=v_3+b=421/500$. Condition on the basis and labels before applying (2). The expected sum of the numerators for label $j$ is $u^*A_j E_j A_j u\ge4p_j K_3 x_{ij}a_{ji}^2$, by $A_jP_j=0$ and Cauchy. There is no assumption of independence.

Take $c=3/20$, $\rho=c^2/v$, $q=1-2c/v$, $d_a=d_b=K_3\rho\kappa$. For $D=\kappa(s_i+s_j)$ use $a_{ji}^2/D\ge2c a_{ji}-c^2D$. Adding this gain yields the following lower bound on the expected surplus
$$
 \widetilde\Gamma_i=[\alpha-d_a(1-4p_i)]s_i
 +4\sum_{j\ne i}p_j\{[(\alpha-b)(1-x_{ij})-d_b x_{ij}]s_j
 +(b-qK_3x_{ij})a_{ji}\}. \tag{3}
$$
For $\Theta=4\sum p_ip_jx_{ij}a_{ji}$, averaging (3) and using $4\sum_j p_j x_{ij}=1$ gives
$$
 K_3^{-1}\sum p_i\widetilde\Gamma_i=1-v/K_3-q\Theta
 -2\kappa\rho\sum p_i(1-4p_i)s_i . \tag{4}
$$
Each such lower bound is negative under failure.

## 3. Cover and exact replay

Use [the 0.608 proof](../ququart-spare-adaptive/Result.md) for the ternary coefficients, spare rule, pair domain and interpolation. The small-trace tail covers $m=\min_i s_i\le17/50$ with parameters $119/1000,148/10000,14/5$ and surplus at least $161003/21660000$. For the other bands use (3) and (4) in the row and pair rules of [the 0.620 proof](../ququart-spare-turn/Result.md#3-exact-combination-with-the-ternary-strategy), replacing both price coefficients $a,b_*$ there by $\kappa$. All sign conditions still hold. The row degree stays at most $(3,2)$ and the pair expressions are separately affine in the probabilities and prices. Thus a nonnegative combination with certified positive total surplus gives the contradiction to failure.

Run in this directory using Python 3.10+ without optimization. The standard-library [archive](replay.pyz) pins and reruns the qutrit input, checks the ternary simulator and (2)'s constant, and verifies the small tail plus 15 tables covering $[17/50,1]$. It checks 208,148 pair polynomials. [Replay log](replay.log) and [12 rejection tests](audit.log) include the coverage check and a mutation that removes the rotation.

~~~sh
Q=../qutrit-residual-compression
python3 -IS replay.pyz "$Q/replay.py" "$Q/v763.gz"
python3 -IS audit.py
~~~

Extract and compare the packaged source and tables with a rebuild using

~~~sh
D=$(mktemp -d)
python3 -IS -m zipfile -e replay.pyz "$D"
python3 -IS build_replay.py .625 .34 .119 .0148 2.8 "$D/bands" "$D/rebuilt.pyz"
cmp replay.pyz "$D/rebuilt.pyz"
~~~

## 4. Floating discovery, separate from the proof

[Geometry checks](geometry.log) exercise 4,996 accepted ququart cost samples, the marginal formulas on 195 frames, and the stronger form (1) on 4,500 random contraction families in dimensions two through ten. [Coarse trials](mid.log) still have several negative margins at 5/8. [Refined grids](grid.log) and [band generation](bands.log) give the final cover. [A higher target](trial63.log) left negative margins. Negative numerical results do not give upper bounds.

Reproduce discovery with NumPy, SciPy and highspy. A different solver may choose other tables. Every table is checked exactly after fitting.

~~~sh
python geometry.py
python -u mid.py .625 .15 .165
ROT=.15 python -u grid.py
python -u deep.py .63 .16
ROT=.15 python -u mk.py .625 fresh
~~~
