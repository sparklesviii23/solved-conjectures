# Two finite-temperature obstructions

Consider the isotropic normalized costs A_i=(I−P_i)/(d−1). At inverse temperature β write a=β/(d−1) and X_i(u)=Tr(P_i uu*). For any prior w the common visibility-dependent factor in Z is exp[−β(v+1/(d−1))]. What remains is the Haar expectation of the product of Σw_i exp(aX_i) over the columns. The derivative threshold can differ substantially from the partition threshold.

## A cap valid even for optimized weights

Fix a tuple of column labels before Haar averaging. Conditional on earlier columns, the next column is spherical in an m-dimensional residual space. The squared overlap with its assigned ray has the law of qX, with 0≤q≤1 and X distributed as Beta(1,m−1). Write J_m(a)=E exp(aX). On the last two columns, conditional Cauchy–Schwarz bounds the exponential product by J_2(2a); each column separately has a uniform spherical marginal in that two-dimensional space. Integrate the preceding columns backwards, bounding one conditional moment by J_m(a) at each step. The resulting product J_2(2a) times the product of J_m(a) for m=3 through d applies to every label tuple and hence to every prior. It also bounds the maximum over priors. It establishes no corresponding upper bound on the derivative.

For d=3 the resulting upper bound on the partition visibility at β=32 lies between 0.740069 and 0.740070. For d=4 it lies between 0.612098 and 0.612099. All smaller positive β have no larger partition threshold by convexity of the log moment generating function and its value zero at zero. Thus the partition test cannot reach 0.75 or 0.65 respectively at any temperature parameter in (0,32], even with optimized priors, on these admissible contacts.

## A finite frame with exact power-law results and tightly enclosed Gibbs values

Take a projective 128-design with positive cubature weights. One explicit construction uses Haar complex squared coordinates from independent stick variables with laws Beta(1,d−j), j=1,...,d−1, and independent uniform phases. Replace each stick by its 65-node Gaussian rule, and each phase by the uniform 129th roots of unity. Every balanced coordinate moment of degree ≤128 in each of the vector and its conjugate is exact. Phase cancellation reduces the surviving moments to stick polynomials of degree ≤128 individually. The shifted Jacobi degree-65 polynomial for each stick is checked for orthogonality in design_caps.py. Its roots are simple and interior by positivity of the measure, its Gaussian weights are positive by integration of squared Lagrange polynomials, and division by the node polynomial gives exactness through degree 129. Multiplying probability weights by d gives a finite Parseval POVM. This construction is an admissible adversary when outcome count is unrestricted.

For frame or trace priors the conditional one-column sum of exp(aX_i) is within the Taylor tail after degree 128 of its Haar value, uniformly in u. The numerator for X_i exp(aX_i) obeys the same estimate through degree 127. Their ratio encloses the expected column overlap under any induced Gibbs basis distribution. Put B=E exp(aX) and C=E X exp(aX) at a fixed column under the design labels. The partition threshold is bounded by the minimum and maximum of 1−d/(d−1)+(d/β)log B. The derivative threshold is bounded by the extremes of 1−d(1−C/B)/(d−1). The verifier compares rational Taylor intervals directly against exponential endpoints. All following numbers are lower endpoints of intervals of width one unit in the last displayed place. Columns headed cap refer to the proven upper-bound expression, not an attained value.

| β | d=3 partition | d=3 derivative | d=3 cap | d=4 partition | d=4 derivative | d=4 cap |
|---:|---:|---:|---:|---:|---:|---:|
|1|.021280|.042990|.215085|.008487|.017130|.218147|
|2|.043380|.088316|.261846|.017284|.035186|.241616|
|4|.089475|.183518|.345296|.035794|.074012|.286516|
|8|.184191|.370972|.468091|.076234|.161219|.363884|
|16|.349607|.629037|.609915|.166328|.351639|.475769|
|32|.545121|.812502|.740069|.336098|.626770|.612098|

For primal power k≤8 the per-column denominator is constant, so the basis remains Haar. The spherical ratio E[X^{k+1}]/E[X^k]=(k+1)/(d+k) gives exactly the contact visibility k/(d+k). Each separate effect in fact equals the depolarized input at this visibility, by the spherical integral against a fixed ray. For the uniform-frame-prior dual version, the column factor is (1−g+gX)^k with g=γ/(d−1) in [0,1]. Its conditional mean overlap is a convex combination of the monomial ratios for exponents 0 through k, bounded by the same value and attained at g=1. In particular even k=8 gives only 8/11 on this qutrit frame. These examples limit the specified laws; a binary or other additional strategy may perform better on the same contact.

## Exact worst-case score for the two canonical dual-power priors

For each fixed positive integer k, either canonical prior (w proportional to c or to cs) has **worst-case contact visibility exactly zero** over finite normalized tuples when γ is chosen per tuple. This is an infimum. It also holds if the better of the two priors is selected per tuple.

For the lower direction, at γ=0 the limiting reference law has Haar basis and independent labels. Its visibility is zero on every contact by the spherical first moment and positivity of the weighted trace. Continuity and positivity of the normalizer and trace give supremum at least zero over the allowed positive γ.

For the upper direction take the finite needle family in evaluator/canonical_dual.py, with rare label coefficient N⁻⁴ and trace N before common rescaling. Its ordinary labels have trace one. Let b be the rare prior mass and T the weighted mean trace before rescaling. For every admissible γ the visibility is bounded above by

    1 − [1−k/((d−1)N)]^d (1−b)^(d−1) (1−bN/T).

This follows from Bernoulli's inequality for each ordinary label factor, summing its diagonal costs over a full basis, and bounding the trace numerator from above. For either prior b≤N⁻³ and T≥1. For N large enough the displayed cap is at most dk/((d−1)N)+(d−1)/N³+1/N². It tends to zero uniformly over γ. The executable checks the finite normalized tuples and the upper expressions in exact rational arithmetic. This result applies to the specified dual strategy with the two priors. Different priors or a separate fallback strategy can change its worst case.
