# Extremes of nested cycle partitions

**Pomirleanu Vlad-Andrei · 2 December 2026**

## Statement

Choose a labeled nested cycle partition of n uniformly, with a component consisting of directed cycles of distinct lengths. Let X_n count components, M_n be the greatest component size and L_n the greatest length of any individual cycle, including the outermost ones. Put A=e^(−γ), s=√(A/n), μ=A/s and w exp(w)=μ. Then

    ((X_n−μ)/√(μ/2), s M_n−log μ, s L_n−w)

converges jointly to independent standard normal, standard Gumbel, and standard Gumbel variables. In particular the unscaled centers for M_n and L_n differ by (log w)/s.

## Generating functions and coefficient control

A directed j-cycle contributes z^j/j. Thus P(z)=∏_(j≥1)(1+z^j/j) includes the empty component, Q=P−1, and the total size EGF with component mark u is exp(uQ). Put q_j=[z^j]Q for j≥1. For any fixed α in (1/2,1), q_j=A+O(j^(−α)). Indeed H=(1−z)P=(1+z)e^(−z) exp(Σ_(j≥2)(log(1+z^j/j)−z^j/j)). The coefficient norm Σ(1+k)^α|h_k| is submultiplicative because 1+k+l≤(1+k)(1+l). The norm of the logarithmic summand is bounded by Σ_(m≥2)(1+mj)^α/(m j^m)=O(j^(α−2)). Thus H has finite norm and q_j is its j-th partial coefficient sum. H(1)=lim_(N→∞)(N+1)exp(−Σ_(j=1)^N 1/j)=A. In particular q_j is bounded and eventually positive uniformly.

Write Q=A/(1−z)+E and D=r d/dr. For k=0,1,2,3 we have D^k E(r)=O((1−r)^(α−k−1)) as r→1 by summing j^(k−α)r^j and including the constant term.

## A uniform saddle step

For u in a fixed small real neighborhood of 1 set r=1−s√u, a=u DQ(r), b=u D²Q(r). Then a−n=O(s^(α−2)+s^(−1)), b∼2A s^(−3)u^(−1/2), and u D³Q(r)=O(s^(−4)). The angular Cauchy exponent for [z^n]exp(uQ) has linear term i(a−n)θ and quadratic term −bθ²/2. Uniformly for |θ|≤s^(3/2)log(1/s), the linear term is o(1) because α>1/2, and the third-order error is O(s^(1/2)log³(1/s))=o(1).

On the complement, eventual q_j≥c>0 gives Q(r)−Re Q(r e^(iθ)) ≥ cΣ_(j≥1)r^j(1−cos jθ)−O(1). The sum equals r(1+r)(1−cos θ)/((1−r)((1−r)²+2r(1−cos θ))). It is at least c′log²(1/s) throughout the complement, for |θ|≤π. The complementary integral is therefore o(b^(−1/2)). The resulting coefficient estimate is

    Z_n(u) = [z^n]exp(uQ(z)) = r^(−n) exp(uQ(r)) (2πb)^(−1/2) (1+o(1)).

This same estimate holds with the extra factor exp(−uB(r)) if the exponent is u(Q−B), whenever B has nonnegative coefficients, B(r)=O(1) and DB(r)=O(s^(−1)log(1/s)). On the central arc |B(r e^(iθ))−B(r)|≤|θ| DB(r)=o(1), and the factor on the complement has modulus bounded by exp(uB(r)).

## Mark the two extremes

Fix real x,y and set m=floor((log μ+x)/s), l=floor((w+y)/s). Define B_M=Σ_(j>m)q_j z^j. Define B_L as the difference between the full product P and the product restricted to constituent lengths at most l. The series B_I enumerates components counted in both. The union B=B_M+B_L−B_I has nonnegative coefficients. The joint cutoff event has numerator [z^n]exp(u(Q−B)) with any component mark u.

At u=1, B_M(r)∼A r^(m+1)/s→e^(−x). For S_l=Σ_(j>l)r^j/j, averaging 1/j against the geometric tail gives S_l=r^(l+1)/(s l)(1+O(1/(s l))). The discarded factors have total log S_l+O(S_l²), so B_L(r)∼P(r)S_l(r)→e^(−y), since P(r)∼A/s and μ=w exp(w).

For the overlap, mark at least one cycle of length j>l, remove it, and bound the remaining component coefficients by a constant C using P. If j≤m the remaining size must be at least m+1−j. Then

    B_I(r) ≤ (C/s)(r^(m+1) Σ_(l<j≤m)1/j + Σ_(j>m)r^j/j)
           = O(log(m/l)+1/(s m)) = o(1).

The absolute derivative bounds DB_M(r)=O(s^(−1)log(1/s)) follow from the geometric tail. Coefficientwise B_L≤P S_l, so its derivative obeys the same bound, using DP=O(s^(−2)), S_l=O(s) and DS_l=O(log(1/s)). The union is dominated coefficientwise by B_M+B_L. These bounds and all three radial limits persist for u=exp(t/√(μ/2)) with fixed real t, since 1−r=s√u=s(1+O(√s)), so both thresholds change by o(1) in the scaled exponent. The marked saddle ratio therefore contributes exp(−e^(−x)−e^(−y)).

## Gaussian count and joint identification

For δ=t/√(μ/2) and u=e^δ, u A/(1−r)−n log r=2μ√u+(A/2)u+O(s). The difference uE(r(u))−E(r(1)) is O(|δ|s^(α−1))=o(1) by differentiating in u. The log ratio of b tends to zero. Therefore log Z_n(u)−log Z_n(1)−μδ → t²/2. Multiplying by the cutoff saddle ratio gives convergence of the corresponding truncated MGF to exp(t²/2) exp(−e^(−x)−e^(−y)). Divide by the cutoff probability at t=0 and use MGF convergence for the conditional Gaussian limit. This gives the stated joint limit for every real x,y.

## Sources and replay

Sources: [Riedel's original model](https://combinatorialsums.risc.jku.at/papers/ncp-comp2.pdf), [Flajolet et al. on distinct-cycle coefficients](https://arxiv.org/abs/math/0606370), and [Zeindler's weighted permutation theorem](https://doi.org/10.1002/rsa.20989) for the whole-component marginal. The joint statistic includes the internal-cycle scale and the overlap bound above. No priority claim or Lean verification. The [exact count replay](verify_extremes.js) runs with Node.js. It checks finite counts, while the asymptotic claim follows from the proof.
