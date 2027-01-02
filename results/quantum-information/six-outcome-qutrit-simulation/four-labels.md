# Four selected labels can be insufficient for six qutrit contacts

**Proposition.** There is an irreducible extreme six-ray qutrit POVM, all weights in $[.49,.51]$, with the following property at $v_H$. For **each** set of at most four labels, there exist complementary costs for which **every** basis using just those labels has strictly positive shifted loss, even with repetitions allowed.

A proof of the six-outcome conjecture cannot rely on choosing four labels before learning the costs. The costs depend on the chosen subset. In fact the measurement below passes the six-label test, as shown at the end. Write $a=(1-v_H)/3<.069$. The bound follows from the triple-angle identity, since $t=3+6(.793)$ has $t(t-6)^2<24$ and $t>6$.

## An obstruction with a split flag

Start with four tetrahedral rays in a complex plane, and the perpendicular flag ray twice. Use weights $1/2$ throughout. A tetrahedral system consists of one pole and the three vectors
$$
\sqrt{2/3}\,e_1+\sqrt{1/3}\,\omega^j e_2,\qquad j=0,1,2,
$$
where the omitted pole is $e_2$ and $\omega=\exp(2\pi i/3)$. Any three tetrahedral rays admit these coordinates. Indeed their squared overlaps with the fourth ray are all $1/3$ and their projectors together with the fourth sum to twice the planar identity. The three off-diagonal phases therefore sum to zero. Write $F$ for the flag projector and $Z,H$ for the other coordinate projectors.

If no flag label is selected, assign cost $F$ to all selected labels, giving loss $1-3a$. Otherwise at most three distinct ordinary labels occur. Extend them to a triple and use the above coordinates. Set $h=.191$, $g=.2325$. For a planar ray let its cost be $W_j+hF$ where $W_j$ is its planar orthogonal projector of rank one. Both flag labels have cost $gH$. Each cost annihilates its contact. Every possible assignment has loss greater than $.0014$, as follows.

* All flags cost $g(1-3a)$ after shifting.
* With two flags the unshifted cost is at least $g-.091$ since $W_j+hF-gH\succeq-.091 I$. Its shifted planar determinant after adding $.091I$ is $1247/2000000$. Subtract at most $.069(1+h+2g)$.
* With no flag the sum is at least $1-2\sqrt2/3+h$, by Cauchy–Schwarz on the first two rows of the basis. Using $2\sqrt2/3<.943$, subtracting $.069\cdot3(1+h)$ leaves more than $.00146$.
* With one flag and one repeated ordinary label the two ordinary columns already cost at least $h$. Subtract at most $.069(2+2h+g)$.
* With one flag and two distinct ordinary labels, compress the flag column projector to a planar matrix $N$ of trace $t$ and rank at most one. Set $S=I_2-N$ and $W=(W_i+W_j)/2$. The compressed ordinary columns are $Y,S-Y$ with $0\preceq Y\preceq S$. Rotate the phases to $\pm\pi/3$ and average the compressions with their conjugates after swapping the ordinary labels. The cost and $t$ are unchanged and $N$ is now real, possibly of rank two. The unshifted loss is bounded below by
$$
1+\operatorname{tr}[(hI_2+gH-W)N]-\sqrt{2/3}\sqrt{\det S}.
$$
Indeed the correction from $Y-S/2$ is at least minus half the trace norm of $S^{1/2}(W_i-W_j)S^{1/2}$. This matrix is traceless and has determinant $-(2/3)\det S$. The flag-direction contribution at the two ordinary labels is $ht$.

Put $t'=\lambda_{\max}(N)$ for the averaged matrix. Then $\det S\le1-t'$ and $hI_2+gH-W$ has smallest eigenvalue greater than $-.434$ and a positive largest eigenvalue. Its off-diagonal modulus is $\sqrt2/6$, its determinant after adding $.434I_2$ is $1/9600$, and its second diagonal $h+g-2/3$ is negative. In fact its larger eigenvalue is positive since $(h-1/3)(h+g-2/3)<1/18$. Hence the unshifted loss is at least
$$
1-.434t'-\sqrt{2/3}\sqrt{1-t'}
\ge1-.434-1/(6\cdot.434).
$$
Subtracting $.069(2+2h+g)$ leaves more than $.00157$.

## Irreducible perturbation

Fix a unit planar vector $u$, a unit flag vector $f$, and $\delta=10^{-4}$. Replace the ordinary unit vectors $v$ by $(I-\delta^2 P(u))^{1/2}v$ and the flag vectors by $f\pm\delta u$, retaining the outer-product coefficient $1/2$. Here $P(u)=uu^*$. Their outer products still resolve the identity. Upon normalizing the vectors their weights lie in the claimed interval.

The four ordinary projectors are linearly independent on the plane, by the original tetrahedral Gram matrix and invertibility of the filter there. The two flag projectors add independent directions modulo planar matrices, as seen from the flag diagonal and the cross term. This gives extremality, since any two-sided perturbation is supported in each individual ray. All ordinary rays remain mutually nonorthogonal, and each modified flag has nonzero overlap with at least one of them. They span the space, so there is no nontrivial common invariant subspace.

For the ordinary costs rotate the planar complementary projector with its filtered contact. The projector change in operator norm is at most $2\delta^2$ by normalizing the column, since the initial displacement is at most $\delta^2$. For the two flag costs replace $e_2$ in $gH$ by its normalized projection onto the respective new contact complements. The projector changes by at most $\delta$, since the removed component has length at most $\delta$. All traces are preserved. Thus every selected basis loses at most $3\delta$ of the margin, proving the proposition.

## Why the actual six-label test still passes

Here is a direct simultaneous certificate for the unperturbed example. Keep the four ordinary labels and one of the identical flags. Choose uniformly one of the six unordered ordinary pairs. Rephase its two rays to have positive overlap $1/\sqrt3$, and write them in planar orthonormal coordinates as $c x\pm s y$, with $c^2=(1+1/\sqrt3)/2$ and $s^2=1-c^2$. With $t=.135$ use the orthonormal basis
$$
\frac{x\pm(\sqrt{1-t}\,y+\sqrt t\,f)}{\sqrt2},\qquad
\sqrt t\,y-\sqrt{1-t}\,f
$$
at the respective two labels and the flag. Randomly reverse the sign of the spare coordinate throughout. Conditional on an ordinary label occurring, the two complementary diagonal errors are $t/2$ and $(s-c\sqrt{1-t})^2/2<.0675$. The cross term vanishes by the sign choice. The inequality follows from $.888<c<.8881$, $.4597<s<.460$, $.930<\sqrt{.865}<.9301$ and direct squaring.

At the flag label the complementary error is $t$ times the average projector onto $y$. This average is $I_2/2$, because for each pair of planar projectors $P_i,P_j$ one has
$$
P(y)=\frac{(1+1/\sqrt3)I_2-P_i-P_j}{2/\sqrt3}
$$
and each projector occurs in three pairs. This proves the required inequalities for arbitrary complementary costs at noise coefficient $.0675$.

For the perturbed example rotate the contact rays back to the original configuration by rotations through the principal angles. Each cost changes by at most $4\delta$ times its trace in operator norm, since the rotation differs from identity by at most $2\delta$. Using the same experiment for the perturbed costs therefore gives an upper bound $.0675+4\delta<a$ per unit of trace in the average loss test. Hence some labelled basis passes at $v_H$. The obstacle concerns the order of the quantifiers only.
