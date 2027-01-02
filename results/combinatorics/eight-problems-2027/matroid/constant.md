# Constant transfers in a minimal scalar equality violation

Consider the extra hypothesis of [the scalar equality analysis](fibers.md), namely $\sum_i r_i=1$ for the three marked directions. We show that in a smallest violation satisfying this hypothesis **each ordinary element has just one transfer value**, independent of the lower set or upper basis. We also obtain a criterion requiring every two ordinary elements to participate in a common exchange interval.

In this note choose a counterexample with as few elements as possible among **scalar equality** counterexamples. We do not assume that this would be a smallest possible violation without the equality hypothesis. Use the normalization $I=S=t$ with ordinary weights $w_x$. By the prior results we have all three classes present, no ordinary elements on the marked plane and $s_x\ne0$ for every ordinary element, with notation as in [the curvature calculation](curvature.md).

## Every pair occurs

For distinct ordinary elements $x,y$ there exists a lower set $D$ such that $D+x+y$ is an upper basis.

Indeed suppose there were no such $D$. Every entry $(x,y)$ of every cross moment $K_{ij}$ for $i\ne j$ in equation (1) of the curvature note vanishes, and likewise at $(y,x)$. Thus each of the three middle conditional probabilities of including both $x,y$ equals the mean of the corresponding lower and upper probabilities. The same holds for inclusion of a single element by the first proposition there.

Multiply the weights of $x,y$ by $1+u,1+v$ respectively. Write $a,d$ for the lower and upper inclusion probabilities and use two subscripts for joint inclusion. The factors multiplying the lower and upper masses are
$$
L=1+a_x u+a_y v+a_{xy}uv,\qquad
H=1+d_x u+d_y v+d_{xy}uv.
$$
Every middle mass is multiplied by exactly $(L+H)/2$. Hence moving with $L=H$ preserves all three normalized class weights and the violation. This equation is
$$
2s_x u+2s_y v+(d_{xy}-a_{xy})uv=0 .
$$
With $s_x s_y\ne0$, one can move to a boundary of the positive region. For example increase $u$ from zero, solving for $v$ as a rational function until $v=-1$, $v$ diverges to positive infinity or $u$ diverges.

At this boundary delete the vanishing-weight elements and contract those of diverging weight, keeping the finite positive weights. To check the normalization, divide all cell totals by the product of the diverging weights. At least one limiting cell is positive. Both $x,y$ are nonloops and noncoloops since their two inclusion probabilities differ. For a single contraction or deletion this suffices. For simultaneous contraction of $x$ and deletion of $y$, some basis contains $x$ and avoids $y$ since deleting a noncoloop leaves full rank and $x$ remains a nonloop. Two simultaneous contractions cannot occur since $v$ remains bounded as $u\to\infty$ unless $d_{xy}=a_{xy}$. In that exceptional case $x,y$ may be contracted together because they are not parallel. Parallel copies could have been merged, preserving all five masses.

All surviving cell totals are multiplied in the limit by the same positive factor. The corresponding minor therefore still has both marks independent, all five masses positive and unchanged normalized class weights. In detail the lower, upper and three intermediate classes can be read from which subsets are completed by either or both marks, and are preserved when contracted ordinary elements are fixed in the subsets. This contradicts minimality and proves the assertion.

## A reconfiguration lemma

Let $N_1,N_2$ be two representable matroids on one ground set $G$, with ranks summing to $|G|-1$. A state consists of disjoint bases $B_1,B_2$, leaving a single unused element called the hole. A move inserts the hole into one of the bases, exchanging out one element of that basis to be the new hole.

**Lemma.** If every element can be the hole in some state, all states are connected by moves.

Fix a state and draw arrows $a\to b$ when $b\in B_i$, $a\notin B_i$ and $B_i-b+a$ is a basis. For each matroid use coordinates in its current basis, so an arrow is exactly a nonzero coordinate. The set $R$ reachable along arrows from the current hole has
$$
\operatorname{rk}_{N_1}(R)+\operatorname{rk}_{N_2}(R)
=|R\cap B_1|+|R\cap B_2|=|R|-1.
$$
Indeed every element of $R$ is spanned in each matroid by the current basis elements of $R$. Consequently no state can have its hole outside $R$, so $R=G$.

Fix target bases. When the hole is in a target basis, move it there while removing an element not in that target basis. This is possible since its fundamental circuit cannot be contained in the target basis. Each step strictly increases the number of correct placements. Thus we only need to treat the case where the hole is correct but some elements have the wrong color, meaning they are in the opposite basis to their target.

