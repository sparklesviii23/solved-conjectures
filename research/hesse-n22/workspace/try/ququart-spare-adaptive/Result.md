# Unrestricted four-dimensional visibility of at least 76/125

**Exact computer-assisted theorem.** Every finite measurement on $\mathbb C^4$ becomes a convex mixture of labelled orthonormal-basis measurements at visibility $76/125=0.608$. The [earlier bound](../ququart-baseline-lift/Result.md) was $121/200=0.605$. The gap to flagged Hesse remains open.

The key change is to condition on the first input ray when deciding how to spend the spare-line probability. A two-variable table adjusts the overlap bias to the weight and trace of that ray. A second change optimizes the ternary coefficients with the gain from removing duplicate labels included in the search objective.

## Exact replay

Use standard Python 3.10+ without optimization. This runs the actual 763/1000 dependency in a fresh directory, the new positivity boxes, the low-trace tail and all 11 exact tables.

~~~sh
D="$PWD"
Q="$D/../qutrit-residual-compression"
cd "$(mktemp -d)"
python3 -IS "$D/replay.pyz" "$Q/replay.py" "$Q/v763.gz"
python3 -IS "$D/audit.py" "$D/replay.pyz"
~~~

The [replay](replay.log) has 80,413 pair polynomials and the [audit](audit.log) rejects ten negative controls on the band $[4/5,41/50]$. The archive includes the exact sources and the JSON tables. The audit checks source identity. To rebuild with the archived tables from this directory, run

~~~sh
python3 -IS -m zipfile -e replay.pyz extracted
python3 -IS build_replay.py .608 .37 .116 .0145 2.75 extracted/bands rebuilt.pyz
~~~

## Proof

Use the finite contact reduction and Sections 2 and 6 of the [universal bounds proof](basis.tex), with the planted-ray generalization in the [previous lift](../ququart-baseline-lift/Result.md). Here are all changes and the summation argument.

Write $v=76/125,\ \alpha=(1-v)/4,\ k=1/3-\alpha$. Failure yields at most 16 unit rays $P_i$ with weights $p_i>0$ summing to one, $\sum p_iP_i=I/4$, and costs $A_i\succeq0,\ A_iP_i=0,\ s_i=\operatorname{tr}A_i>0,\ \sum p_i s_i=1$. Put $m=\min s_i$, $x_{ij}=\operatorname{tr}P_iP_j$, $a_{ij}=\operatorname{tr}A_iP_j$ and $\Theta=4\sum p_ip_jx_{ij}a_{ji}$. A column $R$ assigned to $i$ has surplus $\alpha s_i-\operatorname{tr} A_iR$. Every labelled basis has strictly negative surplus under failure.

1. For $m\le37/100$ the old polar-pair proof applies with $A=116/1000,\ B=145/10000,\ r=11/4$. The scalar majorant, trace ratio and lower surplus $7859/675000$ are checked by **small_tail**.
2. Use the same ternary operators $F_X$ and spare allocation $\kappa D$ per slot as in Section 6, now with the following numerators over $10^{10}$ in order $a,b,c,e,f,g,L,H,J,K,\kappa$.
   
   ~~~
   -2843651788   4407746914  15481955261   8195478821  -5061917094
   -2372925995     61738393   1230462888   -814144752   2792904701
    5421199783
   ~~~
   
   No overall shrink factor is applied. The exact positivity check of the three leading minors on the span and the leftover scalar on its complement requires 77, 290, 313 and 58 Bernstein leaves. The conditional averaging identities of Lemma star4 are linear in these coefficients. The raw visibility $w$ is $178904245297/320000000000$. As before, let $g_0=9\kappa/8$, $h_*$ be the equal-label value of $h$, and $H_{ij}$ the two-label cost from Proposition star4. The four coefficient polynomials of $H_{ij}$ are reconstructed and cross-checked in **poly4**. With duplicate triples removed and the spare line reported according to a fresh independent label of law $p$, the surplus is
   $$
   G=(w-v)+3vh_*\sum_i s_ip_i^3+
   3\sum_{i<j}p_ip_j(p_jH_{ij}+p_iH_{ji}).
   $$
3. Under the spare law weighted by the three-ray Gram determinant $D$, the first slot has law $p$ and the mean spare projector conditional on $i$ is $(I-P_i)/3$. This law has total strategy mass $g_0$. The conditional cost of label $j$ is $ks_j-a_{ji}/3$, including its noise credit. The fresh-label cost averaged over $i$ is $v/4$.

### Adaptive spare rule

For a fixed interval $m\in[m_-,m_+]$, take $\eta,\beta\ge0$ with $\eta+\beta\le1$. With probability $\beta$ report a minimum-trace label. With probability $1-\eta-\beta$ report a fresh label. In the remaining budget $\eta$, assign absolute probabilities

