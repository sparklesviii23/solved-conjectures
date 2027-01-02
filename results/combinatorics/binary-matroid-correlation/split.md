# A connectivity reduction in three binary directions

**Proposition.** Suppose a weighted binary matroid violates the $8/7$ conjecture and has as few elements as possible among all such examples. Represent its two marked elements by $e,f$. Delete the marks, then project the ordinary columns modulo any one of
$$e,\quad f,\quad e+f.$$
Each of the three resulting binary matroids is connected. The same condition holds in a binary representation of the dual.

The argument uses the weighted binary case of [McBee, equation (4), pp. 4–5](https://hexagonmath.org/pdf/2612.01434v1). The third projection is meaningful even if $e+f$ is not a column. For the first two, the minors in question are $(M/e)\setminus f$ and $(M/f)\setminus e$. This is a restriction on a possible counterexample, leaving configurations with all the stated connectivities unresolved.

## The split and its local tables

Take both marks to have unit weight. A smallest violation has a positive numerator and denominator, so its ordinary columns span the ambient space and the marks are independent. There are no loops or ordinary points on the marked plane. Indeed, removing a parallel copy of a mark can only increase a ratio above one. For the sum point, write $I,P,Q,S$ for the masses of bases containing both, only the first, only the second and neither before adding the point. Inserting a sum point of weight $w$ leaves $I$ fixed, increases $P,Q$ by $wI$ each and increases $S$ by at most $w(P+Q)$, since a set completed by the sum can be completed by at least one mark. Thus adding the point preserves $8PQ\ge7IS$. This reasoning also applies if a table has a zero denominator, since symmetric exchange rules out a positive numerator in that case.

Fix a pivot $z$ in the list of three directions. If the projected matroid is disconnected, partition the ordinary columns into nonempty groups whose projected spans form a direct sum. Choosing lifts gives an ambient decomposition
$$V=\langle z\rangle\oplus X_1\oplus X_2,$$
with the columns in group $j$ lying in $\langle z\rangle\oplus X_j$. Choose another direction $u$ on the marked plane, so the pair under consideration is either $(z,u)$ or $(u,z+u)$. If $u$ projects entirely into one group, eliminate the other group by summing over independent choices spanning its projection. Such a choice contributes either nothing to the marked side or the direction $z$ alone. The result is a common factor times the table on the marked side with an effective ordinary copy of $z$. Its addition preserves the inequality by the preceding paragraph. The table before that addition has fewer elements. If those remaining columns and marks do not span the marked side, all four masses before the addition are zero, so the same polynomial argument applies.

Otherwise write $u=u_1+u_2$ with $u_j\in \langle z\rangle\oplus X_j$ and both projections nonzero. Put $U_j=\langle z,u_j\rangle$. In group $j$ count independent ordinary subsets spanning the quotient by $U_j$. Sort their product weights according to how their span meets $U_j$. Temporarily suppress the group index. Denote the weights for the zero subspace, the three individual directions $z,u_j,z+u_j$ and the whole plane by
$$J_0,\quad J_z,\quad J_u,\quad J_{z+u},\quad J_2.$$
Thus, for marks $z,u_j$, the masses for both, just $z$, just $u_j$ and neither are respectively $J_0,P,J_z+J_{z+u},J_2$, with $P=J_u+J_{z+u}$. We have $J_0,P>0$ because the group spans $X_j$ after projection along $z$.

Define
$$
a=\frac{J_z}{P},\quad t=\frac{\sqrt{J_0J_2}}{P},\quad
\rho=\frac{J_u-J_{z+u}}{P},\quad p=|\rho|,\quad h=\frac{1-p^2}{4}.
$$
Each group with any two of the three local directions as marks is smaller than the original instance. Its table satisfies the conjecture. Applying it with pivot $z$ against each of the other directions, and then to the two nonpivot directions, gives
$$
7t^2\le8a+4(1-p),\qquad
\frac78 t^2\le a^2+a+h. \tag{1}
$$

McBee's inequality (4) with $k=1$ says that the sum of $w/(t+w)$ over $w=a,J_u/P,J_{z+u}/P$ is at least one when $t>0$. These three classes correspond to the three nonzero lines on the plane. Clearing denominators yields
$$t^3\le t(a+h)+2ah. \tag{2}$$
If $J_2=0$, (2) holds trivially. Introduce $F=t^2-a$ and $D=t-2F$. Nonnegativity of $a$, (2) and the first inequality of (1) imply
$$
D\ge t-2t^2,\qquad
D\ge\frac{2t^2p^2}{1+2t-p^2},\qquad
D\ge p-(1-t/2)^2. \tag{3}
$$
In the second bound take the value zero for $t=0$. In particular $D\ge0$.

## Recombining the groups

Let the analogous normalized quantities for the combined table be $A,T,\rho_*,H,F_*$. Each choice of ordinary columns spanning the quotient by the global marked plane must span the private coordinates complementary to $U_j$ on both sides. After these coordinates are eliminated, the only spaces involved are the local intersections in $\langle z,u_1,u_2\rangle$. For the global mass of bases with only $z$, take one nonpivot line from each side. For the mass with both $z,u$, take one nonpivot line on one side and zero on the other. For neither, take the full plane on one side and a nonpivot line on the other. Consequently
$$
P_*=P_1P_2,\qquad
T^2=\left(\frac{J_{0,1}}{P_1}+\frac{J_{0,2}}{P_2}\right)
\left(\frac{J_{2,1}}{P_1}+\frac{J_{2,2}}{P_2}\right)
\ge(t_1+t_2)^2.
$$
Write $\Delta=T^2-t_1^2-t_2^2\ge2t_1t_2$. A nonpivot global line results from choosing two nonpivot local lines, with their $z$-bits added modulo two. The pivot line results from choosing one pivot and one nonpivot, or one full plane and one zero. Thus
$$
\rho_*=\rho_1\rho_2,\quad H=h_1+h_2-4h_1h_2,\quad
A=a_1+a_2+\Delta,\quad F_*=F_1+F_2. \tag{4}
$$

**Nonpivot pair.** Its desired slack is
$$
A^2+A+H-\tfrac78 T^2
=E_1+E_2+2a_1a_2+(2a_1+2a_2+\tfrac18)\Delta+\Delta^2-4h_1h_2,
$$
where $E_j=a_j^2+a_j+h_j-7t_j^2/8\ge0$. Put $h'_j=\min(h_j,t_j^2)$. Then $E_j\ge h_j-h'_j$. Since $0\le h_j\le1/4$,
$$4h_1h_2\le4h'_1h'_2+(h_1-h'_1)+(h_2-h'_2)\le\Delta^2+E_1+E_2.$$
This proves the claim for pivot $z=e+f$ without (2).

**Pair containing the pivot.** For either nonpivot partner the required inequality follows from
$$
T^2-8(F_1+F_2)+4(1-p_1p_2)\ge0.
$$
Replacing $T$ by $t_1+t_2$ lowers the left side. Dividing by four, it suffices to prove
$$
\left(1-\frac{t_1+t_2}{2}\right)^2+D_1+D_2\ge p_1p_2. \tag{5}
$$

## Proof of the scalar inequality

Write $(t,p)=(t_1,p_1)$ and $(v,q)=(t_2,p_2)$ with $t\le v$.

**Comparable sizes, $v\le17t/5$.** Write $B(t,p)=2t^2p^2/(1+2t-p^2)$ with $B(0,p)=0$. This is increasing in $t$, so for a proof using only the second bound of (3) we can suppose $s=t+v\le2$ by scaling both down proportionally if needed. Let $d=v-t$, $m=1-s/2$. For any $k>0$,
$$
kp^2-B(t,p)\le\left(\sqrt{k(1+2t)}-\sqrt 2\,t\right)_+^2,
$$
where the positive part is $\max(0,\cdot)$. Indeed if $k\le2t^2/(1+2t)$ the left side is nonpositive. Otherwise expand the difference and use AM–GM on $k(1+2t-p^2)$ and $2t^2(1+2t)/(1+2t-p^2)$. The case $t=0$ follows directly.

Choose $\beta>0$ such that
$$\sqrt{\beta(1+2t)}\le2t+m,\qquad
\sqrt{(1+2v)/\beta}\le2v+m.$$
This is possible because $d^2\le36s^2/121\le3s^2/10$, and
$$
\sqrt{(1+s)^2-d^2}
\le1+s-d^2/6
\le(1+s/2)^2-d^2=(2t+m)(2v+m).
$$
Apply the bound with $k=\beta/2$ and $k=1/(2\beta)$ to the two pairs. The sum of the right sides is at most $m^2$, and $pq\le(\beta p^2+q^2/\beta)/2$. This proves (5).

**Separated sizes, $v\ge7t/2$.** Using the third bound of (3) for $D_2$, the left side of (5) minus the right side is at least
$$q(1-p)+tv/2-7t^2/4+D_1-(t-2t^2). \tag{6}$$
All summands, grouping the two middle quadratic terms together, are nonnegative.

**Remaining range, $17t/5\le v\le7t/2$.** Here $tv/2-7t^2/4\ge-t^2/20$. From (3),
$$D_1-(t-2t^2)\ge\frac14(p^2+4t^2-1)_+.$$
Indeed when the bracket is positive and $t>0$, subtracting $t-2t^2$ from $B(t,p)$ gives $t(p^2+4t^2-1)/(1+2t-p^2)$, with denominator at most $4t$. For $q\ge1/40$ we also have $q(1-p)\ge(1-p^2)/80$. Together these supply at least $t^2/20$ in (6).

Finally suppose $q<1/40$. For $t\le1/4$, $1-(t+v)/2\ge7/16$ so its square exceeds $pq$. For $1/4\le t\le15/32$ we have $D_1\ge t-2t^2\ge15/512>pq$. For $t\ge15/32$ the size ratio gives $(t+v)/2-1\ge1/32$, while $D_1\ge p^2/5$. Then
$$pq\le p^2/5+5q^2/4\le D_1+1/1024.$$
This finishes (5) and proves the proposition on the original matroid. Taking complementary bases and reciprocal weights preserves the odds ratio and the total number of elements. The dual is therefore also a smallest violation, giving the three further connectivity conditions.

## Consequence for arbitrarily many groups

The proof also gives a direct sufficient condition in unbounded rank. Let the ambient space be a direct sum of the pivot line and any finite number of nonzero spaces $X_j$. Let each group span its $X_j$ after projection along $z$, with otherwise arbitrary ordinary vectors and positive weights in $\langle z\rangle\oplus X_j$. Choose $u_j$ in this space with nonzero projection and let $u=\sum_j u_j$. Suppose each group separately satisfies the bound for all three pairs on its local plane. Then the combined system satisfies the bound for every pair on $\langle z,u\rangle$. Indeed, (1) suffices as the local hypothesis in the two-group argument. McBee's inequality (2) applies afresh to every actual combined binary table, so one can repeat the argument. For a single group with $J_2=0$, (1) and (2) are automatic.

For example, the hypothesis holds if every group with two local marks adjoined has rank or corank at most five, using the [small-rank certificates](small-ranks.md). Both the final rank and corank can be arbitrarily large. This allows different ordinary weights within each group.

## Finite consistency checks

Run `python3 -IS split_check.py` in this directory. With two private dimensions on each side the script tests all 16,384 products of ordinary subsets from two full three-spaces, including separate copies of the shared pivot. It computes the global intersection class from the binary span and compares it to the combination rule used in (4). It also forms all 659 different local tables from ordinary weights in $\{0,1,2\}$ with spanning projection and tests all 217,470 unordered pairs of tables. These checks cover only small examples. The scalar argument is what gives the general reduction.