Each wrong element has an arrow to a wrong element in the color it wants, by the same circuit argument. Choose a shortest directed cycle on wrong elements, called $C$. Its colors alternate. Between two cycle vertices there are no arrows other than the cycle arrows, since any other such arrow shortens the cycle. Choose a shortest directed path from the hole to any vertex $y$ of $C$, and denote the predecessor of $y$ by $p$. This may be the hole itself.

Move the hole along the path up to $y$. Then continue around $C$ up to the last vertex $z$ preceding $y$. In place of the edge $z\to y$, insert $z$ into the basis that originally contained $y$, removing $p$ which was placed there on the last path step. Finally undo the path up to $p$, in reverse. This reverses the colors on $C$ without changing anything else.

Here is a determinant check that these moves are legal. For either basis the state at any intermediate step is a basis exactly if the submatrix of entering columns on removed rows in its **original** coordinates is invertible. This follows by expanding the unchanged identity columns.

* Along any initial segment of the path, the submatrix is triangular with nonzero diagonal, since no arrow skips forward along a shortest path.
* Before the closing step, separate the path exchanges strictly before $p\to y$, the cycle exchanges so far, and finally $p\to y$ itself. Earlier path columns have zero entries on all cycle rows including $y$, by shortestness to the cycle. Cycle columns in use have nonzero entries on their own successor rows and zero entries on every other cycle row including $y$, by shortestness of the cycle. The column of $p$ has nonzero entry on $y$. In this ordering the submatrix is block triangular with invertible diagonal blocks.
* At the closing step and throughout the return, the net change consists of a path prefix ending no later than $p$ and the entire cycle. The path columns still vanish on the cycle rows. The cycle block is a permuted diagonal matrix with nonzero diagonal after ordering rows by successors. This verifies invertibility throughout.

Each such operation strictly increases the number of correct placements. Recomputing the arrows at each new state proves the lemma.

## Applying the lemma

Let $O$ be the set of ordinary columns and fix $x\in O$. On $G=O-\{x\}$ take the two matroids

* the projection onto the quotient by the marked plane,
* the dual of the projection of $G$ modulo $x$.

They have ranks $r-2$ and $|O|-r$ respectively for original rank $r$. The pair assertion shows that each $y\in G$ is a possible hole. Indeed the bases in a state with hole $y$ are exactly $D$ and $O-E$ where $E=D+x+y$ is an upper basis. In particular these bases witness the indicated ranks.

By the zero discrepancy identity [in the exchange calculation](fibers.md), on such a state the lower transfer $\alpha_{Dx}$ and upper transfer $\beta_{Ex}$ coincide. A move keeps one of $D,E$ fixed. The value is therefore constant across all states by the lemma. Every admissible lower incidence extends to a state by extending $D+x$ to an upper basis. Every admissible upper incidence similarly extends by choosing a lower set in $E-x$.

Thus there are real constants $c_x$ such that all admissible transfers at $x$ equal $c_x$. With $p(x)$ the probability of a successful insertion of $x$ into a random lower set, the identity for $L_i(x)$ in the exchange calculation gives
$$
c_x=\frac{s_x}{w_x p(x)}\ne0 .
$$
No positivity of these constants is assumed.

## Two exact length conditions

Write $d_x=w_x c_x$. In any upper basis, partition its elements by the restriction of their coordinate functionals to the marked plane. The sum of $c_x$ in each nonzero class of kernel $i$ is $r_i$. In any lower set, partition the ordinary columns by their residuals in the marked plane. The sum of $d_x$ in each nonzero class of direction $i$ is $r_i$.

In particular, for any inclusion-minimal set $C$ representing the nonzero marked direction $i$ and any inclusion-minimal support $H$ of an ordinary linear form restricting to a given nonzero functional of kernel $i$ on the marked plane,
$$
\sum_{x\in C}c_x=1-r_i,\qquad
\sum_{x\in H}d_x=1-r_i .
$$
Here a linear form is evaluated on all ordinary columns. Indeed $C$ is independent so it extends to an upper basis, where the representation uses just the two classes whose functionals do not vanish on $i$. For $H$, its zero columns must span the quotient by the marked plane. Otherwise add a nonzero form vanishing on them and on the plane. Since ordinary columns span the ambient space this would strictly shrink $H$. Choose a lower set from those zero columns. The support of the form now consists of the two residual classes other than $i$. This proves both formulas.

These are restrictions under the extra scalar equality hypothesis. In the general weighted problem the exchange identities have nonzero error terms.
