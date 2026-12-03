# Exact reduction on three flag copies and six plane rays

Represent the six plane rays by unit Bloch vectors \(n_i\) with \(\sum_i n_i=0\). Each independent triple pairs a plane edge \(ij\) with a flag label. Every positive partition corresponds to a perfect matching of the six plane labels, with independent flag permutations. The matching weights are proportional to \(\prod_{ij}(1-n_i\cdot n_j)^\alpha\). Let \(w_{ij}\) be the probability that an edge is present.

Average over flag permutations and relative phase between plane and flag. In each edge \(ij\), the plane parts of its two unnormalized endpoint effects have the form \((t_i I+b_i\cdot\sigma)/2\) and \((t_j I+b_j\cdot\sigma)/2\). Their flag entries are \(w_{ij}-t_i,w_{ij}-t_j\). The flag-labeled effect is their complement in \(w_{ij}I_3\). Thus exact positivity reduces to
\[
 \|b_i\|\le t_i\le w_{ij},\quad \|b_j\|\le t_j\le w_{ij},\quad
 \|b_i+b_j\|\le 2w_{ij}-t_i-t_j\le w_{ij}.
\]
At each plane label the endpoint traces sum to \((2+v)/3\) and the Bloch vectors sum to \(v n_i\). Normalization and flag symmetry give the flag marginals automatically. Conversely all these choices yield legal triple POVMs. This gives a small second-order cone program for each fixed exponent. The optional adaptive matching solver in the search code optimizes weights on matchings of this support only.

## Doubled trine and tripled flag

If the six plane labels consist of three distinct directions with multiplicity two each, those directions sum to zero and form a trine. Every positive matching contains each of the three distinct pairs once. For every exponent \(\alpha>0\), the threshold on this stratum is
\[
 v=\frac{16+18\sqrt2}{49}=0.8460376\ldots .
\]
To see this, normalize an edge's conditional effects by its mass. By permutation symmetry every plane slot has plane trace \(t=(2+v)/3\); the flag slot has plane trace \(2(1-v)/3\). In the plane of the Bloch trine let \(u\) be the unit bisector of the two input directions and \(d\) their unit difference direction. Reflection and endpoint exchange give slot Bloch vectors \(Au+Bd,Au-Bd\). Projection into the trine plane preserves feasibility, so those two coordinates suffice. Positivity is \(A^2+B^2\le t^2,\ |A|\le(1-v)/3\). The endpoint marginal projected along its target direction is \(A/2+\sqrt3 B/2\). Averaging over its two possible partners removes the transverse part. For \(v\ge0\) the maximum occurs at \(A=(1-v)/3,\ B=\sqrt{t^2-A^2}\). The largest feasible visibility consequently solves \(6v=1-v+3\sqrt{1+2v}\). At the positive root the displayed coefficients give the attaining blocks.

## Numerical exploration

An additional 2,933 floating-point evaluations of fixed-law reducible frames returned a lowest value of approximately \(0.812282\). On the symmetric \(2,2,1,1\) panel a separate two-parameter minimization returned approximately \(0.820381\). These searches give no certified minimum across either family. [SOCP](plane.py) · [Seeded search](stress.py) · [Lowest saved Bloch tuple](sample.json)
