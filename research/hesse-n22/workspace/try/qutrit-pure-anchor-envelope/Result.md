# Local necessary conditions with a pure anchor

The reduction below is exact. The searches for a separating function are numerical. They did not give a global certificate.

## Reduction for any number of labels

Consider the qutrit contact inequality at $V=0.79313$, with $\alpha=(1-V)/3$. Suppose that one nonzero cost is $s_0 Z$, where $Z=e_0e_0^*$ has rank one. Rescale to $s_0=1$. The paired effect $B$ has range in $e_0^\perp$. Split $B$ spectrally into ordinary rays, giving each the same cost $Z$. Keep the original label available as the anchor. Every assignment in the resulting problem maps back with the same loss. A zero cost wins by a constant assignment.

Write $p_i=u_i/3$ for the probabilities from the completed resolution $\sum_i u_iq_iq_i^*=I$. Choose phases so that
$$
 q_i=\sqrt{x_i}e_0+\sqrt{1-x_i}\,w_i,\quad
 h_i=\sqrt{1-x_i}e_0-\sqrt{x_i}\,w_i .
$$
Here $w_i$ is horizontal and unit. Under a strict separation the [binary bound](../qutrit-six-pure-support/Proof.md) gives $0\le x_i<0.637415$. In a horizontal unit complement $\eta_i$ of $w_i$, the ordinary cost is
$$
 A_i=a_i h_i h_i^*+b_i\eta_i\eta_i^*+c_i h_i\eta_i^*+\overline{c_i}\eta_i h_i^*,
 \qquad a_i,b_i\ge0,\quad |c_i|^2\le a_i b_i.
$$
Thus the prices are $s_i=a_i+b_i$. For a pair of independent draws $i,j$, use a horizontal unitary and simultaneous conjugation to set $w_i=(1,0)$ and $w_j=(d+ie,\sqrt{1-d^2-e^2})$ with $e\ge0$. The coordinates of the costs can change under this choice. The three equalities
$$
 \mathbb E x=1/3,\qquad
 \mathbb E \sqrt{x(1-x)}\,w=0,\qquad
 \mathbb E (1-x)ww^*=I_2/3
$$
are used before the pairwise coordinate change. The tests that combine them are invariant under the change.

## Local cone

Set $C_k=A_k-\alpha s_k I$ for the three labels $0,i,j$. Failure of all assignments implies the following weak inequalities.

* The six ordered binary tests require $C_k-C_l+V s_l I\succeq0$, since the other two columns incur cost $\operatorname{tr}C_l$ minus the cost on the first column.
* There is a traceless Hermitian $Y$ and there are three scalars $r_k$ of sum zero such that $C_k-Y-r_k I\succeq0$. Indeed the minimum of $\sum_k\operatorname{tr} C_k F_k$ over $F_k\succeq0$, $\operatorname{tr} F_k=1$, $\sum F_k=I$ equals the minimum over ordered bases. If all ranks are at least two, the real space of supported traceless perturbations has dimension at least nine and maps by addition into dimension eight. A nonzero kernel perturbation in both signs precludes extremality. A rank-one term is a projector, and the other two terms on its orthogonal plane have sum the identity of that plane. Diagonalizing them gives a mixture of bases. The dual of the displayed minimization attains its optimum by strict feasibility at $I/3$. Shift the dual matrix to trace zero, absorbing the scalar shift into the three multipliers. If their sum is positive, decrease a multiplier to make the sum zero.

[The oracle](pair.py) uses these constraints, normalized by setting $s_0+s_i+s_j=1$ separately in each local solve. All pointwise inequalities must be homogeneous so they can be transferred back to the common normalization $s_0=1$ before averaging.

## Linear searches

A function positive on every feasible local tuple and with nonpositive average over independent draws would give a contradiction. The free terms multiply the three expectation identities for one draw by functions of the other draw. The signed terms subtract kernels with nonnegative expectation, given by inner products of features of independent draws. The scalar harmonics use real parts of disk polynomials on the complex unit sphere in dimension two. This approach treats individual pairs as independent local problems and loses consistency of the costs across overlapping pairs.

* The [initial](init.log) and [larger](long.log) linear runs hit zero margin after the first separation step on 532 retained geometries.
* With prescribed means for $a,b$ and a bracket on the least price, [five](a1.log) [coarse](a2.log) [grid](a3.log) [tests](a4.log) [passed](a5.log) their stopping criteria. Two [follow-up](f1.log) [runs](f2.log) included 512 Sobol geometries and changed the feature degrees. Both missed a positive margin.
* The [two](c1.log) [price-band](c2.log) fits also specify $\mathbb E(s x)/\mathbb E s=0.3333$. Direct tests of the saved coefficients on fresh local rows gave [11 violations in 1,530](c1stress.log) and [19 in 1,532](c2stress.log).

These negative values are failures of candidate functions. No frame or separating cost tuple follows from a single local row. The [six-label game](../qutrit-pure-anchor-game/Result.md) checks actual resolutions.

## Replay

Run the searches on a separate copy with NumPy, SciPy, Clarabel and the adjacent modules. To test only the stored two-band fits use

~~~sh
export PYTHONPATH=../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python separate.py .65 .4 .3333 .25 6.26 1.05 9 3 c1 >c1stress.log
tail -6 c1stress.log
python separate.py 1 .5 .3333 .5 10.1 1.5 9 3 c2 >c2stress.log
tail -6 c2stress.log
~~~

The complete numerical commands are in [search.sh](search.sh).
