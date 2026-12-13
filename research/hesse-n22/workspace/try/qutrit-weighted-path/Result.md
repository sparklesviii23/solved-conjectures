# Arbitrary balanced phase distributions on two adjacent planes

**Exact theorem.** Replace the uniform roots of unity of the [two-orbit theorem](../qutrit-path-measurements/Result.md) by arbitrary finite probability distributions $(p_i,z_i)$ and $(q_j,w_j)$ on the unit circle, each of mean zero. In the notation of that theorem the outcomes are now

$$
 p_i [\sqrt B\,e_0+\bar z_i\sqrt T\,e_1],\qquad
 q_j [\sqrt U\,e_1+\bar w_j\sqrt D\,e_2],
$$

and the three axis remainders are unchanged. At each edge the polar angle is common to its labels. The depolarized POVM is projective-simulable at $v=199/250=0.796>v_H$. Classical postprocessings are allowed. The unrestricted conjecture remains open.

The regular phase theorem has a slightly better constant. The argument here removes its regular-spacing and equal-weight hypotheses.

## The equal-mass planar lemma

Identify complex numbers with two-dimensional real vectors. Write $J$ for counterclockwise rotation by $\pi/2$. Let $(p_i,z_i)$ be any finite probability distribution on unit directions with $\sum p_i z_i=0$. Fix

$$
 r=59/1000,\qquad P=\sqrt{1-r^2},\qquad \lambda=89/100.
$$

A trial chooses two labels $i,j$, possibly equal, and unit directions $u,v$ with $|u+v|=2r$. It assigns the mass-vector pairs $(1/2,u/2)$ and $(1/2,v/2)$ to those labels. There is a mixture with expected data $(p_i,\lambda p_i z_i)$ at every label.

### Dual conditions

The trial data form a compact set of total mass one. By separation it suffices to show
$$
 \sum_i p_i s_i\ge\lambda\sum_i p_i X_i\cdot z_i
$$
if the functional with coefficients $s_i,-X_i$ is nonnegative on all trials. Repeating a label gives $s_i\ge r|X_i|$. Strictly increase the prices by an arbitrarily small amount and take a limit at the end. Use $u=r e\pm PJe$ and $v=r e\mp PJe$, maximizing over the unit direction $e$ and applying both signs. Then
$$
 s_i+s_j>|r(X_i+X_j)\pm PJ(X_i-X_j)|.
$$
In particular the sum exceeds $P|X_i-X_j|$.

It is enough to find $T$ with $\lambda|X_i-T|\le s_i$ for all $i$, since the directions have mean zero. Otherwise minimize the coercive function $\max_i|X_i-T|/s_i$. At a minimizer put $R_i=|X_i-T|$, $N_i=(X_i-T)/R_i$ for the active indices. The origin belongs to the convex hull of these directions, since otherwise a small move along a strict separating direction decreases the maximum. Keep a minimal balanced subset of at most three active directions. Increase their prices to $\lambda R_i$ and restrict to their trials. Strict inequalities persist. Two antipodes would contradict $P>\lambda$. Thus there are three directions around the origin with successive gaps strictly less than $\pi$.

### Three directed pair tests

Let $2h_i$ be the gap opposite $N_i$ and put $a_i=\cos h_i$, $d_i=\sin h_i$. The half angles sum to $\pi$ and lie in $(0,\pi/2)$. Sort the $a_i$ increasingly and reflect the entire configuration if necessary so the index order is counterclockwise. Both signs were available. Normalize $R_0=1$ by scaling the configuration.

For cyclic $(i,j,k)$ set $S_i=R_j+R_k$ and $e_i=(R_j-R_k)/S_i$. The distance bound gives

$$
 P^2(1-a_i^2(1-e_i^2))<\lambda^2.
$$

Consequently $a_i>9/20$, since $P^2(1-(9/20)^2)>\lambda^2$. We have $a_0\le1/2$ and $a_2=d_0d_1-a_0a_1<3/5$. Therefore $|e_i|<\sqrt{1-(3/4)^2}<2/3$, giving all radius ratios in $(1/5,5)$.

