# Residual prices after retaining three of six contacts

**Exact necessary conditions and floating exploration.** Work at $V=0.79313$ with $\alpha=(1-V)/3$. Let $\sum_{i=1}^6 a_i P_i=I$, $P_i=q_iq_i^*$, $A_i\succeq0$, $A_i q_i=0$ and $s_i=\operatorname{tr}A_i$. Suppose all labelled bases have strictly positive shifted loss. We use $a_i>0.1295$ and $\sum a_i^2s_i<0.55\sum a_is_i$ from [deletion](../qutrit-six-filter-cuts/Result.md) and the [weighted cost moment theorem](../qutrit-six-cost-moment/Result.md). Labels with price zero cannot occur. Normalize $S=\sum s_i=2$. Define $K=\sum a_i s_iP_i$.

## Exact compression

Take any three indices $J$, write $R=I-\sum_{i\in J}a_iP_i$ and $Z=\sqrt R$. The three remaining columns $\sqrt{a_j}q_j$ form a square matrix $T$ with $TT^*=R$. A singular value decomposition gives $T=ZU$ with $U$ unitary even when $R$ is singular. Let $u_j$ be the corresponding columns of $U$. Then
$$
 B=\sum_{j\notin J}s_j[u_j],\quad
 K=\sum_{i\in J} a_i s_i P_i+ZBZ,\quad
 S=\sum_{i\in J}s_i+\operatorname{tr}B,\qquad
 \operatorname{tr}(RB)=\sum_{j\notin J} a_j s_j .
$$

Write $b=\operatorname{tr}B$, $r=\operatorname{tr}(RB)$ and $m=\min_i s_i$. Binary assignments give $s_i\le c m$ with $c=1/\alpha-2$, hence $m I\preceq B\preceq c m I$. The [local game](../qutrit-matrix-game-six/Result.md) gives the constraints on the selected costs. Evaluating the binary inequality with $j$ assigned once and $i$ twice on $q_j$, multiplying by $a_j$ and summing outside $J$ gives
$$
 \operatorname{tr}(RA_i)+\alpha r\le (V+\alpha)s_i\operatorname{tr}R.
$$
We also have $0.1295 b\le r\le b$, $\operatorname{tr}K\le0.55 S$ and
$$
 r^2\le b\left(0.55\operatorname{tr}K-\sum_{i\in J}a_i^2s_i\right)
$$
by Cauchy applied to the prices. Finally use $U$ as a trial basis for the three absent labels. For any real $h$,
$$
 \alpha b<\sum_{j\notin J}u_j^*A_j u_j
 =\sum_{j\notin J}u_j^*(I-hZ)A_j(I-hZ)u_j
 \le b-2h\operatorname{tr}(ZB)+h^2r ,
$$
since $A_jZu_j=0$ and $A_j\preceq s_j I$. Minimizing gives $(\operatorname{tr}(ZB))^2\le(1-\alpha)br$. Both quadratic bounds have second-order cone descriptions.

## Conditional identities

For a fixed ordered pair $i,j$ and uniform completion $k$ among the other four indices, each of the following has expectation zero.
$$
 a_kP_k-\frac{I-a_iP_i-a_jP_j}4,\quad
 a_ks_kP_k-\frac{K-a_is_iP_i-a_js_jP_j}4,\quad
 s_k-\frac{S-s_i-s_j}4 .
$$
The first can be contracted against any matrix built from the given pair and the global $K$, or multiplied by the global $S,m,\operatorname{tr}K$. [residual.py](residual.py) uses a finite list together with the earlier [distinct triple channels](../qutrit-matrix-distinct-six/Result.md). [validate.py](validate.py) reconstructs the omitted unitary for eight actual frames and checks cancellation of all 420 new channels with independent price and minimum variables. [Output](validate.log).

Uniform sampling of distinct triples has the exact further property
$$
 \mathbb E\sum_{i\in J} f(s_i)=\mathbb E\operatorname{tr} f(B)
$$
for any real function of the prices, since complements are equally likely. The numerical fit does not impose this for general $f$.

## Numerical outcome

The [small fit](brief.log) lost its margin after eight rounds. The [higher-degree fit](rich.log) reached the stopping tolerance at round 62. Its finite dual averages of the last two sides at $f(s)=s^2$ are about 0.475 and 0.680. This is inconsistent with complete frames. See the [sorted price extension](../qutrit-residual-ranks-six/Result.md) for all commands and its own negative result. No upper bound on visibility follows.