$$
 r_{ij}=p_j(4x_{ij}h_i+l_i),\qquad j\ne i,
$$

and use the rest on a minimum-trace label. The functions $h_i,l_i\ge0$ are bilinear interpolants at $(p_i,s_i)$ of the last two columns in the table. They are separate from the ternary mass $h$. This is feasible because

$$
 \sum_{j\ne i}r_{ij}=(1-4p_i)h_i+(1-p_i)l_i\le\eta .
$$

The verifier checks this at Bernstein degree $(2,1)$ on every occupied cell. The unconditional minimum-trace branch earns $\beta v(1-m)/4$. Within the $\eta$ branch the leftover probability is nonnegative, so its cost is at most $k m_+$ per unit. Thus the improvement over $G$ is at least

$$
 g_0\left[\beta v(1-m_+)/4+\eta(v/4-km_+)
   +\sum_{i\ne j}p_i p_j (4x_{ij}h_i+l_i)
       \left(k(m_+-s_j)+a_{ji}/3\right)\right]. \tag{1}
$$

Using $m_+$ twice in (1) is valid because the combined coefficient of $m_+$ in that branch is minus $k$ times its leftover probability.

### Row and pair verification

Add $\gamma(1-v/K-\Theta)+\sum_i p_i\lambda_i\Gamma_i$ with nonnegative $\gamma,\lambda_i$ to the lower bound. Here $K=842/1000$ is the planted constant and $\Gamma_i$ is the surplus of planting $P_i$ and using the qutrit simulator at $763/1000$ on its complement. The first term is $(\gamma/K)\sum p_i\Gamma_i$. The two terms are therefore real strategies. Use the expression for $\Gamma_i$ in the [previous lift](../ququart-baseline-lift/Result.md).

The verifier combines terms in $3\sum_{i<j}p_ip_j$ units. The new pair terms from (1) are
$$
 \frac{g_0}{3}
 \left[(4xh_i+l_i)(k(m_+-s_j)+a_{ji}/3)
       +(4xh_j+l_j)(k(m_+-s_i)+a_{ij}/3)\right].
$$
They are affine in each of $p_i,s_i,p_j,s_j$ separately at fixed $x,y=a_{ij}/s_i,z=a_{ji}/s_j$. The same is true of the previous lift's pair terms. In **pair_terms** and **pair_check**, the combined pair expression is minorized by
$$
 A_i'+A_j'+(B_i'+B_j')x+C_i'y+C_j'z+D_i's_j+D_j's_i
$$
where the primed letters are the first four bilinear table functions. The old binary, eigenvalue and spread bounds on $x,y,z$ are unchanged. Checking the neighboring node pairs and the polynomial on each affine vertex interval proves this inequality throughout the cell pair.

Summing the minorant gives, inside $\sum_i p_i$, the row contribution
$$
 L_i=3[A_i'(1-p_i)+B_i'(1/4-p_i)+C_i'/4+D_i'(1-p_i s_i)] .
$$
The row test uses
$$
 p_i\left[L_i+\alpha s_i\lambda_i+\gamma(1-v/K)+(w-v)s_i+
 3vh_*s_ip_i^2 +g_0\{\beta v(1-m_+)/4+\eta(v/4-km_+)\}
 -\nu(s_i-1)-10^{-11}\right]-\mu(1-16p_i)\ge0 .
$$
Its Bernstein degree is $(3,2)$. The fifth table function is $\lambda_i$. The $\nu$ terms sum to zero. Since $\mu\le0$ and $n\le16$, summation yields a surplus of at least $10^{-11}$, contradicting failure. This completes the proof.

## Floating discovery and negative results

[simulator.py](simulator.py) uses a uniform-weight relaxation and sampled Rayleigh cuts. Neither the sampled constraints nor the uniform-weight hypothesis enter the exact proof. The first candidate [sim1](sim1.log) and second [sim2](sim2.log) both passed exact positivity ([one](exactsim1.log), [two](exactsim2.log)). The first worked better in the tight bands. The adaptive rule with the original ternary coefficients had a negative [LP margin at 0.61](old61.log) on $[.88,.90]$ and at 0.608 on several middle bands ([scout](scout.log)). The replacement turned those middle margins positive ([steps](step.log)).

For numerical discovery only, use NumPy, SciPy and highspy. A different LP version can return different tables. All tables require exact acceptance. From this directory use

~~~sh
python -u simulator.py .61 .8 0 > new1.log
python -u simulator.py .61 1 1 > new2.log
python -u choose.py new1
python -u choose.py new2
python -u faster.py .61 .88 .90 old 6 8
python -u faster.py .608 .80 .82 sim1 6 8
python -u make.py .608 regenerated low,mid,top
~~~

The [lower](low.log), [middle](middle.log) and [upper](upper.log) logs show the original table fits and individual exact checks.
