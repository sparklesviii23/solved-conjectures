# A strict counterexample has rational data on a full contact simplex

Write $D_v(X)=vX+(1-v)\operatorname{tr}(X)I/d$. The assertion is that $D_v(E)$ belongs to the convex hull of labeled projective measurements for every finite POVM $E$. Compactness of that hull in each finite label space makes a failure strictly separable.

## Reducing the physical contact to one open stratum

In dimension $d=3$ or $4$, a strict counterexample at the Hesse benchmark exists if and only if there is one at a rational $v$ strictly below that benchmark with the following properties:

* There are exactly $d^2$ labels. The effects are positive multiples of linearly independent rank-one projectors and sum to the identity.
* The effects and the Hermitian costs $A_i$ have entries in $\mathbb Q(i)$. Every $A_i$ is positive semidefinite of rank $d-1$, and $A_iE_i=0$.
* Every labeled basis $(x_j,i_j)$ satisfies $\sum_j x_j^* A_{i_j}x_j>(1-v)\sum_j\operatorname{tr}A_{i_j}/d$.

For the reverse implication set $W_i=(1-v)\operatorname{tr}(A_i)I/d-A_i$. Then $D_v(W_i)=-vA_i$ and the noisy POVM optimum is zero by contact. The projective support is strictly negative by compactness. Simulability at a greater visibility would imply simulability at the smaller one by adding white noise.

For the forward direction use the dual majorant $Y\succeq D_v(W_i)$ at the noisy Helstrom optimum for a strictly separating witness. Its complementary costs $A_i=Y-D_v(W_i)$ vanish on the supports of the optimizing effects. Subtracting the common matrix $D_v^{-1}(Y)$ and positive rescaling gives the third inequality. Resolve the optimal effects into rays and take a vertex of the nonnegative weights giving the identity. This leaves at most $d^2$ positive weights with their original costs. Discarding unused labels preserves strict separation, and duplicating a retained label with its cost preserves the projective support. Split positive weights to reach exactly $d^2$ nonzero labeled rays. The associated Parseval matrix $V$ has $d$ orthonormal rows.

Here is why the independence and rationality restrictions are legitimate even at splitting boundaries. Complete $V$ to a unitary of size $d^2$. The determinant of the Hermitian coordinates of the $d^2$ column outer products of its first $d$ rows is real analytic in this unitary. It is nonzero somewhere: the $d^2$ rays $e_i,e_i+e_j,e_i+\mathrm i e_j$ for $i<j$ give independent outer products, and whitening their sum by an invertible congruence preserves independence. Since the unitary group is connected, the nonzero locus is dense. Gaussian-rational unitaries are dense too. An arbitrarily small phase rotation avoids eigenvalue $-1$; rational approximation of the entries of the skew-Hermitian inverse Cayley transform, followed by the Cayley transform, gives rational unitaries. Hence the original Parseval tuple can be approximated by one with independent, nonzero, Gaussian-rational effects summing exactly to $I$. The two density statements combine since independence is open. The projector $P'_i=E'_i/\operatorname{tr}E'_i$ is rational.

