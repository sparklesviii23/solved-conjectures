# Eliminating the comparison origin in Winter's conjecture

## Statement and scope

Use Winter's convention. Fix labelled full-dimensional convex polytopes with vertices $p_i\in\mathbb R^d$ and $q_i\in\mathbb R^e$, and a bijection inducing an isomorphism of their edge graphs. Assume every edge in Q is at most as long as its mate in P. Choose the marked point $y\in\operatorname{int}Q$. The comparison point $x\in\mathbb R^d$ in P's ambient space is unrestricted. This last quantifier comes from allowing arbitrary translations of P in Conjecture 1.2. The abstract uses the opposite naming convention. See [Winter, IMRN 2024, Conjectures 1.1 and 1.2 and Section 4](https://arxiv.org/pdf/2302.14194).

For probability weights a on the labels, let c_P(a) be their weighted mean in P and let V_P(a) be the weighted sum of squared distances to that mean. Define c_Q and V_Q likewise. Form the open ball in Q's ambient space with center c_Q(a) and squared radius V_P(a) − V_Q(a), taking the empty set when the difference is nonpositive.

**Origin elimination.** There is no x satisfying every radius constraint
`|x − p_i| ≤ |y − q_i|` if and only if y lies in one of these balls. One may restrict the weights to supports of size at most d+1 with affinely independent P vertices.

Consequently, for each edge-contracted pair without a label-preserving isometry, the strong conjecture for that pair is equivalent to these balls covering the whole interior of Q. A missed interior point gives simultaneous radius feasibility, even at tangency. This equivalence holds when the two dimensions differ. The ball family is continuously parameterized even on each fixed support.

## Proof

For every x and a, the weighted average of the squared constraint residuals is

    |x − c_P(a)|² + V_P(a) − V_Q(a) − |y − c_Q(a)|².

Inside the proposed ball this is strictly positive, so at least one constraint fails for every x.

Conversely, fix y and minimize the maximum residual
`F(x) = max_i (|x − p_i|² − |y − q_i|²)`. This continuous coercive function attains its minimum at z. The point z belongs to the convex hull of the p_i attaining the maximum there. Indeed, if outside, moving toward the nearest point of that hull strictly decreases each active quadratic to first order by the projection inequality. The finitely many inactive terms have a strict gap at z. A sufficiently short step therefore decreases F. By Carathéodory's theorem choose affinely independent active vertices with mean z for some probability weights a, on at most d+1 labels. Their weighted average residual at z equals F(z). Substituting x=z into the displayed identity gives exactly the squared ball radius minus the squared distance of y from its center. Infeasibility means F(z)>0, proving the claim. When F(z)=0 the minimizer satisfies every closed radius constraint. The argument works with singleton support and tied active sets.

If a label-preserving isometry exists already, identify the affine spans and the vertices using that isometry. Use any barycentric coordinates of y and average the residuals. The result is |x−y|², forcing x=y under feasibility. Thus this exceptional case introduces no marked-point ambiguity. For the two-interior-point comparison in the job description, restricting x to int(P) adds a condition. The equivalence above addresses the published strong conjecture. Any interior-cover proof settles the two-interior version as well. A missed point alone need not produce a comparison point interior to P.

## Attempt to break the reduction

One might try to restrict the balls to supports that are cliques of the common graph. This fails even for two noncongruent polygons. Take parallelograms with successive vertices 0,u,u+v,v, with u=(1,0) in both, v=(0,1) in P and v=(3/5,4/5) in Q. All four edge lengths equal 1 in both. On every clique the weighted variances agree, since for weights a they equal the sum over i<j of a_i a_j times the squared pair distance. Every clique ball is empty. Yet for the equally weighted opposite vertices u,v, the squared distances are 2 in P and 4/5 in Q. The ball has squared radius (2−4/5)/4=3/10 and contains its center, the interior midpoint of Q. Thus the comparison is infeasible at that point. Both edge graphs are exactly four-cycles since both generating pairs are independent. This is an obstruction to edge-only certification, not a counterexample to rigidity.

As a tangency check, take P=Q and arbitrary interior y. Every variance difference vanishes and the open-ball family is empty. The comparison point x=y realizes all equalities. Replacing positive coverage by a non-strict power inequality would give a false infeasibility test at c_Q(a)=y.

## What remains

Winter's Theorem 3.2 bounds the contracted realization's variance from above at Wachspress weights of P. Lemma 4.3 uses a separate comparison of the two weighted means to infer rigidity. The reduction here allows arbitrary weights and eliminates the comparison point by minimization. Knowing merely that the variance difference is nonnegative gives no covering radius large enough to reach a prescribed y. No proof is known here that the balls cover int(Q) for every noncongruent admissible pair. The argument and the two tests above are written Euclidean proofs, without a Lean or computational certificate.
