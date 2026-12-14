# Simultaneously rotating a planted basis gives $v_4\ge 31/50$

**Exact computer-assisted theorem.** Every finite measurement on $\mathbb C^4$ is projectively simulable after depolarization to visibility $31/50=0.620$. This improves [the previous bound of 0.608](../ququart-spare-adaptive/Result.md). It leaves open global extremality of flagged Hesse.

The new step uses the off-diagonal entries of the costs. After planting one ray and running a three-dimensional simulator, we know all three complementary labels. Rotate the planted ray toward a single linear combination of all three columns determined by those labels. The improvement depends quadratically on the off-diagonal entries, and can be averaged using the effects of the simulator alone.

## Replay

The standard-library replay verifies the pinned qutrit input at $763/1000$, the ternary measurement, the angular inequality below, the small-trace tail, and fourteen band tables. It checks 128,247 pair polynomials. Run with Python 3.10+ and assertions enabled.

~~~sh
D="$PWD"
Q="$D/../qutrit-residual-compression"
cd "$(mktemp -d)"
python3 -IS "$D/replay.pyz" "$Q/replay.py" "$Q/v763.gz"
python3 -IS "$D/audit.py" "$D/replay.pyz"
~~~

The [replay](replay.log) and [12 negative controls](audit.log) include rejection of an otherwise unchanged table with the rotation removed. Exact sources and tables are also recoverable by extracting [replay.pyz](replay.pyz). From the original directory run

~~~sh
python3 -IS -m zipfile -e replay.pyz extracted
python3 -IS build_replay.py .62 .34 .119 .0148 2.8 extracted/bands rebuilt.pyz
cmp replay.pyz rebuilt.pyz
~~~

## 1. A rotation inequality

Use the contact reduction in [the universal bounds proof, Sections 2 and 6](../ququart-spare-adaptive/basis.tex). For a hypothetical failure at $v=31/50$ write $\alpha=(1-v)/4$. There are at most 16 unit-ray projections $P_i$, weights $p_i>0$ with $\sum p_iP_i=I/4$, and costs $A_i\succeq0$, $A_iP_i=0$, $s_i=\operatorname{tr} A_i>0$, $\sum p_i s_i=1$. The sum of $\alpha s_i-\operatorname{tr}(A_iR)$ over a labelled basis of projectors $R$ is its surplus, strictly negative for every such basis under failure.

By giving three columns to $i$ and one to $j$ and varying the last column, we have
$$
 A_i-A_j\preceq h_{ij}I,\qquad
 h_{ij}=(v+\alpha)s_i-\alpha s_j .
$$
Testing on a kernel vector of $A_j$ gives $h_{ij}>0$. Thus $m=\min_i s_i$ satisfies $m\le s_i\le (4/(1-v)-3)m\le(23/3)m$ for all $i$. Throughout take $a=33/25$ and $b_*=7/4$.

**Lemma.** Let $u$ span $P_i$ and complete it to a basis with columns $e_1,e_2,e_3$ reported as labels $j_1,j_2,j_3$. The choice of labels may have repetitions. Some rotation of this basis, preserving its labels, increases surplus by at least
$$
 \sum_{l=1}^3
 \frac{|e_l^* A_{j_l}u|^2}{v(a s_i+b_*s_{j_l})}. \tag{1}
$$

To prove this define $C_l=h_{j_l i}I-A_{j_l}+A_i$, $M_l=v(s_i+s_{j_l})$, $d_l=v(a s_i+b_*s_{j_l})$. The binary bounds give $0\preceq C_l\preceq M_l I$. For fixed labels, changes in surplus are exactly changes in $\sum e_l^*C_l e_l$, because the trace of $A_i$ across a basis is fixed.

Let $g_l=e_l^*C_l u=-e_l^* A_{j_l}u$. If these all vanish there is nothing to prove. Otherwise normalize $(g_l/d_l)_l$ to a unit vector $z$, put $w=\sum z_l e_l$,
$$
 B=\sum\overline{z_l}g_l>0,\qquad
 Q=\operatorname{Re}\sum\overline{z_l}e_l^*C_l w .
$$
Rotate $u$ to $\cos\theta\,u-\sin\theta\,w$ and $w$ to $\sin\theta\,u+\cos\theta\,w$. The change in $e_l$ is $\overline{z_l}(\sin\theta\,u+(\cos\theta-1)w)$. Dropping positive quadratic terms in these changes gives a gain of at least $2(B\sin\theta+Q(\cos\theta-1))$. Optimize the angle to obtain $2B^2/(\sqrt{Q^2+B^2}+Q)$.

For any real $\lambda^2+\mu^2=1$, use $\|C_l-M_l I/2\|\le M_l/2$ on the unit vector $\lambda w+\mu u$. With $t_l=|z_l|$ this gives
$$
 \lambda Q+\mu B\le \tfrac12\sum_l M_l(\lambda t_l^2+t_l)
 \le \tfrac12\sum_l M_l(t_l^2+t_l)\le\sum_l d_l t_l^2. \tag{2}
$$
This bounds both the square root and $Q$. Hence the gain is at least $B^2/\sum d_l t_l^2=\sum |g_l|^2/d_l$, proving (1).

For the last inequality of (2), divide by $vm$. It is affine in the four normalized prices, so check the endpoints $1,R=23/3$. Let the pivot price be $p$, and let $k$ of the other prices equal $R$. Write $x$ for their sum of $t_l^2$. Cauchy reduces the claim to
$$
 \frac{(p+R)(x+\sqrt{kx})+(p+1)(1-x+\sqrt{(3-k)(1-x)})}{2}
 \le a p+b_*(Rx+1-x).