Choose positive definite rational matrices $B_i$ close to $A_i+\eta I$ and set $A'_i=(I-P'_i)B_i(I-P'_i)$. They have exactly the required kernel and rank and approach $A_i$ as the changes and $\eta$ tend to zero. The score depends continuously and uniformly on the costs, since the unitary group is compact and the number of assignments finite. Thus strict separation survives all changes and then a small decrease to rational visibility. The displayed rational frame examples in both dimensions check independence, completeness and corank exactly. [Frame example verifier](ququart/check_generic.py)

These reductions concern strict counterexamples. Proving the universal inequality on this dense class is sufficient for the conjecture, by the contrapositive. Finding Hesse as an equality point does not establish the inequality on the dense class.

## An exact finite feasibility problem for dimension three

For a fixed multiset of three reported labels $i_1,i_2,i_3$, minimize $\sum_j\operatorname{tr}(A_{i_j}X_j)$ with $X_j\succeq0$, $\operatorname{tr}X_j=1$ and $\sum_j X_j=I_3$. Its optimum is exactly the least projective cost on this multiset. If an extreme point had three effects of rank at least two, their traceless supported Hermitian perturbations would have combined real dimension at least nine against eight traceless completeness constraints. It therefore has a rank-one effect, automatically a projector. The other effects are complementary on its two-dimensional orthogonal space and simultaneous diagonalization writes them as a mixture of the two ONB assignments. This argument keeps repeated reports.

Put $\alpha=(1-v)/3$. For a strict failure on the multiset, strong SDP duality provides a Hermitian $Y$ and three scalars $t_j$ satisfying
$$
 A_{i_j}-Y-t_jI\succ0,\qquad
 \operatorname{tr}Y+\sum_j t_j>\alpha\sum_j\operatorname{tr}A_{i_j}.
$$
The primal has the strict feasible point $X_j=I/3$. A sufficiently small decrease in $Y$ makes every slack positive definite while preserving the strict objective inequality. Rational matrices and scalars then suffice by openness. Conversely, pairing these inequalities against a basis proves strict failure immediately.

For nine labels there are exactly $\binom{11}{3}=165$ multisets, including repeats. Give each multiset its own dual matrices and scalars. Together with the contact conditions above these are one finite existential real polynomial feasibility problem (use real and imaginary parts, principal minors, and denominators cleared on positive traces). One may use $t_3=0$ *for the third slot multiplier* by the dual scalar gauge if desired. The Hesse benchmark can be represented by its isolating cubic. This eliminates the universal quantifier over bases in the qutrit counterexample search. An exact positive solution can be checked in plain Python; a resolution in the other direction requires proving infeasibility for the whole system. Solver nonconvergence leaves that question open.

For a proposed ququart witness the dense rational reduction is the same. Three trace-one qutrit effects have a special extremal structure and the corresponding four-slot constraint is generally a relaxation in dimension four. The earlier [two-plane formula](../global-door/geometry/Geometry.md) gives a complete compact-polynomial test for a strict ququart roof after enumerating the four-label multisets.

## An exact end-to-end test near the Hesse threshold

The [included tuple](strict-gap/rational_hesse.json) uses three cyclic groups of rational approximations to the Hesse rays and costs $I-P_i$. Its nine rational effects are independent and exactly normalized. At $v=0.79312843$ every labeled basis fails, with minimum certified cost margin $14643/500000000000$. At the exact Hesse threshold one explicit rational projective basis passes: its visibility exceeds that threshold by more than $6\times10^{-15}$. The checker proves the last sign in the cubic number field via a rational polynomial comparison. These claims bracket the dual contact test for this fixed witness; no lower bound on that POVM against every other witness follows from one passing basis.

Run `python3 -IS strict-gap/check_qutrit.py` from this directory. The optional `--below-hesse` flag rejects this regression example by design and requires a strict counterexample at a rational visibility below the conjectured root. Arithmetic in the replay is exact. The separate NumPy proposal script is unnecessary for verification. [Checker](strict-gap/check_qutrit.py)

## A smaller non-scalable case for the flag witness proof

There is a structural restriction on the first case outside the sharp flag theorem. Take a list of qutrit reward projectors $P_i$ spanning the qutrit space and the same common offsets as in [the sharp flag theorem](ququart/Tilted-selection.md). The depolarized useful block is $vP_i+CI$, with a zero default label. Choose an optimal Helstrom majorant $Y$ on the qutrit and set $B=(Y-CI)/v$. Then $B\succeq P_i$ for all useful labels and $B$ is positive definite because their ranges span the qutrit. Each nonzero useful optimal effect is rank one: the slack is $v(B-P_i)$, a rank-one update of an invertible matrix. If $R=\psi\psi^*$ is its normalized ray, complementarity gives
$$
 B\psi=P_i\psi,\qquad \operatorname{tr} R (B^2-B)=0.
$$
The identity follows from $\|P_i\psi\|^2=\langle\psi,P_i\psi\rangle$. If $B^2=B$ then $B=I$, and $Y=(C+v)I$. For a positive $Y$ the default effect vanishes and the active rays are the original $P_i$, proving scalability. If $Y=0$, reporting the default on the qutrit already achieves its optimal value. In every other case the useful contact rays lie in a proper linear hyperplane in the nine-dimensional Hermitian matrix space. Keeping their sum and the default effect fixed, a conic weight vertex uses **at most eight** independent useful rays. The useful part of the flag, if any, can be assigned to any retained useful label since all have the same flag entry. For ordinary qutrit rank-one reward discrimination without a default, summing the displayed identities gives the additional restriction $\operatorname{tr} B^2=\operatorname{tr}B$.

Thus replacing the sharp proof's scalability assumption by arbitrary spanning reward rays leads to a smaller class of tilted qutrit contacts satisfying an explicit common quadratic equation. An inequality at the desired threshold on those tilted contacts is still missing.
