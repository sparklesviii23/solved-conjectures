# Sharp directional bound from the overlap sum of one qutrit triple

**Exact theorem.** For three unit columns $v_i$ put $P_i=[v_i]$, $Q_i=I-P_i$ and $S=\sum_{i<j}\operatorname{tr}(P_iP_j)$. Use
$$
 20687/300000\le a\le .068958,\qquad
 \sqrt{(1-a)(1+r_*)}-\sqrt{1-r_*}=2\sqrt a,\quad B=r_*^2 .
$$
Here $r_*$ is the unique root in $(0,1)$, with $.297382<B<.297388$ throughout the interval.

If $S\le B$, a mixture of **at most two ordered bases** has mean column projectors $R_i$ satisfying
$$
 \boxed{Q_iR_iQ_i\preceq a Q_i\quad(i=1,2,3).} \tag{1}
$$
This threshold on $S$ is sharp. For every larger cutoff there is a triple within it that fails (1), even allowing arbitrary positive trace-one effects summing to identity. The [earlier single-basis bound](../qutrit-determinant-columns/Result.md) in this range is $4a(1-a)$, about .25681.

**N22 consequence for clustered rays.** Let $\sum p_iP_i=I/3$ be any finite resolving qutrit frame. For three iid draws with Gram determinant $D$, elementary conditioning gives $\mathbb E D=2/9$ and $\mathbb E DS=1/6-\nu$, where $\nu=\mathbb E(\operatorname{tr}P_iP_j)^2-1/6$. Indeed $\mathbb E[D\mid i,j]=(1-\operatorname{tr}P_iP_j)/3$. If
$$
 \boxed{\nu\ge .100582}
$$
then $(9/2)(1/6-\nu)<B$ at $a=20687/300000$. Select a triple of positive determinant with $S\le B$. For **any** complementary costs $A_i\succeq0,\ A_i P_i=0$, (1) gives $\sum_i\operatorname{tr}A_iR_i\le a\sum_i\operatorname{tr}A_i$ on that triple. At least one constituent basis attains this total inequality. Thus the unrestricted contact test succeeds at visibility $79313/100000>v_H$ in this region. The previous sufficient defect was about .1096. The defect condition concerns a potential separator's resolving contacts. It is not a classification of arbitrary input POVMs by their own frame defect.

## 1. Either a single basis works or a large pair exists

We show that if $S\le B$ and every squared pair overlap is less than .24, some basis has $|\langle v_i,u_i\rangle|^2\ge 1-a$ simultaneously. This implies (1).

If it fails, mix the Gram matrix with identity until the maximum minimum amplitude is exactly $\sqrt{1-a}$. Continuity follows from continuity of the positive square root and maximization over a compact set of unitaries. At the crossing the Gram matrix is positive definite, and all squared overlaps and their sum have only decreased.

Use the weighted polar reduction and equations (5)–(7) of the [three-ray proof](../qutrit-determinant-columns/Result.md). A boundary minimizer of the trace norm forces a squared pair overlap $4a(1-a)>.24$. For an interior minimizer put $u_i=\sqrt{1-w_i}$ with $w_i$ the normalized opposite squared magnitudes of its positive polar matrix. Write $h=\sqrt{\prod_i w_i/u_i^2}$, $t_0=\sqrt{a/(1-a)}$. The cited estimates give $0\le h\le1/\sqrt8$ and
$$
 S\ge a(1-a)(5+2\sqrt2 h-2t_0 Z+t_0^2(1-2h^2)),\quad
 Z=h\sum_{i\ne j}u_i/u_j\le1+(6-2\sqrt2)h .
$$
Using the last upper bound makes the lower bound a concave quadratic in $h$, strictly above $B$ on $[.1,1/\sqrt8]$ by both endpoints. Hence $h<.1$. If $\min u_i/\max u_i\ge1/5$, then $Z\le h(6+2(.8)^2/.2)$ by the ratio estimate in the cited proof. This time both endpoints of $[0,.1]$ give a contradiction. Thus some $u_i<1/5$, so $w_i>.96$. The pair opposite this index has squared overlap at least
$$
 a(1-a)\left(2\sqrt{w_i}-t_0\frac{1-w_i}{2\sqrt{w_i}}\right)^2>.24 .
