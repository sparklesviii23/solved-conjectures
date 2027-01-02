# Signed cycles and a balanced binary lift

Let $e,f$ be independent marks and $U=\langle e,f\rangle$. Give ordinary vectors nonnegative weights, merging parallel copies. Missing vectors have weight zero. This note proves the following unbounded-rank case, with a stronger conclusion for a specific choice of the marked pair.

**Theorem.** Suppose the ordinary weights are unchanged by translation through $e+f$ outside $U$. Then the weighted odds ratio for $e,f$ is **at most one** whenever it is defined. More generally, if the weights outside $U$ are unchanged by translation through any one nonzero direction of $U$, all three pairs on $U$ satisfy the $8/7$ bound.

The second assertion uses [McBee's scalar inequality](fibers.md) for the other two pairs. For those pairs $8/7$ can be attained, for example on the binary spike of rank five with its usual marks. The first assertion is a directional log-concavity inequality for binary spanning counts.

## Signed cycles in spanning lists

Fix a binary vector space $L$ of dimension $k$. Give its nonzero points weights $w_x\ge0$. Define
$$
V_j=\frac1{(k+j)!}\sum_{(x_1,\ldots,x_{k+j})\,\mathrm{spanning}}\prod_a w_{x_a},
$$
where lists can have repetitions. Thus $B=V_0$ is the usual weighted basis count. For each point fix a bias $\rho_x\in[-1,1]$. Conditional on a list, draw independent signs of means $\rho_{x_a}$, including on repeated occurrences. A cycle is a subset of positions with vector sum zero. Put
$$
T_j=\frac1{(k+j)!}\sum_{(x_a)\,\mathrm{spanning}}\prod_a w_{x_a}
\sum_{\varnothing\ne C\,\mathrm{cycle}}\prod_{a\in C}\rho_{x_a}.
$$

**Lemma.** $T_1,T_2\ge0$ for every choice of weights and biases.

Use induction on $k$ for both statements. At dimension zero there are no positive-weight lists of positive length. For $k>0$ fix the first entry $x$ and its sign $\sigma$. Project the other entries modulo $x$. To project their signs, choose a linear form $\ell$ taking $x$ to one and multiply each other sign at $y$ by $\sigma^{\ell(y)}$. Each cycle on the projected list lifts uniquely to one on the original list, by inserting the first position exactly if the sum of the $\ell(y)$ on the cycle is odd. Its sign product is preserved. The projected list must span the quotient. Projected nonzero points which coincide can be merged, giving the sum of their weights and the weighted mean of their adjusted biases. This works independently at every list position because we conditioned on $\sigma$.

If there is no further $x$, the result follows from induction. A further $x$ gives a loop after projection, so there are at most $j$ of them. With exactly one further $x$, its adjusted sign has mean $\sigma\rho_x$. The sum of sign products over nonempty cycles, averaged over this sign, is
$$
\sigma\rho_x+(1+\sigma\rho_x)\sum_{\varnothing\ne C\,\mathrm{cycle\ on\ remaining\ positions}}\prod_{a\in C}\text{adjusted sign}_a .
$$
The second term is nonnegative after summation over the other entries by induction with excess $j-1$ (zero for a basis). The first term averages to $\rho_x^2$ since the total weight of the projected remaining spanning lists is independent of $\sigma$. With two further copies the remaining quotient list is a basis, and the only three nonempty cycles upstairs are pairs of copies of $x$. Their expected sum is $3\rho_x^2$. Choices of the positions of the further copies and factorial normalizations contribute only positive factors. This proves the lemma.

## Two inequalities for spanning lists

Lift each point of $L$ to the two points in $L\oplus\mathbb F_2$ with its two signs as last coordinate, with respective weights $w_x(1\pm\rho_x)/2$. Here the signs $+,-$ correspond to bits $0,1$. Denote the one-excess spanning count of this lift by $V_1^+$. A spanning list of length $k+2$ downstairs spans upstairs exactly when the induced sign character on its two-dimensional cycle space is nontrivial. The sum over its three nonempty cycles is $-1$ for a nontrivial character and $3$ for a trivial one. Therefore
$$
V_1^+=\frac{3V_2-T_2}{4}\le\frac34 V_2. \tag{1}
$$
The analogous identity for bases of the lift gives $B^+=(V_1-T_1)/2\le V_1/2$.

Next lift the original points uniformly to all four points over them in $L\oplus U$, each with weight $w_x/4$. Count intersections with $U$ as in [the exchange note](fibers.md). A projected basis gives a lower set, hence $I=B$. On a projected spanning list of excess one, the value of the lift on the unique nonempty cycle is uniform in $U$. Thus the three middle masses are $A_i=V_1/4$. On a projected spanning list of excess two the two independent cycles have independent uniform values, which span $U$ with probability $6/16$. Thus $S=3V_2/8$. The list normalizations give exactly the usual set counts here, since successful lifts are independent and hence distinct. Applying McBee's scalar inequality $\sum_i A_i/(A_i+\sqrt{IS})\ge1$ yields
$$
B V_2\le \frac23 V_1^2. \tag{2}
$$
Zero factors on the left are harmless.

## The marked bound

First assume no ordinary points on $U$. Project by $U$ to obtain $L$ and the weights $w_x$. Write $z=e+f$. Projecting instead by $z$ gives a one-bit lift of $L$, of the form above with some biases. Reconstruct the original vectors by lifting once more, with uniform independent last bit by the translation hypothesis. Write $I,P,Q,S$ for the masses of bases with both marks, just $e$, just $f$, and neither. We have
$$
I=B,\qquad P=Q=V_1/2,\qquad S=V_1^+/2.
$$
Indeed projection by either $e$ or $f$ retains a uniform bit, and one nonempty cycle must get a nonzero bit to give a basis. For the last formula apply this same argument above the one-bit lift obtained by projecting by $z$. Consequently (1) and (2) give
$$
IS= B V_1^+/2\le3B V_2/8\le V_1^2/4=PQ.
$$

Equivalently, let $q$ denote the common image of $e,f$ modulo $z$, and $V(t)$ the one-excess spanning count of that one-bit lift after adding $q$ with weight $t$. Then $V(0)=V_1^+$, $V'(0)=V_1$ and $V''(0)=B$, by projecting the remaining entries modulo $q$. Thus $V'(0)^2\ge2V(0)V''(0)$.

For the other two choices of marks, $A_e=A_f$ because $P=Q$. Also $A_e+A_f=B^+\le V_1/2=A_e+A_z$ by the signed-cycle lemma. Thus the two smaller middle masses agree, which suffices by [the two equal smaller classes argument](fibers.md).

Finally, arbitrary ordinary weights on $U$ may be inserted. Adding a copy of the first mark of weight $w$ leaves $I,P$ fixed and adds $wI,wP$ to $Q,S$ respectively. Hence it preserves $C P Q\ge I S$ for $C\ge1$, and the second mark works symmetrically. Adding the sum point increases both $P,Q$ by $wI$ and $S$ by at most $w(P+Q)$, also preserving the inequality. The same calculation works separately for each pair.

This theorem applies even when the ordinary points modulo $U$ have arbitrary binary dependencies. It leaves arbitrary imbalances within the lift pairs unresolved.
