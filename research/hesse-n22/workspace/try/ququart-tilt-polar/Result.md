# Keeping the pivot expectation gives $v_4\ge627/1000$

**Exact computer-assisted theorem.** Every finite measurement on $\mathbb C^4$ is projectively simulable after depolarization to visibility $627/1000=0.627$. The [5/8 proof](../ququart-cayley/Result.md) used a weakened form of its weighted polar lemma. Keeping the pivot expectation in that lemma changes both the coefficient of the overlap term and the relative weights of the prices. The exact calculations below use this improvement. Flagged Hesse extremality remains open.

## Updated planted surplus

Take the setup of [the weighted polar proof](../ququart-cayley/Result.md) at $v=627/1000$ with $\alpha=(1-v)/4$. For a pivot $u$ spanning $P_i$ and a complementary column $e_l$ labelled $j$, the pivot expectation is
$$
 z_l=u^*(h_{ji} I-A_j+A_i)u=(v+\alpha)s_j-\alpha s_i-a_{ji}.
$$
By the binary inequalities this lies in $[0,M_l]$ for $M_l=v(s_i+s_j)$. Use $\kappa=136603/100000>(1+\sqrt3)/2$. The full polar bound (1) there gives a simultaneous gain of at least the sum over columns of
$$
 \frac{|e_l^*A_j u|^2}{\kappa M_l-z_l}
 =\frac{|e_l^*A_j u|^2}{a_{ji}+A s_i+B s_j},
 \qquad A=\kappa v+\alpha,\qquad B=(\kappa-1)v-\alpha.
$$
Both price coefficients are positive. As before, summing the numerator over columns with a common label and averaging gives at least $4p_j K_3 x_{ij} a_{ji}^2$, with $v_3=763/1000$, $b=(1-v_3)/3$ and $K_3=v_3+b$. The denominator depends only on the two labels.

Set $c=67/250$. For $a=a_{ji}$, $D=A s_i+B s_j$ use
$$
 \frac{a^2}{a+D}\ge (2c-c^2)a-c^2 D
$$
by expanding $(a-c(a+D))^2$. The resulting parameters are
$$
 q=(1-c)^2,\quad d_a=K_3 c^2 A,\quad d_b=K_3 c^2 B,\quad A+B=(2\kappa-1)v.
$$
The planted strategy at label $i$ and its global average thus have lower bounds
$$
 \widetilde\Gamma_i=[\alpha-d_a(1-4p_i)]s_i
 +4\sum_{j\ne i}p_j\{[(\alpha-b)(1-x_{ij})-d_b x_{ij}]s_j
 +(b-qK_3x_{ij})a_{ji}\},
$$
$$
 K_3^{-1}\sum p_i\widetilde\Gamma_i
 =1-v/K_3-q\Theta-(2\kappa-1)vc^2\sum p_i(1-4p_i)s_i,
 \qquad\Theta=4\sum_{ij}p_ip_jx_{ij}a_{ji}.
$$
These are exactly (3) and (4) of the [earlier rotation method](../ququart-spare-turn/Result.md) with $a,b_*,\rho$ there replaced by $A,B,c^2$ and with the new $q$. The second identity uses $4\sum_{j\ne i}p_j x_{ij}=1-4p_i$ twice.

Use the same [ternary simulator and interpolation](../ququart-spare-adaptive/Result.md), with these updated planted and global inequalities. The verifier applies the substitutions in **rotate**, **row_check** and **pair_terms**. The degree and sign conditions for interpolation are unchanged. For $m=\min_i s_i\le17/50$ the tail parameters are $121/1000,155/10000,57/20$ and the surplus is at least $21659/4900000$. For $m\ge17/50$ the exact tables give a positive total surplus from the nonnegative combination, contradicting strict separation.

## Exact replay

Using Python 3.10+ and the standard library, run

~~~sh
Q=../qutrit-residual-compression
python3 -IS replay.pyz "$Q/replay.py" "$Q/v763.gz"
python3 -IS audit.py
~~~

[The replay](replay.log) reruns the pinned qutrit input and checks the ternary strategy, the square root bound, the tail and 17 tables covering $[17/50,1]$ with 266,789 pair polynomials. [The audit](audit.log) checks the source copies and the cover, and rejects 12 altered certificates. To recover the exact tables and reproduce the archive use

~~~sh
D=$(mktemp -d)
python3 -IS -m zipfile -e replay.pyz "$D"
python3 -IS build_replay.py .627 .34 .121 .0155 2.85 "$D/bands" "$D/rebuilt.pyz"
cmp replay.pyz "$D/rebuilt.pyz"
~~~

## Floating discovery and limitations

[The geometry regression](geometry.log) tests the stronger unitary move, the marginal inequalities and global formula. [The cover search](bands.log) required refinement around 0.60. Several coarser bands still gave negative margins at [0.628](mid628.log) and [0.630](mid63.log), and a [higher scan](scout.log) gave mixed results. The diagnostics provide no impossibility certificate.

Use NumPy, SciPy and highspy for discovery. A different solver may choose different tables.

~~~sh
python geometry.py
python -u mid.py .628 .255 .24 .27
python -u mid.py .63 .285 .26
ROT=.285 python -u scout.py .63 .635 .64
ROT=.268 python -u mk.py .627 fresh
~~~
