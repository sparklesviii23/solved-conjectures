# A random flag representation for the three binary classes

The original matroid has marked plane $U$ and no ordinary points of $U$. Write $L=V/U$ of dimension $k$, assume its projected ordinary columns span, and write $\bar x$ for the image of $x$. Merge coincident projected columns for the unmarked counts $B,V_1,V_2$ of [the signed cycle note](lifts.md). Thus $B=I>0$. Keep their original labels and weights $w_x$ for the random experiment below.

## Two moments

Choose an ordered list $F=(x_1,\ldots,x_k)$ of ordinary columns forming a basis in projection, with probability $\prod_t w_{x_t}/(k!B)$. Independently choose $k$ uniform points on $[0,1]$ and sort them as $0<u_1<\cdots<u_k<1$. Put $u_{k+1}=1$. Let $H_t$ be the span of the first $t$ projected columns. For every ordinary $y$ put
$$
t(y)=\min\{t:\bar y\in H_t\},\qquad
b(y)=y+\sum_{j:\,\bar x_j\text{ used to represent }\bar y}\! x_j\ \in U.
$$
Define random variables
$$
D_i=\sum_{y:\, b(y)=i} w_y(1-u_{t(y)})\quad(i\in U),\qquad M=\sum_{i\in U}D_i .
$$

Then the masses of the original middle classes and upper bases obey
$$
A_i/B=\mathbb E D_i\quad(i\ne0),\qquad
S/B=\mathbb E\sum_{\{i,j\}\subset U\setminus\{0\},\ i\ne j} D_i D_j. \tag{1}
$$
The pair sum is unordered. In particular with $z=e+f$ the ordinary marked odds ratio is
$$
\frac{\mathbb E[(D_e+D_z)(D_f+D_z)-D_z^2]}
{\mathbb E[D_e+D_z]\,\mathbb E[D_f+D_z]}.
$$
The unmarked counts obey
$$V_1/B=\mathbb E M,\qquad V_2/B=\tfrac12\mathbb E M^2.$$

To verify these formulas, consider weighted lists of length $k+j$ spanning in projection, with $j=1,2$. Assign independent uniform times and scan in increasing order, retaining the columns which increase projected rank. The retained columns are a basis. For a prescribed ordered retained basis and its times, each other column $y$ must be assigned a time after $u_{t(y)}$, a set of length $1-u_{t(y)}$. This is necessary and sufficient for exactly the prescribed basis to be retained. There are $(k+j)!/j!$ assignments of the ordered retained basis to original list positions. After dividing by $(k+j)!$ and integrating its ordered times we obtain $B/j!$ times the indicated expectation. The residuals of the remaining entries span precisely the intersection of the list span with $U$. Independence upstairs requires a nonzero residual for one remaining entry or distinct nonzero residuals for two. This yields (1) with the two possible orders of each pair. The successful list counts equal set counts because independent lists have no repetitions.

## A sign inequality for each direction

Fix one nontrivial character $\chi:U\to\{1,-1\}$ with kernel $\{0,i\}$. Put $G=\sum_j\chi(j)D_j$. Then
$$
\mathbb E G\ge0,\qquad
0\le \mathbb E G^2\le \mathbb E[MG]. \tag{2}
$$
Here the middle term is the expectation of the square. In fact (2) holds conditionally on the entire projected flag $(H_t)$ and all the times.

Indeed, conditional on this flag and the times, the retained $x_t$ are independent draws with weights proportional to $w_x$ in layers $H_t\setminus H_{t-1}$ of projected points. All choices of one column per layer give that flag. Write $W_t$ for the weight in layer $t$ and $c_t=(1-u_t)W_t$, so $M=\sum_t c_t$ is fixed. Before revealing $x_t$ choose any representative $y_t$ of that layer. For each $y$ in the layer define a sign $a_y$ by applying $\chi$ to the residual of $y+y_t$ after eliminating its projection with $x_1,\ldots,x_{t-1}$. These signs need only the past. Since the field is binary, $\chi(b(y))=a_y a_{x_t}$. Write $q_t=\sum_{y\,\mathrm{in\ layer}\ t} w_y a_y/W_t$. Thus
$$
G=\sum_t c_t Z_t,\qquad Z_t=q_t a_{x_t},\qquad
\mathbb E[Z_t\mid\mathrm{past}]=q_t^2=Z_t^2.
$$
Linearity proves the first inequality and the identity
$$
\mathbb E[MG-G^2\mid\mathrm{flag,times}]
=\sum_{s<t} c_s c_t\,\mathbb E[(Z_s-Z_t)^2\mid\mathrm{flag,times}].
$$
In particular this proves the second inequality without a sign assumption on the individual $Z_t$.