Write $b_i=(N_j+N_k)/(2a_i)$, so $N_j=a_i b_i-d_i Jb_i$ and $N_k=a_i b_i+d_i Jb_i$. The plus sign in the directed test for $(j,k)$ gives
$$
 |2rT+C_i|<\lambda S_i,\qquad
 C_i=S_i(A_i b_i+B_i Jb_i),\qquad
 A_i=P d_i+r a_i,\quad B_i=e_i(P a_i-r d_i).
$$
The angle from $b_i$ to $b_j$ is $\pi-h_k$. Define $E_i=A_i^2+B_i^2-\lambda^2$ and
$$
 m_k=\frac{-a_k(A_iA_j+B_i B_j)+d_k(B_iA_j-A_iB_j)
 -(E_i S_i/S_j+E_j S_j/S_i)/2}{\lambda^2}.
$$

If the three disks intersect strictly, the symmetric matrix with diagonal 1 and entries $m_k$ in positions $i,j$ has strictly positive quadratic form on every nonzero nonnegative vector. Indeed
$$
 m_k=\frac{\lambda^2(S_i^2+S_j^2)-|C_i-C_j|^2}{2\lambda^2 S_i S_j}.
$$
Before division by the radii, the quadratic form evaluated at weights $y_i\ge0$ is
$$
 \left(\sum y_i\right)\sum_i y_i(\lambda^2 S_i^2-|C_i+2rT|^2)
 +\left|\sum_i y_i(C_i+2rT)\right|^2,
$$
which is positive.

Strict positivity is impossible if
$$
 1+m_0+m_1+m_2\le0,\qquad
 1+2m_0m_1m_2-\sum m_i^2\le0 .
$$
If any $m_i\le-1$ use the corresponding pair with equal weights. Otherwise each pair sum is negative and each $m_i<1$. Set the third variable to one and minimize in the first two. The first two variables are $(m_2m_0-m_1)/(1-m_2^2)$ and $(m_2m_1-m_0)/(1-m_2^2)$. Both are positive by the pair sums and $|m_i|<1$. The value is the determinant divided by $1-m_2^2$, hence nonpositive.

[equal.cpp](equal.cpp) excludes the remaining four-dimensional box. It uses [outward dyadic arithmetic](../qutrit-flagged-jung/dyadic.hpp). The starting intervals are $[9/20,1/2]$, $[9/20,3/5]$, $[1/5,5]$, $[1/5,5]$ for $a_0,a_1,R_1,R_2$. Each bisection includes both closed halves. Leaves violate the ordering, violate the strict distance bound, or satisfy both displayed nonpositive bounds. In the last test the code encloses each expression at the center plus the interval for its gradient on the box dotted with the box displacement, by the mean value theorem. The derivatives follow by interval automatic differentiation. Integer comparisons verify the square roots. The floating-point subdivision heuristic has no role in the leaf tests. An unresolved box is split or aborts the run. The two covers in [pair.log](pair.log) and [pair40.log](pair40.log) prove the planar lemma.

Two endpoints will also be used. At $r=0$ take $\lambda=\sqrt3/2$. The same minimizer argument gives $s_i+s_j>|X_i-X_j|$ for active labels. Some pair has angle at least $2\pi/3$, so the cosine rule gives $|X_i-X_j|\ge\sqrt3(R_i+R_j)/2$, a contradiction. At $r=1$ take $\lambda=1$ and repeat the sampled label with its own direction.

## Realization of the mixtures

Use the [previous proof](../qutrit-path-measurements/Result.md) for the group reduction, the two parameter domains, the diagonal coordinates of basis templates, the target coherences and the tangent envelope. Here a group with total diagonal $p$ and coherence $F$ must give its label $i$ its distribution weight times that diagonal and the $01$ entry $Fz_i$ times that weight. For the other group use the $12$ entry and $w_j$. The singleton gets the residual diagonal. A group coherence can be reduced independently by randomly replacing its label with a fresh draw from that group's distribution.

