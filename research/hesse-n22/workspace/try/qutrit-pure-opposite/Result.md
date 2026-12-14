# The sharp qutrit pure-cost bound for any finite support

**Exact, computer-assisted.** Let $Z_i$ be pure qutrit projectors whose convex hull contains a state of purity at most $1/2$. For any nonnegative prices $s_i$ there is an orthonormal basis of projectors $R_j$ and labels $i(j)$, possibly repeated, such that
$$
 \sum_j s_{i(j)}\operatorname{tr}(Z_{i(j)}R_j)
 \le \frac{1-U}{3}\sum_j s_{i(j)},\qquad U=2\sqrt2/3.
$$
This is sharp. The four unit-price tetrahedral qubit states in a plane attain equality by [the face argument, §5](../qutrit-pure-triple-sharp/Result.md). The [previous unrestricted pure bound](../qutrit-pure-volume-correlation/Result.md) was .9391 and the sharp bound was known through five directions.

For N22 suppose $A_i E_i=0$, with positive semidefinite costs and a resolving POVM. Use a largest eigenprojector $Z_i$ of each nonzero cost and write its eigenvalues as $s_i(1-\epsilon_i),s_i\epsilon_i,0$. The [minimum-purity argument](../qutrit-pure-triple-sharp/Result.md) gives the hypothesis. For any $V\le U$, if every $\epsilon_i\le(U-V)/(1+2U)$, the contact inequality at $V$ follows by applying the theorem with prices $s_i(1-2\epsilon_i)$ and using $A_i\preceq s_i[(1-2\epsilon_i)Z_i+\epsilon_i I]$. A zero cost wins by constant assignment. At $V=.79313$ one may use $14967/288560$. This does not resolve general mixed costs or raise the unrestricted N22 bound.

## Change of sampling weights

Assume strict failure. Draw three directions independently from a minimum-purity mixture $\rho$. Use $x_i$ for the squared overlap of the two directions **opposite** slot $i$, $S=\sum x_i$, $d=3-S$ and $D$ for the Gram determinant. By the [pair and three-slot tests, §1](../qutrit-pure-triple-sharp/Result.md), $x_i>1/9$ and $d+\sqrt{12(1-U)D}<2$. In particular $S\ge1$ and $4x_1x_2x_3\ge(S-1)^2$ by the Gram expansion.

In each sampled triple introduce a second law, with masses $q_i/3$ where
$$
 q_i=1+x_i-S/3,\quad V_0=\sum_i(q_i-1)^2,\quad
 L=(\sum_i\sqrt{q_i})^2/9.
$$
Thus the slot facing the most nearly parallel pair receives the most weight. These masses are used only inside the three-slot test. They do not change the outer independent sampling. If $T=\sum q_i Z_i/3$ on those slots and $H$ is the squared positive part of the largest square root eigenvalue minus the other two square roots, failure implies $H>(1-U)L$. Use $(1-H)^2/4=e_2(T)+2\sqrt{H\det T}$ from that test, where $e_2$ is the second elementary symmetric function. This gives
$$
 \sum_{\rm cyclic}(1-x_i)q_j q_k + \sqrt{12(1-U)L D q_1q_2q_3}
 < \tfrac94(1-(1-U)L)^2 .
$$
Here $q_i\ge11/27$, $q_i+q_j\ge38/27$, so $q_iq_j\ge11/27$ and $(\sqrt{q_i}+\sqrt{q_j})^2>7/3$. Hence $1-L=\sum_{i<j}(\sqrt{q_i}-\sqrt{q_j})^2/9\le V_0/7$. The right side exceeds 2 by at most $\tfrac92(1-U)V_0/7\le V_0/25$. With $L_0=1-V_0/7>0$ (each deviation is at most $16/27$), put
$$
 H_0=2+V_0/25-\sum_{\rm cyclic}(1-x_i)q_j q_k .
$$
Thus $H_0\ge0$ and $.828^2 L_0 q_1q_2q_3 D\le H_0^2$.

## Local polynomial

Use the following integer coefficients.
$$
 g(x)=4875x-10924x^2+10595x^3-3827x^4,
 \quad C=1000+7900(d-1.74),
$$
$$
 R=2895-1752d-\sum_i[g(x_i)(S-x_i-1)+231x_i^2].
