# A refinement of the binary exchange bound by spans and representations

This strengthens the support estimate in [incidence.md](incidence.md). It retains information about the signed balancing variables in [McBee, equation (2)](https://hexagonmath.org/pdf/2612.01434v1). The result yields a necessary condition in every rank, including a rigidity statement at equality in McBee's scalar inequality. It does not show that the scalar inequality is tight at an arbitrary maximizer of the odds ratio.

## Tables of probabilities

Use the notation of the incidence note. The marks are independent with plane $U$, and $I,S>0$ denote the total product weights of lower and upper sets. The three nonzero directions of $U$ are indexed by $i$. For each intermediate set $B$ of type $i$, record two objects.

* $H(B)$ is the hyperplane spanned by $B$.
* $C(B)$ is the unique subset of $B$ summing to the direction $i$ over the binary field.

For $A_i>0$ let $\pi_i(H,C)$ be their joint distribution under product weights restricted to that type. Use superscripts $H,C$ for the two marginals. Define two further distributions $q_i^H,q_i^C$. The first is the law of the span of a lower set together with direction $i$. The second is the law of the unique subset representing $i$ inside an upper basis. In each case sample the indicated level by its own product weights.

A lower set contained in $B$ gives exactly $H(B)$ under the first map. An upper set containing $B$ gives exactly $C(B)$ under the second. Every $B$ extends to some upper basis and deleting any member of $C(B)$ yields a lower set. Thus the relevant denominators below are positive on the required supports.

Write $t=\sqrt{IS}$, $a_i=A_i/t$ and $r_i=a_i/(1+a_i)$. For $A_i>0$ define
$$
\frac{1}{h_i}=\min_{\sum v_{HC}=1}
\left(
\sum_{H,C}\frac{v_{HC}^2}{a_i\pi_i(H,C)}
+\frac12\sum_H\frac{v_H^2}{q_i^H(H)}
+\frac12\sum_C\frac{v_C^2}{q_i^C(C)}
\right).
$$
Here $v$ is a real signed array on the support of $\pi_i$, with row and column sums $v_H,v_C$. Terms with zero numerator and denominator are omitted. For an absent class set $h_i=0$. The objective is a positive definite quadratic form, so the minimum exists and is positive.

**Bound.** For the three nonzero directions,
$$h_1+h_2+h_3\ge1. \tag{1}$$

## Using all three classes at once

Here is a version of McBee's exchange identity that keeps all three directions. Work first with unit weights. Form lower and upper cliques on the union of **all** three intermediate classes. For real potentials $h_B$ let
$$
\alpha_{Dx}=\sigma/|Q_D|+\bar h_D-h_{D+x},\qquad
\beta_{Ey}=\tau/|Q_E|+h_{E-y}-\bar h_E
$$
at lower and upper incidences, where $\sigma^2=t/I$, $\tau^2=t/S$, $\sigma\tau=1$ and bars denote the clique means. Here $D$ is a lower set, $E$ is an upper basis, and $Q_D,Q_E$ are the respective cliques of intermediate sets adjacent by one insertion or deletion.

The balance equations
$$
W_B=\sigma\sum_{D+x=B}\alpha_{Dx}
=\tau\sum_{E-y=B}\beta_{Ey}
$$
have a solution. Indeed the graph on the middle sets connects any two in a common clique. The matrix acting on the potentials is, up to sign, a positive combination of the orthogonal projections that subtract the clique means. Its kernel is precisely the vectors constant on each graph component. To see consistency against this kernel, start with McBee's system on just two retained classes, which has a solution by [his Lemma 2 and Section 2](https://hexagonmath.org/pdf/2612.01434v1). Each lower and upper clique still has a retained member, by exchange. Extend those transfers by zero at the remaining incidences. These extended transfers have the same clique totals $\sigma,\tau$ as the desired transfers and satisfy balance everywhere. Thus in any full graph component, $\sigma^2$ times the number of lower cliques equals $\tau^2$ times the number of upper cliques. The inhomogeneous term has sum zero on every component. Symmetry gives solvability. The transfers extended by zero serve only to check consistency.

Write $m_{Di}$ and $n_{Ei}$ for the sums of the resulting $\alpha$ and $\beta$ in the respective class $i$ at each clique. For $D\subset E$ with $E=D+x+y$ both intermediates belong to the full family, in distinct classes. Indeed $D$ projects onto the quotient by $U$, and modulo its span the images of $x,y$ are independent. The potential equations give a common difference
$$
\Delta_{DE}=\alpha_{Dx}-\beta_{Ex}=\alpha_{Dy}-\beta_{Ey}.
$$
In the product expansion of $\sum_B W_B^2$ the two terms indexed by this interval add up to
$$
\alpha_{Dx}\beta_{Ey}+\alpha_{Dy}\beta_{Ex}
=\alpha_{Dx}\alpha_{Dy}+\beta_{Ex}\beta_{Ey}-\Delta_{DE}^2.
$$
In a lower clique the pairs from distinct classes are exactly these intervals, by the rank-two quotient. In an upper clique the same holds because removing $x,y$ leaves a lower set exactly when their two coordinate functionals on $U$ are independent, equivalently nonzero with distinct kernels. Summing yields
$$
t=\sum_B W_B^2+\tfrac12\sum_{D,i}m_{Di}^2
+\tfrac12\sum_{E,i}n_{Ei}^2+\sum_{D\subset E}\Delta_{DE}^2. \tag{2}
$$
There is no missing-intermediate term. In particular with $i(B)$ the type of $B$, the exact completion of squares is
$$
\begin{aligned}
t\left(\sum_i r_i-1\right)
&=\sum_B(W_B-1+r_{i(B)})^2+\sum_{D\subset E}\Delta_{DE}^2\\
&\quad+\tfrac12\sum_{D,i}(m_{Di}-\sigma r_i)^2
+\tfrac12\sum_{E,i}(n_{Ei}-\tau r_i)^2.
\end{aligned} \tag{3}
$$
To check the linear terms, use $\sigma\sum_D m_{Di}=\tau\sum_E n_{Ei}=\sum_{B:\,i(B)=i}W_B$ and $\sum_B W_B=t$.

## Proof of the bound

Let $L_i$ denote the sum of $W_B$ in type $i$, so $\sum_i L_i=t$.
Group these signed variables by $(H,C)$ and write the resulting sums as $u_{HC}$. For a lower set $D$, let $m_D$ be the sum of its signed lower transfers over class $i$. For an upper basis $E$, let $n_E$ be the corresponding class total of the upper transfers. McBee's balance equations give
$$
\sum_{D:\,\langle D,i\rangle=H} m_D=u_H/\sigma,\qquad
\sum_{E:\,C_i(E)=C} n_E=u_C/\tau,
$$
where $\sigma^2=t/I$, $\tau^2=t/S$ and $C_i(E)$ represents $i$ inside $E$. This uses the two incidence properties above. Cauchy–Schwarz within each group yields
$$
\sum_{B\text{ of type }i} W_B^2+
\frac12\sum_D m_D^2+\frac12\sum_E n_E^2
\ge \frac{L_i^2}{t h_i}.
$$
For $L_i\ne0$ this follows by using $v=u/L_i$ in the minimum. For $L_i=0$ the lower bound is zero, including for an absent class. Summing over all three directions and dropping only the swap costs in (2) gives
$$
t\ge\sum_i\frac{L_i^2}{t h_i}
\ge\frac{t}{h_1+h_2+h_3}.
$$
This is (1). For rational weights replicate the columns after common rescaling, and group representations by the underlying original subsets. Any independent subset uses at most one copy of each original element. Thus the maps and probability laws above descend exactly to the product-weighted ones. For positive real weights use continuity on the same support. In particular the minimum is continuous there by inversion of a positive definite matrix.

## Cost of a mismatch

Separate Cauchy–Schwarz in the three terms gives $h_i\le r_i$ with equality for a present class precisely when both marginals of $\pi_i$ equal their $q_i$ counterparts. The first term forces $v=\pi_i$, and the other two force the marginals. Restricting only by the support of $q_i$ giving available intermediate sets also recovers the support bound of the incidence note.

For a quantitative version, use
$$
D_i^H=\sum_H
\frac{(\pi_i^H(H)-q_i^H(H))^2}{r_i\pi_i^H(H)+(1-r_i)q_i^H(H)}
$$
and similarly $D_i^C$. Splitting the first term of the minimum in half and applying Cauchy–Schwarz first within rows, then across rows, gives a lower bound for the row half of $1/(2b_H)$, where
$$
b_H=\sum_H\frac{a_i\pi_i^H(H)q_i^H(H)}{a_i\pi_i^H(H)+q_i^H(H)}
=r_i-r_i^2(1-r_i)D_i^H.
$$
The last equality follows by expanding the numerator using the two probability totals. Use columns for the other half. The harmonic mean is at most the arithmetic mean, hence
$$
r_i-h_i\ge\tfrac12 r_i^2(1-r_i)(D_i^H+D_i^C).
$$
For a violation of $8/7$, the incidence note bounds $\sum r_i-1$ strictly below $1/69$. By (1), the sum of these discrepancy bounds over all present classes must then be less than $1/69$.

## Rigidity at scalar equality

Suppose all three classes are present and $\sum_i r_i=1$. Then (1) forces $h_i=r_i$ for every $i$, so the marginals agree. Fix an ordinary column $x$ of weight $w_x$. Write $p_i$ for the probability that adding $x$ to a random lower set gives type $i$, with insertion of an existing element disallowed. Write $b_i$ for the probability that deleting $x$ from a random upper basis gives type $i$. Put $P_i=w_x\sqrt{I/S}\,p_i$.

Deletion of $x$ from $B$ gives a lower set precisely when $x\in C(B)$, while addition to $B$ gives an upper basis precisely when $x\notin H(B)$. Consequently
$$
\frac{w_x I}{A_i}p_i=\pi_i^C(x\in C)
=q_i^C(x\in C)=\sum_{j\ne i} b_j,
$$
$$
\frac{S}{w_x A_i}b_i=\pi_i^H(x\notin H)
=q_i^H(x\notin H)=\sum_{j\ne i}p_j.
$$
The final sums follow because in a binary plane a nonzero coordinate functional vanishes on exactly one nonzero direction, and a nonzero vector lies in exactly one line.

Define the three-by-three matrix $M$ by $M_{ij}=a_i$ for $j\ne i$ and $M_{ii}=0$. The equations are $P=M b$ and $b=M P$. Since $M r=r$ and every entry of $M^2$ is positive, $P$ is a scalar multiple of $r$. Indeed, each $P_i/r_i$ is a strictly positive weighted average of all the ratios, so their maximum equals their minimum. It follows that $b=P$. In particular, conditional on successful insertion of $x$, the three direction probabilities are always $r_i$, independent of $x$.

Now suppose two ordinary vectors differ by direction $i$. For each lower set their residual vectors in $U$ after elimination of the lower set differ by $i$. The probability of residual direction $j$ for the first therefore equals that of the other direction $k\ne i,j$ for the second, and conversely. Neither column can have insertion probability zero, since otherwise the other would have deterministic nonzero residual. Thus $r_j=r_k$. If two distinct differences on the marked plane occur among ordinary vectors, all three $r_i$ are $1/3$, all $a_i$ are $1/2$, and the odds ratio is exactly one.

This final rigidity conclusion assumes scalar equality. General weighted inputs have a positive mismatch budget, and its control is the unresolved part of this approach.

## A consequence for two equal smaller classes

The scalar condition already suffices when the two smaller $A_i$ are equal. More generally, suppose $a_1,a_2,a_3$ are nonnegative, $\sum r_i\ge1$, and the two smallest $a_i$ are equal. Then every pair of marks on the plane has odds ratio at most $8/7$. Reduce all three $a_i$ by a common scale to get $\sum r_i=1$. This can only increase the odds ratio. Write $r$ for the largest $r_i$, so the three $a_i$ in decreasing order are
$$
a=\frac r{1-r},\qquad b=b'=\frac{1-r}{1+r}.
$$
The normalized denominators of the possible odds ratios are $(a+b)^2$ and $2b(a+b)$. The first is at least the second, and
$$
2b(a+b)-7/8=\frac{(5r-3)^2}{8(1+r)^2}.
$$

In particular, at scalar equality a pair of ordinary vectors differing by a direction with largest $A_i$ proves the target bound. The same applies in the dual representation, since the two extreme levels exchange roles and the three intermediate classes are permuted under complementation of bases with reciprocal weights. The requirement involving the largest class matters. For example $r_1=1/5$, $r_2=r_3=2/5$ gives $(a_1+a_2)(a_1+a_3)=121/144<7/8$ at the purely scalar level.

## Activity of a paired column at scalar equality

Assume all three classes are present and $\sum r_i=1$. Fix a column $x$, put $u_x=w_x\sqrt{I/S}$, and write $p(x),b(x)$ for the total successful insertion and deletion probabilities from the rigidity argument. That argument gives $p_i=p(x)r_i$ and $b_i=b(x)r_i$ with $b(x)=u_x p(x)$. In the intermediate distribution of any type $j$, the events $x\in C(B)$ and $x\notin H(B)$ are disjoint, so
$$
(1-r_j)(p(x)+b(x))\le1. \tag{4}
$$
This uses the two marginal identities above.

Suppose $x+y=i$ for a second ordinary column $y$ and direction $i$ in the marked plane. Write $r=r_i$. The other two $r_j$ are equal. Translating the residual of $x$ by $i$ gives that of $y$, so $p(x)=p(y)$ by comparing the other two labels. The probability of residual zero for $y$ equals that of residual $i$ for $x$. Hence $p(x)=1/(1+r)$, and (4) gives
$$
u_x\le \frac{r+\min_j r_j}{1-\min_j r_j}.
$$

There is also an exact inclusion formula. In any upper basis containing $x,y$ the representative of $i$ is $\{x,y\}$. Each class occurs among the possible deletions by equality of the marginals, since $q_j^C$ is supported on the intermediate representatives. More explicitly, for any upper basis $E$ and direction $j$, $C_j(E)$ must be contained in some intermediate set of type $j$, so its span intersects $U$ in exactly $j$. If a deletion class were absent, two of the three coordinate supports representing the directions on $E$ would be disjoint, and the remaining support would contain both of those. This is impossible. In particular $x,y$ have distinct nonzero coordinate functionals on $U$ in the upper basis, because these two elements are the entire support representing $i$.

Thus deleting $x,y$ leaves a lower set. Conversely, exactly the lower sets giving $x$ one of the two residuals other than zero and $i$ extend by $x,y$ to an upper basis. The probability of an upper basis containing both is therefore $u_x u_y(1-r)/(1+r)$. In a type-$i$ intermediate set the probability of representative $\{x,y\}$ is $w_x I\Pr_D(y\in D)/A_i$, since such a set is obtained uniquely by adding $x$ to a lower set containing $y$. Equating these two probabilities via the representation marginal and interchanging $x,y$ gives
$$
\Pr_D(x\in D)=\frac{u_x r}{1+r},\qquad
\Pr_D(x\notin D,\ x\in\langle D\rangle)=\frac{(1-u_x)r}{1+r}.
$$

It follows that a scalar-equality violation with a paired column $x$ requires $r<1/3$ by the two-equal-smaller-classes bound. Consequently $u_x\le 2r/(1-r)<1$. In particular **every such paired column must lie in an ordinary circuit whose span is disjoint from the marked plane**. Indeed the last probability is strictly positive and the fundamental circuit of $x$ inside $D+x$ works. These restrictions apply dually as well.

## The full transfer argument eliminates that last paired case

**Theorem.** Suppose $I,S>0$ and McBee's scalar inequality is an equality, $\sum_i r_i=1$. If there are two ordinary columns whose sum is a nonzero direction of $U$, then the marked odds ratio is at most $8/7$. The same conclusion holds if there is such a pair in the dual representation.

If one class is absent then the other two normalized weights have product one by scalar equality, and each odds ratio is at most one. Assume all classes occur. The argument below proves that the paired direction in the preceding section must actually have $r\ge 1/3$.

### Real weights and the exact transfer totals

Scale the ordinary weights by a common factor so $I=S=t$, possible since the two degrees differ by two. This leaves all normalized quantities and conditional distributions unchanged. Write $w_T$ for the product of the rescaled weights of a set $T$. In particular the individual $w_x$ now equal the $u_x$ above.

We need weighted versions of (2) and (3), including their equality cases, so we detail the construction. In the lower formulas use the means with weights $w_x$ on incidences $D+x$ and replace $\sigma/|Q_D|$ by $1/\sum_{x:\,D+x\in Q_D} w_x$. In the upper formulas keep ordinary means and use $1/|Q_E|$. Thus
$$
\sum_x w_x\alpha_{Dx}=1,\qquad \sum_y\beta_{Ey}=1.
$$
Impose
$$
W_B=\sum_{D+x=B}\alpha_{Dx}=\sum_{E-y=B} w_y\beta_{Ey}.
$$
After multiplying the equations by $w_B$, the potential matrix is symmetric, up to sign a sum of the matrices of the weighted within-clique variance forms with factors $w_D$ or $w_E$ respectively. Its kernel is as before. In each component, the lower and upper total weights are equal. Indeed before normalization their respective fractions of the two totals are identical. For rational weights this follows by parallel replication and the unit-weight consistency argument, grouping all components over each original component. Every clique in the replicated system projects into a single original clique, and each lower or upper set is counted with its product multiplicity. Common rescaling to integers does not affect the fractions. Continuity proves the identity of fractions for real weights. This proves solvability.

In (2) and (3) multiply the terms indexed by $B,D,E,(D,E)$ by $w_B,w_D,w_E,w_E$ respectively and set $\sigma=\tau=1$. The lower totals $m_{Di}$ now use $w_x\alpha_{Dx}$, and the upper totals still use $\beta_{Ey}$. The same proof works because $w_E=w_Dw_xw_y$ on an interval. Consequently at scalar equality
$$
W_B=1-r_{i(B)},\qquad m_{Di}=n_{Ei}=r_i,\qquad \alpha_{Dx}=\beta_{Ex}\quad(E=D+x+y).
$$

For a fixed ordinary $x$ put
$$
L_i(x)=\frac1t\sum_{D:\ i(D+x)=i} w_D w_x\alpha_{Dx},\qquad
T_i(x)=\frac1t\sum_{E:\ i(E-x)=i}w_E\beta_{Ex}.
$$
Only valid incidences are included. For any distinct $i,j$,
$$
L_i(x)r_j=T_j(x)r_i. \tag{5}
$$
Indeed expand the left side using the lower total in class $j$. For each resulting $E=D+x+y$ the factor $w_Dw_xw_y\alpha_{Dx}\alpha_{Dy}$ is $w_E\beta_{Ex}\beta_{Ey}$. Removing $x$ from $E$ gives class $j$ and removing $y$ gives class $i$. The upper sum is therefore the right side. Since all three classes are present, all six ratios $L_i(x)/r_i$, $T_i(x)/r_i$ agree. Write their common value as $s_x$.

Let $a_x,d_x$ be the conditional probabilities that a lower set or an upper basis respectively contains $x$, and $B_{xi}$ the probability for an intermediate set of type $i$. Summing $w_B W_B/t$ over sets containing $x$ and using each balance equation in turn gives
$$
\sum_i r_i B_{xi}=a_x+s_x=d_x-s_x.
\tag{6}
$$
In the lower expression, sets already containing $x$ contribute $a_x$ and insertions of $x$ contribute $\sum L_i(x)$. In the upper expression, deletions of $x$ remove $\sum T_i(x)$ from $d_x$. In particular $s_x=(d_x-a_x)/2$. None of this requires the transfers to have a sign.

### A paired column forces the large direction

Suppose $x+y=i$ as before, and denote the other two classes by $j,k$. Put $r=r_i$ and $b=r_j=r_k=(1-r)/2$. For any lower set $D$ with $D+x$ of type $j$, the partner $y$ has residual $k$. The set $E=D+x+y$ is an upper basis. In $E$ the support representing $i$ is exactly $\{x,y\}$, so these two elements are the only ones whose coordinate functionals on $U$ are nonzero on $i$. Thus $x$ is the only deletion of class $k$ and $y$ the only deletion of class $j$. It follows that $\alpha_{Dx}=\beta_{Ex}=b$. Hence
$$
s_x b=L_j(x)=w_x p(x)b^2,\qquad s_x=\frac{w_x b}{1+r}.
$$
Using the inclusion formula $a_x=w_x r/(1+r)$, (6) yields
$$
\sum_h r_h B_{xh}=a_x+s_x=w_x/2.
$$
But $B_{xh}$ is at least the probability of $x\in C(B)$ in class $h$, namely $(1-r_h)b(x)=(1-r_h)w_x/(1+r)$. Therefore
$$
\frac12\ge\frac{\sum_h r_h(1-r_h)}{1+r}
=\frac{(1-r)(1+3r)}{2(1+r)}.
$$
This gives $r(1-3r)\le0$, as desired. The two other classes have equal smaller weights, so the sharp bound above applies. Duality finishes the theorem.

The restriction to scalar equality is material. A violation with a paired column would have to spend a **strictly positive** amount of the discrepancy in (3). This does not yet rule out a discrepancy smaller than $1/69$.

## A row test using the binary exchange parity

Still suppose $\sum_i r_i=1$ with all three classes present. For a lower set $D$, every ordinary vector $x$ has a unique expression as a sum of a subset of $D$ and a residual in $U$. For $y\in D$ look at those $x$ whose expressions use $y$, and take the set of **nonzero** residual directions among them. Call this the direction set of row $(D,y)$.

**Row test.** If no row has a singleton direction set, the $8/7$ bound holds. The same test applies to the dual.

For a fixed row put
$$
F_i(D,y)=\sum_{x:\ i(D+x)=i,\ y\in C(D+x)} w_x\alpha_{Dx}.
$$
If the row has direction $i$, choose such a column $x$. Exchanging $y$ for $x$ gives another lower set $D'$. In all expressions that use $y$ the residuals are translated by $i$, while the others are unchanged. In particular the other two nonzero directions $j,k$ are interchanged exactly at the entries using $y$. For any column $z$ with old residual $j$ or $k$, the set $E=D+x+z$ is an upper basis. The swap equalities give
$$
\alpha_{Dz}=\beta_{Ez}=\alpha_{D'z}.
$$
No column with old residual zero or $i$ has new residual $j$ or $k$. Comparing the total $r_j$ in class $j$ at the two lower sets now gives $F_j(D,y)=F_k(D,y)$. Thus every row with at least two directions has all three sums equal. They also agree on a row with no directions.

Let $B_*=\sum_x b(x)$ be the mean number of possible deletions at a random upper basis. Every class is available at each upper basis, so $B_*\ge3$. Then
$$
\begin{aligned}
\sum_D\frac{w_D}{t}\sum_{y\in D}F_i(D,y)
&=\sum_{B:\,i(B)=i}\frac{w_B}{t} W_B(|C(B)|-1)\\
&=r_i\big((1-r_i) B_*-1\big).
\end{aligned}
$$
In the first equality group by $B=D+x$ and use the lower balance. In the second use the representation marginal, since the mean size of the representative of $i$ in an upper basis is $(1-r_i)B_*$.

Under the stated hypothesis this value is the same in all three classes. Taking differences yields $(r_i-r_j)(r_kB_*-1)=0$ for every ordering. Three distinct values are impossible. If there are exactly two equal values they are $1/B_*\le1/3$, so the smaller classes agree. This proves the test.

More generally, without the row hypothesis the identity
$$
(r_i-r_j)(r_k B_*-1)
=\sum_D\frac{w_D}{t}\sum_{y\,\mathrm{singleton}}(F_i(D,y)-F_j(D,y))
$$
isolates the entire difference on singleton rows. The transfers here can be signed. An argument that drops negative row contributions without control would not establish the general case.
