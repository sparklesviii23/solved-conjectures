# Two phase orbits on adjacent coordinate planes

**Exact theorem.** Let $e_0,e_1,e_2$ be an orthonormal basis of a qutrit and write $[w]=ww^*$. Put $P_j=[e_j]$ and $\zeta_m=\exp(2\pi i/m)$. Choose any integers $m,n\ge 2$ and real numbers

$$
0\le B,D\le1,\qquad T,U\ge0,\qquad T+U\le1.
$$

Consider the POVM

$$
 G_k=\frac1m[\sqrt B\,e_0+\zeta_m^k\sqrt T\,e_1],\quad
 H_l=\frac1n[\sqrt U\,e_1+\zeta_n^l\sqrt D\,e_2],
$$
$$
 (1-B)P_0,\qquad(1-T-U)P_1,\qquad(1-D)P_2
$$

with the two indices ranging over complete residue systems. The measurement is projective-simulable after applying $D_v(E)=vE+(1-v)\operatorname{tr}(E)I/3$ at

$$
 v=\frac{15969}{20000}=0.79845.
$$

This exceeds $v_H=(1+4\cos(\pi/9))/6$. Indeed $3+6v_H$ is the unique root above 6 of $t(t-6)^2=24$, and the left side exceeds 24 at $3+6v$. A diagonal unitary allows an arbitrary common initial phase in each orbit. Any classical postprocessing of the listed outcomes is also allowed.

This includes Two-Trine, the [directional obstruction](../qutrit-directional-columns/Result.md) with $B=D=1$ and $T=U=4/9$, and the [heaviest-label obstruction](../qutrit-anchor-game/Result.md) with $m=2$, $n=3$. The theorem does not impose any restriction on separating costs. It concerns a family of POVMs. The unrestricted Hesse conjecture remains open.

## Reduction of the parameters

Count each whole orbit and each singleton as a group. Drop zero groups. Every group sum is a nonzero nonnegative diagonal matrix. If the sums are dependent, multiply whole groups by $1+\epsilon c_j$, where $c$ is a nonzero real dependence. The coefficients have both signs. The two endpoints of the allowed interval for $\epsilon$ give POVMs with fewer groups. Their convex hull contains the starting POVM with the same labels. Iteration leaves at most three groups.

With both orbits and at most one axis, it suffices to treat the following domains. Interchange the endpoints and invert phase labels if necessary.

| Domain | $(B,T,U,D)$ | Remaining label |
|---|---|---|
| end, $0\le x,y\le1$ | $(x,y,1-y,1)$ | $e_0$ |
| mid, $0\le x\le y$, $x+y\le1$ | $(1,x,y,1)$ | $e_1$ |

With one orbit, take it to be $G$. The $e_2$ axis is required, so $B=1$ or $T=1$. Split that axis into an $H$ orbit with $U=0,D=1$, then use the same table and merge the split labels. With no orbit the measurement is diagonal. These steps commute with depolarization.

## Coordinates of a randomized basis

Assign $g$ columns of a unitary to $G$ labels, $h$ to $H$ labels and the rest to the remaining label. Repetitions are permitted. Apply the diagonal unitary $\operatorname{diag}(\bar\zeta_m^k,1,\zeta_n^l)$ with uniform independent indices and simultaneously increase the respective labels by $k,l$. Also average with entrywise conjugation and label inversion. This is a finite mixture of projective measurements with classical assignments.

Write $p,q$ for the diagonals summed over the first and second groups. Write $F,J$ for the real parts of the sums of the $01$ entries multiplied by their $G$ phases and of the $12$ entries multiplied by their $H$ phases, respectively. All nine coordinates, including the leading mass, are

$$
 (1,p_0,p_1,p_2,q_0,q_1,q_2,F,J).
$$

They determine the averaged POVM. Each $G$ label has diagonal $p/m$ and $01$ entry $\bar\zeta_m^k F/m$. Each $H$ label has diagonal $q/n$ and $12$ entry $\bar\zeta_n^l J/n$. The other off-diagonals vanish apart from adjoints. The remaining label has diagonal $\mathbf1-p-q$. Independent sign randomization on the endpoint axes can decrease either nonnegative coherence to any value between zero and its current value.

The desired coordinates at visibility $v$ have

$$
 p=v(B,T,0)+(1-v)(B+T)\mathbf1/3,\quad
 q=v(0,U,D)+(1-v)(U+D)\mathbf1/3,\quad
 (F,J)=v(\sqrt{BT},\sqrt{DU}).
$$

## Available columns of the linear program

Use nonnegative triples $p,q$ with $\sum p_i=g$, $\sum q_i=h$ and $p_i+q_i\le1$. The following lower bounds are attained simultaneously. The formula for $J$ uses $h$ and the reversed triple $q$. Reversing the orientation conjugates the allowed phase set, which leaves it unchanged.