$$
Indeed in the corresponding summand of (5), the two terms $\sqrt{w_i}(1/u_j+1/u_k)$ contribute at least $2\sqrt{w_i}$ and $\sqrt{w_jw_k}/(u_j u_k)\le(1-w_i)/(2\sqrt{w_i})$. This proves the alternative.

## 2. Two rotations for the large pair

Take a pair with squared overlap $r^2\ge .24$. After phasing, its unit vectors are $c e_+\pm d e_-$ with $c=\sqrt{(1+r)/2},\ d=\sqrt{(1-r)/2}$. Complete the plane with a flag vector $f$. Write the third ray in these coordinates, with squared amplitudes $x,y,1-x-y$. Set
$$
 q=B-r^2,\quad t=a-q,\quad p=\sqrt{1-t},\quad
 \lambda^2=(1/10+q/2)q/t .
$$
Then $0<t\le a$ and $0\le\lambda\le1$. The sum condition gives
$$
 (1+r)x+(1-r)y\le q. \tag{2}
$$

Choose a unit complex phase $\zeta$ so the components along $e_-$ and $\zeta f$ of the third ray are in phase. Either phase works if a component vanishes. Use $\eta=\zeta,-\zeta$ with probabilities $(1+\lambda)/2,(1-\lambda)/2$, respectively. The ordered basis is
$$
 u_\pm=(e_+\pm(p e_- -\sqrt t\,\eta f))/\sqrt2,\qquad
 u_3=\sqrt t\,e_-+p\,\eta f .
$$

### The first two columns

In their respective complementary planes the averaged compressions have diagonal entries $m/2,t/2$ and squared off-diagonal modulus $mt\lambda^2/4$, with $m=(pc-d)^2$. We claim $m\le 2a-q/5$. Indeed by definition $m(r_*)=2a$, and at fixed $a,B$,
$$
 m=1-t(1+r)/2-\sqrt{(1-t)(1-r^2)},\qquad
 \frac{dm}{d(r^2)}=-\frac{1+r}2-\frac{t}{4r}+\frac{2+z}{2\sqrt{1+z}},\qquad
 z=\frac{B-a}{1-r^2}.
$$
Here $z>.29$, so the last term exceeds $1.008$ by monotonicity. Since $.489<r<.545333$ the derivative exceeds $1/5$. Consequently
$$
 (2a-m)(2a-t)\ge (q/5)(a+q)\ge m(1/10+q/2)q=mt\lambda^2.
$$
This determinant condition proves both bounds in (1).

### The third column

It suffices to bound the trace of the compression. In the chosen phase it is
$$
 t+(1-t)x+(1-2t)y-2p\sqrt{t}\lambda\sqrt{y(1-x-y)}.
$$
This function is convex by concavity of the geometric mean. Check the three vertices of (2) in the nonnegative quadrant. The first two give $t$ and $t+(1-t)q/(1+r)$, at most $a$. At the last vertex the claim reduces, for $q>0$, to
$$
 (r-2t)^2\le4(1-t)(1-r-q)(1/10+q/2).
$$
The [rational check](verify.py) verifies this polynomial on 100 intervals over the full containing range of $r$, allowing all stated $a$. The zero case follows immediately. This proves (1).

## 3. Sharpness

For any $r>r_*$ sufficiently close to $r_*$ take the displayed pair and third ray $f$, so $S=r^2$. If (1) held with a balanced triple of positive effects, let $X,Y$ be the diagonal entries of $R_1+R_2$ along $e_+,e_-$. Then $X\le1$ and $Y\ge1-a$ by the third bound. Evaluate the first two costs on the unit plane directions perpendicular to their respective rays. Positivity and Cauchy–Schwarz lower bound their sum by
$$
 (c\sqrt{Y}-d\sqrt{X})^2\ge(c\sqrt{1-a}-d)^2>2a .
$$
This contradicts (1). The sharpness concerns one triple and all directional costs simultaneously. Label or price information could give a stronger frame theorem.

## Replay

~~~sh
python3 -IS ../qutrit-determinant-columns/criterion.py
python3 -IS verify.py
# Optional NumPy / SciPy / Clarabel check
. ./env.sh
python3 direct.py
~~~

[Earlier arithmetic](prior.log) · [new rational checks](proof.log) · [120,000 floating rotation tests and exploratory triple SDPs](direct.log).