$$
On the cube $[1/9,1]^3$ subject to the three nonnegative constraints $S-1,4x_1x_2x_3-(S-1)^2,H_0$, [triples.py](triples.py) verifies $R\ge0$ and either $C\le0$ or
$$
 .828^2 R L_0 q_1q_2q_3-C H_0^2\ge0 .
$$
Consequently $CD\le R$. Also $g\le800$. The verifier changes power coefficients to tensor Bernstein coefficients one axis at a time using $t^j=\sum_r {r\choose j}/{n\choose j}\,B_{r,n}(t)$, clearing positive denominators. Each split bisects the leading axis by de Casteljau with a common power of two and rotates axes. A negative maximum excludes a box for a required constraint. Nonnegative minima prove the indicated signs. [Audit](audit.py) checks net evaluation on an asymmetric polynomial and the identities below.

## Taking expectations

Write $t=\operatorname{tr}\rho^2=1/2-f$, $\Delta=\det\rho$ and $m=\mathbb E x_i^2$. The active equations $\operatorname{tr}\rho Z_i=t$ give $\mathbb E[S-x_i-1\mid\text{opposite pair}]=-2f$. Thus
$$
 \mathbb E R\le2895-1752(1.5+3f)+4800f-693m .
$$
Use [the determinant correlation proof, §§1–3](../qutrit-pure-volume-correlation/Result.md) with its **five-direction row constants** $B=.341,H_4=.43$ for the small subsets only. The sharp four-direction result handles support at most four and balanced plane states. The scalar state wins by $\mathbb E d=2$. Otherwise reduce the active support to at most eight by the two trace equations. With $b$ the middle eigenvalue, the small-subset and projection arguments give
$$
 1/6\le b<.43,\quad b\ge .341\implies
 f>(.5-b)(1-2B+1.5B(.5-b))/(1-B).
$$
The [distinct-draw bound](../qutrit-pure-correlation-replay/Result.md) gives $0\le f\le1/8$. The correlation and Jensen estimates use support eight, with $k=13.5-3f/\Delta$ and $J=7/4+7f/2-(1-6f)/(8k)$,
$$
 \Delta=b((1/2-b)^2+f/2),\quad
 \mathbb E D=6\Delta,\quad
 \mathbb E[Dd]\ge6\Delta J,\quad
 J+.828\sqrt{6\Delta\cdot32/21}<2.
$$
The checker verifies $k>0$ before using these bounds.

For the additional moment, use $M=\mathbb E Z^{\otimes2}$, so $m=\operatorname{tr}M^2$. In the eigenbasis of $\rho$ with eigenvalues $\lambda=(a,b,c)$, the diagonals of the active rays lie on $\lambda+\mathbb R h$, $h=(b-c,c-a,a-b)$. As in the correlation proof, discarding the off-diagonal entries of $M$ in the symmetric basis gives
$$
 m\ge\sum_{ij}(2-\delta_{ij})(\lambda_i\lambda_j+s h_i h_j)^2
 \ge 1-4e-4\Delta+6e^2-\frac{(6\Delta-2e^2)^2}{6(1-3e)^2},
$$
where $s$ is the variance of the line coordinate, $e=(1-t)/2$. The second step minimizes the quadratic on the full real line. Its three coefficients are checked by degree-four interpolation after $c=1-a-b$.

Finally [scalar.py](scalar.py) subdivides the two rectangles split at $B$. Each retained box either violates the Jensen estimate or gives
$$
 6\Delta(1000+7900(J-1.74))>2895-1752(1.5+3f)+4800f-693m,
$$
contradicting $\mathbb E[CD]\le\mathbb E R$. The interval for $\Delta$ uses the monotone decrease of $b(.5-b)^2$ on the indicated range. All decimals in the proof stand for rationals.

## Replay

Run `sh replay.sh` here with Python 3.10+ and the sibling correlation directory present. [Exact log](proof.log). The first block replays the prior bounds including the small-subset constants. The final blocks are the new proof. Analytic reductions are not proof-assistant formalized.

**Floating discovery only.** [Grid LP](discover.py) and [output](discovery.log), run with `python3 discover.py` using NumPy and SciPy. Its dual guided the choice of $g,R,C$. No solver results are assumed by the replay.