$$
For $k=0,3$ use $x=0,1$ respectively and $\sqrt3<17321/10000$. For $k=1,2$ use $\sqrt y\le (r+y/r)/2$ on the two square roots and check the endpoints of the resulting affine function in $x$. The four pairs of rational $r$ values and all checks are in **angular_bound** in [verify4.py](verify4.py). The least slack on those eight tangent checks is $253883009/28151400000$.

## 2. Only marginal effects are needed

Set $x_{ij}=\operatorname{tr}P_iP_j$, $a_{ji}=\operatorname{tr}A_jP_i$, $Q_i=I-P_i$. On $Q_i$ run the qutrit simulator for $4p_jQ_iP_jQ_i$ at $v_3=763/1000$, with $b=(1-v_3)/3$ and $K=v_3+b=421/500$. It produces effects
$$
 E_j=4p_j\{v_3 Q_iP_jQ_i+b(1-x_{ij})Q_i\}.
$$
Apply (1) after observing the basis and labels. For each fixed label $j$, the mean sum of its numerators is $u^*A_j E_j A_j u$. Since $P_j A_j=0$, the first term is $4p_j v_3 x_{ij}a_{ji}^2$. For the second, apply Cauchy to $a_{ji}=u^*A_j(I-P_j)u$ to get $(1-x_{ij})u^*A_j^2 u\ge a_{ji}^2$. Thus
$$
 u^*A_j E_j A_j u\ge4p_j K x_{ij}a_{ji}^2 .
$$
This also holds for coincident rays. Neither independence of the three labels nor a special realization of the qutrit simulator was used.

Write $c=7/50$, $\rho=c^2/v$, $q=1-2c/v$, $d_a=K\rho a$, $d_b=K\rho b_*$. Bound $a_{ji}^2/D\ge2c a_{ji}-c^2D$ for $D=a s_i+b_*s_j$. Adding this gain to the planted surplus in [the baseline lift](../ququart-baseline-lift/Result.md) gives the lower bound
$$
 \widetilde\Gamma_i=[\alpha-d_a(1-4p_i)]s_i
 +4\sum_{j\ne i}p_j\{[(\alpha-b)(1-x_{ij})-d_b x_{ij}]s_j
 +(b-qKx_{ij})a_{ji}\}. \tag{3}
$$
Here $4\sum_{j\ne i}p_j x_{ij}=1-4p_i$. For $\Theta=4\sum p_ip_jx_{ij}a_{ji}$, averaging (3) gives
$$
 K^{-1}\sum p_i\widetilde\Gamma_i=1-v/K-q\Theta
 -(a+b_*)\rho\sum p_i(1-4p_i)s_i . \tag{4}
$$
All these quantities must be negative under failure.

## 3. Exact combination with the ternary strategy

Use [the 0.608 proof](../ququart-spare-adaptive/Result.md), including its coefficients, spare rule, pair domain and interpolation. The small-trace tail now uses $m_0=17/50$, $A=119/1000$, $B=148/10000$, $r=14/5$ and has surplus at least $58391/5415000$. For the other bands the only changes are the replacements of $\Gamma_i$ and the global average by (3) and (4).

* In the row inequality replace $\lambda_i\alpha s_i$ by $\lambda_i[\alpha-d_a(1-4p_i)]s_i$. Replace $\gamma(1-v/K)$ by $\gamma[1-v/K-(a+b_*)\rho(1-4p_i)s_i]$.
* In the pair contribution for pivot $i$ replace $(\alpha-b)(1-x)s_j$ by $[(\alpha-b)(1-x)-d_bx]s_j$. Multiply both the $K x$ and global $\gamma x$ terms by $q$. Do the same at pivot $j$.

The row degree is still at most $(3,2)$. The pair functions are still affine separately in each of the price and probability coordinates at fixed $x,y,z$. As before, the nonnegative coefficients of the strategies and the positive summed surplus contradict failure. The [exact verifier](verify4.py) applies these replacements, checks the angular lemma at each table's visibility and verifies the row and pair inequalities over all admitted cells. The archive checks uninterrupted coverage of the minimum trace from $17/50$ through one. This proves the theorem.

## Floating discovery and limitations

[geometry.py](geometry.py) independently evaluates the actual simultaneous rotation on 4,996 accepted samples and checks the marginal and summation identities on 195 frames ([log](geometry.log)). This is a regression test. The proof uses (1)–(4) and the rational replay.

Rotating a single uniformly sampled complementary column gives the weaker denominator $3v(s_i+s_j)$ by the two-dimensional eigenvalue gap. In the [one-column LP](scout.log) some tests at 0.615 already had negative margins. The [joint search with symmetric price coefficients](joint2.log) cleared the six sampled bands at 0.620 but missed some at 0.625. The asymmetric coefficients of (2) also left negative margins at 0.625 in [two-cent bands](new.log) and [narrower bands](fine.log). Negative LP margins have no implication for the full conjecture. The [candidate generation log](bands.log) records the successful 0.620 cover.

Reproduce discovery with NumPy, SciPy and highspy. A different solver can return different tables. Only the exact verifier accepts certificates.

~~~sh
python geometry.py
python angles.py
python opt.py
sed 's/from fit4 import/from oneturn import/' scout.py | python -u - .615 .62 .625 .63
sed 's/from fit4 import/from equal import/' scout.py | ROT=.225 python -u - .625 .63 .62
python -u deep.py .625 .15 .165 .14
python -u fine.py .625 .14 .132
ROT=.14 python -u make.py .62 fresh mid,top,low
~~~