For the lift modulo $i$ the signed cycle counts of the previous note satisfy
$$
T_1=B\,\mathbb E G,\qquad T_2=B\,\mathbb E[2MG+G^2]/2 .
$$
Indeed, the one or two rejected entries generate the cycle space by their fundamental cycles against $F$. For two rejected entries the sign on the third nonempty cycle is the product of those on the first two. Thus (2) supplies a second proof of both signed cycle inequalities.

## Detecting exact lift symmetry

Equality $\mathbb E G=0$ holds precisely if the total signed imbalance is zero over **each** nonzero projected point in $L$, meaning that the two values of the lift bit modulo $i$ have equal weights there. In fact, for the first layer the possible flags begin with every positive-weight projected point, and $c_1 q_1^2$ has mean zero only if the corresponding bit imbalance vanishes. Conversely all the layer means $q_t$ then vanish by grouping columns according to their projections.

If $P_i$ denotes the mass of ordinary sets completed to a basis by $i$ alone, then
$$
V_1-2P_i=B\,\mathbb E G\ge0.
$$
Saturation for two different directions $i,j$ is equivalent to invariance of all the ordinary weights under translation by $i+j$. Indeed, at each projected point this says that two of the three nonconstant Fourier coefficients of its four lift weights vanish. In coordinates $0,i,j,i+j$, the two conditions say the first and fourth weights agree and the second and third agree. The balanced lift theorem therefore applies, giving odds at most one for the pair $i,j$ and $8/7$ for all pairs.

The remaining question is quantitative when the inequalities in (2) have slack. The individual character inequalities do not by themselves establish the joint bound in (1).

Run `python3 -IS lifts_check.py` for direct integer checks of the list counts, the random moment formulas and the sign inequalities on 942 weighted examples with spanning projections. The checker integrates the times exactly using the first two moments of the uniform spacings.

## One balanced projection suffices for the sharp upper bound

**Theorem.** Suppose that after projecting the ordinary points modulo one mark $j$, the two possible lifts of each nonzero point of $L$ have equal total weights. Then the $8/7$ conjecture holds for the pair of $j$ and either other direction $i$ of the marked plane. If the odds equal $8/7$, the rank is five and the weighted example is the extremal spike of [the small-rank theorem](small-ranks.md), up to loops and splitting parallel weights.

In the notation above the hypothesis is precisely $P_j=V_1/2$. Average the ordinary weights over translation by $i$. This preserves the projection modulo $i$ and hence $P_i$, as well as $B$. It also preserves $P_j$ because the new weights again give a uniform bit modulo $j$. For $S$, view the original ordinary points as a one-bit lift of the points modulo $i$. Its basis count is at most half the one-excess spanning count of the latter points by the first signed cycle inequality. The averaging attains this upper bound. Thus the original odds do not exceed those of the averaged example. By the [balanced binary lift theorem](lifts.md), these are at most $8/7$.

At equality the averaged weights were already the original weights. Indeed the signed one-cycle cost for the lift from the points modulo $i$ has to vanish, and the zero-cost characterization above applies to any one-bit lift, using the same flag proof with signs. Thus every ordinary point occurs in a pair of equal weights differing by $i$.

The two smaller middle classes have equal weights, so the sharp calculation in [the exchange note](fibers.md) forces equality in the scalar inequality and $r_i=3/5$ with the other two parameters $1/5$. To see why scalar equality is necessary, strictly reducing all three positive normalized masses by the same factor strictly increases the odds. If one class is absent then the scalar inequality already gives odds at most one. Normalize $I=S$ by rescaling all ordinary weights. For each ordinary point $x$, the formulas in the paired-column argument of that note give
$$
a_x=\frac{w_x r_i}{1+r_i}=3w_x/8,\qquad
s_x=\frac{w_x(1-r_i)}{2(1+r_i)}=w_x/8.
$$
Here $a_x$ is lower-set inclusion probability and $s_x$ is half the difference between upper and lower inclusion probabilities. Their sums are respectively $k$ and $1$, so $k=3$. The original rank is five, and the exact rank-five equality characterization applies.

As in the balanced binary lift theorem, arbitrary ordinary weights on the plane can be reinserted. For a strict ratio above one, addition of a positive-weight nonzero plane point strictly increases the slack $8P_iP_j-7IS$ whenever $I,P_i,P_j>0$, so no such point occurs at equality.