* For $g=0$ take $F=0$. For $g=1$ take $F=\sqrt{p_0p_1}$. A single column with these squared moduli can be completed. With $g=h=1$, require the three lengths $\sqrt{p_iq_i}$ to form a triangle, possibly degenerate. This is equivalent to $(\sum p_iq_i)^2\ge 2\sum (p_iq_i)^2$ by the area identity. Their phases can then make the inner product zero. Independent endpoint row phases set both coherences.
* For $g=3$ take $F=1$. Choose three allowed phases $z_j$ and nonnegative numbers $t_j$ summing to one with $\sum t_j z_j=0$. For even order use an opposite pair and a zero weight. For odd order use 1 and the conjugate pair closest to $-1$. The rows $(\sqrt{t_j})$ and $(\sqrt{t_j}z_j)$ are orthonormal. Complete the rows and use these phase labels.
* For $g=2$ let $(a,b,c)=\mathbf1-p$, so $a+b+c=1$. Set $A=\sqrt{ab}$ and $L=\sqrt{(1-a)(1-b)}=\sqrt{ab+c}$. Use
$$
 F\ \ge\
 \begin{cases}
 L,&3ab\ge c,\\
 (A+\sqrt{3c})/2,&3ab<c .
 \end{cases}
$$

To prove the last bound, the third column has prescribed squared moduli $a,b,c$. On the first two columns, rows 0 and 1 need norms $\sqrt{1-a},\sqrt{1-b}$ and inner product of modulus $A$. If $L=0$ the claim follows by completing any such third column. Otherwise choose two allowed phases with separation $2\theta\in[2\pi/3,\pi]$. Give both normalized row segments squared moduli $(t,1-t)$.

If $A/L\ge\cos\theta$, compensate both label phases in the two row products. Choose $t$ so $|t+(1-t)e^{2i\theta}|=A/L$. The coherence has modulus $L$. Otherwise use $t=1/2$ and row product phases with separation $2\phi=2\arccos(A/L)$ opposite to the label separation. The coherence has modulus $L\cos(\phi-\theta)\ge L\cos(\phi-\pi/3)=(A+\sqrt{3c})/2$. This latter case requires $3ab<c$. In the first case $L$ always dominates the second bound by Cauchy-Schwarz.

Choose the third entries of the two rows to cancel the partial inner product. Complete the orthonormal rows. The last entry has squared modulus $c$ by normalization of the third column. Row 0 has a free phase to align $F$, and row 2 has a free phase to align $J$ if the third column is assigned to $H$. This proves simultaneous attainability in all count patterns.

## From finitely many mixtures to the theorem

For a strictly increasing list of positive rational knots $k$, define

$$
 C(b,t)=\min_k (kb+t/k)/2\ \ge\ \sqrt{bt}.
$$

Replace the two target square roots by $C(B,T)$ and $C(D,U)$. The changes of affine formula occur on $t=k_i k_{i+1}b$. Indeed the smaller-knot candidate minus the larger-knot candidate has the sign of $t-k_i k_{i+1}b$. The subdivision of either domain by these lines gives polygons. At a fixed visibility all target coordinates with this replacement are affine on each polygon. Hence it suffices to achieve the enlarged target at every vertex, then interpolate and decrease the coherences independently.

The compressed [certificate](cert.json.gz) gives the knots in units of $1/10000$ and lists of columns at the vertices in lexicographic order. A nine-integer record lists $g,h,d,dp_0,dp_1,dp_2,dq_0,dq_1,dq_2$. Each square root in a column bound is rounded down to a multiple of $10^{-14}$ by integer square root. Negative unit columns on $F,J$ have indices $-3,-2$. Denote the enlarged targets at zero and unit visibility by $Z,L_1$. Column $-1$ is $Z-L_1$. The checker solves the linear system with right side $Z$ and requires every coefficient to be nonnegative and the coefficient $w$ of $-1$ to be at least $v$. The leading equation fixes total basis mass one. Thus one obtains the enlarged target at $w$. To reduce to $v$ mix with $Z$ using fraction $v/w$ of the former strategy. For $Z$, draw each label with probability equal to its trace divided by three, independently of the projective outcome.

## Exact replay and independent checks

~~~sh
python3 -IS check.py
python3 -IS audit.py
~~~

[check.py](check.py) enumerates line intersections and uses fraction-free elimination followed by direct substitution. [audit.py](audit.py) instead clips polygons and constructs integer null vectors from minors, with independent decoding. Both use the standard library only. The logs [exact.log](exact.log) and [audit.log](audit.log) give the same minima rounded down.

| Domain | Vertices | Minimum rounded down |
|---|---:|---:|
| end | 2981 | 0.7984501888 |
| mid | 853 | 0.7984507213 |

## Floating-point discovery

A [fixed library](test.log) missed even $v_H$ at one boundary example. [Pricing more bases](price.log) raised that value. A [coarse tangent grid](draft.log) missed $0.7984$ at one enlarged target. These failures concern the searches. [Refining the grid](finer.log) gave the bases for the exact certificate. NumPy and SciPy are needed only to repeat the search.

~~~sh
python actions.py 9 12 16
python price.py
python scan.py .7984 22 draft
python fine.py .79845 40 finer
python3 -IS check.py finer.json
~~~