No template assigns all three columns to one group. For groups with at most one column each, take the indicated orthonormal columns and sample the two labels independently as applicable. Rotate the first and last rows independently to set the required phases. An unused endpoint phase, or an endpoint phase with zero prescribed coherence, is uniform on opposite signs. The zero first moments then cancel unwanted entries, including the $02$ entries. Completeness gives the singleton.

For a double assignment to the first group, let $(a,b,c)=\mathbf1-p$ be the third column's squared moduli, $A=\sqrt{ab}$ and $L=\sqrt{ab+c}$. If $L>0$, use the planar lemma at $r=A/L$. The exact checker restricts this ratio to $0,59/1000,1$. Use the first two entries of rows 0 and 1 with respective norms $\sqrt{1-a},\sqrt{1-b}$ and identical normalized squared moduli $(1/2,1/2)$. Set their two row products to $Lu/2,Lv/2$ for the sampled trial. Their sum has modulus $A$. Set the product in column 3 on these two rows to minus that sum. The rows can thus be made orthonormal, then completed by row 2. Each of the two assigned columns has squared moduli exactly $p/2$, including the last entry $(1-c)/2$. The expected label counts and coherences are therefore correct with $F=L\lambda$. For $L=0$ use the same equal split of the nonzero row, set the row products to zero and draw the labels independently.

If assigned to the second group, the third column receives an independent label. Use the free phase on row 2 to set its $12$ product to $\sqrt{bc}\,w_j$. This cancels unwanted entries on the first group by averaging that phase. On the third column, the mean $01$ product vanishes by the planar lemma and mean zero. When $b>0$, the $02$ product equals the $01$ product times the $12$ product divided by $b$ and also averages to zero for each second-group label. If $bc=0$ or the column goes to the singleton, use an independent uniform sign on row 2. Reverse coordinates and conjugate phase distributions for a double assignment to the second group.

## Replay

~~~sh
sh replay.sh
CXXFLAGS='-DPAIR_BITS=40 -DCHECK_INVARIANTS -fsanitize=undefined -fno-sanitize-recover=all' sh replay.sh
~~~

A C++20 compiler supporting signed 128-bit integers and standard Python suffice. The [certificate](valid.gz) uses the earlier format. [balanced.py](balanced.py) and [audit_equal.py](audit_equal.py) independently check the mixtures on [all vertices](valid.log) with [matching minima](second.log). Rounded down to ten places these are 0.7960369264 on 2981 end vertices and 0.7962017847 on 853 mid vertices. Only the equal-mass templates above are used.

## Negative results and floating-point discovery

A [different planar lemma](Split.md) allows unequal masses. It is valid as a mass and vector statement. Its attempted application at 0.7984 missed a diagonal constraint. A split of the first two rows with proportions $t,1-t$ leaves squared moduli $1-t(2-a-b)$ and $1-(1-t)(2-a-b)$ in row 2. The expected occurrence count then matters independently of the expected mass. The [old linear system](exact.log) and its [arithmetic check](audit.log) only concern this incomplete model. No 0.7984 theorem for irregular phases follows.

[Equal-mass numerical minimization](tilt.log) also shows why the regular orbit formula is unsafe as a general bound. A [directed-only test](ordered.log) was too weak. The proof uses the distance bound from both orientations as well. A [fixed grid](grid.log) missed the target before [pricing additional columns](restricted.log). The [final search](equal.log) used NumPy and SciPy. To repeat from this folder use

~~~sh
export PYTHONPATH=../qutrit-path-measurements
python tilt.py
python ordered.py
python grid.py
python restricted.py
python certify.py .890 .796
python3 -IS -c 'import gzip,pathlib;pathlib.Path("rebuild.gz").write_bytes(gzip.compress(pathlib.Path("equal.json").read_bytes(),mtime=0))'
python3 -IS balanced.py rebuild.gz
~~~
