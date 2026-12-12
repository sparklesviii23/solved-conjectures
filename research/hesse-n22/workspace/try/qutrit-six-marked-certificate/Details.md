# Verifying the marked six-contact certificates

Use $V=79313/100000$, $\alpha=20687/300000$ and $R=1/\alpha-2$. Let $P_i=q_iq_i^*$ be rank-one projections, $A_i\succeq0$, $A_iP_i=0$, and $s_i=\operatorname{tr} A_i$. Write $u_i=2a_i$ so that $\sum_i u_iP_i=2I$ and $\sum_i u_i=6$. One slot has a distinguished weight in $[K,A]$ and the other five have weights in $[L,B]$ in these doubled units. Coincident rays and costs are allowed.

Suppose every labelled orthonormal basis has strictly positive loss with cost matrices $A_i-\alpha s_i I$. As in the [five-outcome proof](../qutrit-pure-cost-exclusion/Result.md), a constant assignment rules out zero costs and binary assignments imply $s_i\le R s_j$. Normalize the distinguished trace to one.

## The average and its positive terms

Each record places the distinguished slot at position $t$ in a permutation of the six labels. The other five positions receive a uniformly random permutation of the remaining labels. The first three positions can be assigned columns. The fourth can contribute geometry. In each record only the indicated local indices refer to labels. The final two positions allow keeping the distinguished label outside the local set. Sum all records after taking their averages.

A Gram block is an integer positive definite matrix $C$ in lower triangular order. Its vectors $f_i$ are monomials in $G_{ab}=q_a^*q_b$ times scalar 1, a unit column $q_a$, or a conjugate cross product $\overline{q_a\times q_b}$. A scalar result multiplies the identity. The block matrix is
$$
 M=g\,\det G_{J,J}\sum_{ij} C_{ij} f_i f_j^* .
$$
Here $g$ is the product of the four local weights, or a product of at most two nonnegative endpoint distances for each of the first three weights. The code checks the full polynomial against a list of these products. The empty determinant is one. The expansion of the outer product of conjugate cross products is the difference
$$
 \det G_{r,c} I-Q_c\operatorname{adj}(G_{r,c})Q_r^*
$$
for the two ordered lists $r,c$ of length two, with $Q_r$ the corresponding column matrix. This follows by expanding the two alternating tensors. It also covers equal lists. The determinant multiplier is a principal minor. Thus every $M$ is positive semidefinite.

