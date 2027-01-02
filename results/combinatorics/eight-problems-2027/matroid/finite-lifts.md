# Spanning counts and uniform lifts over finite fields

The cycle inequalities in [lifts.md](lifts.md) admit a direct counting argument over every finite field. It works for all excesses and yields a separate consequence of [McBee's equation (4)](https://hexagonmath.org/pdf/2612.01434v1) about log-concavity.

In a $k$-dimensional vector space $L$ over $\mathbb F_q$, take weighted nonzero points spanning $L$, with $k\ge1$. The count $V_j(L)$ is the product-weighted sum of ordered spanning lists of length $k+j$ divided by $(k+j)!$. Repeated points are allowed. Let $B=V_0$. Multiplying a point by a nonzero scalar does not affect whether a list spans, so parallel points can be normalized and their weights combined. All weights are nonnegative.

A lift to $L\oplus\mathbb F_q^d$ splits the weight of each point among the possible values of its $d$ additional coordinates. First normalize points on the same line in $L$, scaling their entire lifted vectors accordingly. Call a lift uniform when the resulting weights above each point are equal for all $q^d$ choices.

## A sharp extremum for spanning lists

For every lift $N$ and $h\ge0$,
$$
V_h(N)\le c_{d,h} V_{d+h}(L),\qquad
c_{d,h}=\prod_{a=h+1}^{h+d}(1-q^{-a}). \tag{1}
$$
The count on the left uses the full dimension $k+d$, even when the lift fails to span. Equality holds precisely for the uniform lift.

**One additional coordinate.** For a spanning list in $L$ of length $k+j$, draw each additional label independently from the distribution of lifted weights above its point. Average the failure probability over the product-weighted spanning lists. We show it is at least $q^{-j}$. For $j=0$ it is one. For $j\ge1$, use induction on dimension.

Condition on the first projected point $x$, the positions of all its $m$ further occurrences, and no other occurrences of that point. The remaining entries must span $L/\langle x\rangle$ in projection. Their length is $k-1+j-m$, so $m\le j$. All $m+1$ labels at $x$ must agree for failure, since two different labels above $x$ would give the new direction. If their distribution is $p$, the agreement probability is
$$
\sum_{a\in\mathbb F_q} p_a^{m+1}\ge q^{-m}.
$$
Condition also on their common label $a$. Choose any linear form $\ell$ taking $x$ to one. Contracting the lifted $x$ amounts to projecting the other points modulo $x$ and replacing each additional label $b$ above $y$ by $b-a\ell(y)$. The remaining entries still have the product weights conditioned on spanning the projected quotient. After normalizing and merging parallel projected points these entries are another lift of nonzero points with excess $j-m$. Thus their averaged failure probability is at least $q^{-(j-m)}$ by induction. At dimension one there are no other points and $m=j$, which supplies the base case.

Multiplying proves the lower bound on failure. Uniform labels attain it since a spanning list has a $j$-dimensional relation space and a uniform row vanishes on that space with probability $q^{-j}$. For any positive-weight point there are positive-weight lists beginning with $j+1$ copies of that point followed by a basis of the quotient. The agreement inequality in this case is strict for a nonuniform distribution when $j\ge1$. This proves (1) with its equality case for $d=1$.

**Several coordinates.** Apply the one-coordinate bound successively, omitting the last coordinate at each step. This gives the product in (1). If an intermediate lift does not span its space, equality is impossible since the right side is positive. Equality at each step requires the next label to be uniform conditional on the previous labels, giving precisely the stated uniform lift.

## A log-concave sequence

Define $C_0=1$, $C_j=\prod_{a=1}^j(1-q^{-a})$. Then
$$
(C_{j+1} V_{j+1})^2\ge (C_j V_j)(C_{j+2} V_{j+2})\qquad(j\ge0). \tag{2}
$$

To prove the initial case, form the uniform two-coordinate lift and mark two coordinate directions in its added plane, giving the marks unit weights. In the notation of the binary notes, $I=B$ and $S=(1-1/q)(1-1/q^2)V_2$ by (1). Each of the $q+1$ lines of the marked plane has middle weight
$$A=(q-1)V_1/q^2.$$
Indeed a spanning list with one excess below has a single relation up to scalar. Its additional coordinates evaluate uniformly on that relation. A nonzero value gives an independent list upstairs, and taking its line gives the type. The factorial normalizations therefore agree with the independent set counts.

Apply McBee's scalar inequality (4) with his class parameter $q-1$, weights $u=v=A$, $w=(q-1)A$, and $t=\sqrt{IS}$. It gives $(q+1)A/(t+A)\ge1$. Hence $t\le qA$, or
$$B V_2\le \frac{q}{q+1} V_1^2.$$
Now apply this initial inequality to the uniform $j$-coordinate lift of $L$, whose three counts are $c_{j,0}V_j$, $c_{j,1}V_{j+1}$ and $c_{j,2}V_{j+2}$ by (1). Substituting $c_{j,h}=C_{j+h}/C_h$ gives (2).

The lift extremum and log-concavity apply to arbitrary weights and ranks. They do not determine the odds for a prescribed pair in an arbitrary nonuniform binary lift.