The accumulated functional uses the four tests of the [pure-cost certificate](../qutrit-pure-cost-exclusion/Result.md#positive-matrix-polynomials-and-basis-losses). Here the three assigned costs are arbitrary.
* S contributes $\operatorname{tr}(A_i M)$.
* R requires $M=mI$ and contributes $m(s_i-s_j/R)$.
* B contributes $\operatorname{tr}[A_i((1-2\alpha)\operatorname{tr}M\,I-M)]+\operatorname{tr}[A_j(M-\alpha\operatorname{tr}M\,I)]$, a sum of binary basis losses by spectral decomposition.
* T adds $M$ to the triple effect for assigned label $i$ and contributes $\operatorname{tr}((A_i-\alpha s_i I) M)$.

The first three are nonnegative pointwise. T will be balanced after averaging. The positive target is $\delta s_*= \delta$ for the distinguished label $*$. Each additional signed term is zero. It is the product of the four weights and an overlap monomial times the displayed difference with lists of length three, or times a four-by-four Gram determinant. For length three the difference vanishes by inversion when the column matrices are nonsingular and by continuity in general. For length four the Gram determinant is zero by rank. These zeros may be used separately in each of the channels below.

## Contraction of words

The three channels use the same polynomial calculus.
* Channel 0 evaluates the total functional, including target, against the cost at position 0. Relabelling places each tested cost there.
* Channel 1 holds the first three labels fixed as an unordered triple. It evaluates the sum of their T effects minus one third of the trace of the sum times $I$.
* Channel 2 holds the same triple fixed and distinguishes one of its labels, now in position 0. It evaluates three times the trace of that effect minus the trace of the sum. A contribution to a single effect has coefficient 2 for that label and $-1$ for each other label.

A term is $\prod u_i^{e_i}$ times a directed overlap monomial, with terminal $I$ or $q_a q_b^*$. Hermitian parts are used, so an adjoint has the same value. The representation includes the position $t$ of the distinguished label. Any permitted relabelling moves $t$ as well. In channel 0 the two outer indices cannot include the tested cost label, since such a term vanishes. The verifier checks that the counts of each phase and conjugate phase agree.

Pin position $t$, the one or three channel positions, and all positions present in the term. Consider a remaining used position $j$ outside the channel and distinct from $t$, with $e_j=1$ and at most one projector occurrence. If the others are pinned at $J$, the conditional average replaces $u_j P_j$ by
$$
 \frac{2I-\sum_{i\in J} u_i P_i}{6-|J|}.
$$
With zero projector occurrences replace $u_j$ by $(6-\sum_{i\in J} u_i)/(6-|J|)$. The word with $I$ substituted joins the incoming and outgoing edges or the terminal columns. A diagonal edge always becomes one. Repeat until no such contraction remains. A fixed distinguished weight can be evaluated directly.

For a scalar terminal on three vertices an unpaired directed triangle can be removed with the length-three difference above. In the determinant expansion, if the remaining edges are symmetric under reversal, both oriented triangle terms have the same Hermitian part and their combined coefficient is two. Otherwise keep the opposite orientation on the right. The absolute imbalance of the two cycle orientations decreases under substitution. Channel 2 retains its scalar terminal without this substitution.

The checker collects like terms under the allowed permutations, taking the Hermitian part of each. The residual operator or scalar is bounded by the sum of absolute coefficients times upper bounds on weight powers. A second valid bound expands each doubled weight at the midpoint of its allowed interval in a variable of modulus at most one. After gathering these powers, use absolute coefficient sums again. Denote the smaller bound per channel by $\sigma_0,\sigma_1,\sigma_2$. Every terminal has norm at most one. Thus the absolute value of the functional is at most $R\sigma_0$.


## Cost of balancing

To make the counting explicit, sum the averaged T effects separately for each physical unordered triple $J$. Write these effects as $T_{J,i}$, $i\in J$. Put
$$
 U_J=\sum_{i\in J}T_{J,i},\quad D_J=U_J-\tfrac13\operatorname{tr}(U_J)I,\quad
 b_{J,i}=3\operatorname{tr}(T_{J,i})-\operatorname{tr}(U_J).
$$
A single reduced term of channel 1 is averaged with total mass one over triples of its type and over the remaining positions. Therefore the sum over $J$ of its operator norm contributions is at most its absolute coefficient bound. In channel 2 the corresponding average is over pairs $(J,i)$, since the mark at position 0 distinguishes one member of the assigned triple. Pinning those positions throughout the contractions preserves these sums as indexed arrays. The triangle inequality gives
$$
 \sum_J\|D_J\|\le\sigma_1,\qquad
 \sum_{J,i\in J}|b_{J,i}|\le\sigma_2.
$$
This formulation uses averages of full permutations. No extra factorial multiplies either bound.

Correct each effect by adding
$$
 -D_J/3-b_{J,i} I/9+e_J I,\qquad
 e_J=\|D_J\|/3+\max_{i\in J}|b_{J,i}|/9.
$$
These increments lie between zero and $2e_J I$. The corrected triple has equal traces and sums to that common trace times $I$. By the [three-effect argument](../qutrit-pure-cost-exclusion/Result.md#positive-matrix-polynomials-and-basis-losses), it has nonnegative loss. Each increment contributes at most $2R e_J$ to loss. Thus the original T contribution is bounded below by $-6R\sum_J e_J$, hence by $-R(2\sigma_1+2\sigma_2/3)$. Combining with the upper bound for channel 0 gives the necessary condition
$$
 \delta\le R(\sigma_0+2\sigma_1+2\sigma_2/3).
$$
The exact verifier requires a strict violation. All these coefficients may be kept in the common integer scale of the file. The checker uses rational arithmetic and fraction-free positive pivot tests. The scientific-notation units in the log describe integer upper and lower bounds.
