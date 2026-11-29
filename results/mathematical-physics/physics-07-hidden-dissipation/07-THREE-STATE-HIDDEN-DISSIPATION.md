# Equilibrium and minimum hidden dissipation for a three-state renewal model

Consider a time-homogeneous continuous-time Markov chain with three states, all six rates strictly positive, where state 0 is observed separately but states 1,2 appear as the same symbol. Use entropy-production rate in units k_B=1, not heat in joules without a thermodynamic model. Let the visible-state exit rate be a>0, hidden-state entry probabilities alpha and 1-alpha, hidden-state exit rates to 0 be u,v, and hidden switching rates 1->2 and 2->1 be b,c. We use stationarity.

**Observation.** The entire observed law is alternating renewal: each visit to 0 regenerates, the visible dwell is Exp(a), independent of the hidden dwell that follows, and all cycles are iid. The transform of the hidden dwell density, derived by solving the 2x2 first-step equations or inverting the killed generator, is
    F(s)=(m s+D)/(s²+T s+D),
    m=alpha u+(1-alpha)v, T=u+v+b+c, D=uv+u c+v b.
The denominator factors (s+l)(s+h) for 0<l<h: the discriminant of the killed operator is [(u+b)-(v+c)]²+4bc>0 and T,D are positive. For a nonexponential law all three coefficients are observed; for a canceled pole the law is exponential and is handled directly. With strictly positive b,c, h>max(u+b,v+c)>max(u,v), so m<h.

## Exact equilibrium criterion

There is a reversible strictly positive three-state realization if and only if the hidden dwell is exponential or its two-pole density is a nonnegative mixture of exponentials. The latter is equivalent to m>=l (m<h); in the two-pole case actually m>l. Indeed the mixture weights on the rate-l and rate-h exponential densities are (h-m)/(h-l) and (m-l)/(h-l), respectively.

Necessity: at detailed balance let pi be stationary and K the hidden killed matrix. The entry vector equals pi_i times the exit rate r_i divided by the common excursion flux J. Therefore the dwell density is the weighted quadratic form <r,exp(Kt)r>_pi/J. Detailed balance makes K self-adjoint in this inner product and strictly negative, so expanding in its orthonormal eigenbasis gives nonnegative weights. An exponential law can be realized with both exits equal to the observed hidden rate, any positive entry probabilities, and hidden switching satisfying detailed balance with those exit flows.

For the remaining sufficiency and optimum, sort the two hidden exits u>v, and put
    alpha=(m-v)/(u-v),
    b=(u-l)(h-u)/(u-v),  c=(l-v)(h-v)/(u-v).
These are exactly the scalar constraints solving the invariants. With m in (l,h), fix any u in (m,h). Vary v in (0,l), giving all positive rates and exact data. Define
    X=alpha b v,   Y=(1-alpha)c u.
Detailed balance is equivalent to X=Y by the cycle criterion. The ratio X/Y is continuous, tends to zero as v goes to 0, and tends to infinity as v goes to l. Hence some strictly positive realization attains entropy production zero.

## Observable two-variable formula for the exact minimum when m<l

When m<l, every positive realization has l<u<h and 0<v<m, after relabeling; conversely every point of that rectangle is realized by the displayed rates. To see necessity, alpha in (0,1) gives v<m<u, the larger killed eigenvalue is >max(u,v), and positivity of b then forces u>l. Sufficiency follows from the positive rate formulas. There is no u=v exception in a genuine two-pole law because equal exits give an exponential dwell. Thus the rectangle loses no physical realization.

The hidden expected occupation times per excursion are tau_1=(alpha v+c)/D and tau_2=((1-alpha)u+b)/D. One excursion consists of the visible dwell plus the hidden dwell and J=1/[1/a+(T-m)/D] is the stationary number of excursions per unit time. The net current per excursion around 0->1->2->0 is alpha-u tau_1=(X-Y)/D on each edge, by conservation. The product of the three stationary edge-flow ratios along the cycle is X/Y (all stationary probabilities cancel). Therefore the **sharp** entropy production rate among all positive three-state realizations is
    sigma_min = (J/D) min_(l<u<h, 0<v<m) (Y-X) log(Y/X),
    X = v(m-v)(u-l)(h-u)/(u-v)²,
    Y = u(u-m)(l-v)(h-v)/(u-v)².
This is an exact finite-dimensional minimization of known observable quantities, not a closed-form minimizer. Every point in this objective is a physical realization and every realization appears, so it is not merely a relaxation. The minimum is attained in the interior: as the rectangle boundary is approached, X tends to zero, whereas
    Y >= l(l-m)²(h-m)/h² > 0.
The denominator u-v is bounded away from zero and <=h. Consequently the objective tends to infinity on every boundary, and continuity gives a strictly interior minimum and a compact domain for certified computation. Moreover
    X/Y <= [v(h-u)]/[u(h-v)] <= b0=m(h-l)/(l(h-m))<1,
since (m-v)/(l-v) and (u-l)/(u-m) are <=1. The explicit positive lower bound (J/D)[l(l-m)²(h-m)/h²](1-b0)log(1/b0) applies uniformly, even though the observed two-symbol path itself is time-reversal invariant. The latter follows by reversing the stationary alternating renewal process: complete independent dwell intervals in both directions have their own symbol's dwell law, and the interval containing the origin has the usual length bias and a uniform placement within it.

The result fixes total state count at three, with time-homogeneous positive finite rates and one separately observed state. It does not lower-bound every larger-dimensional realization or identify physical heat. Related variational work: Aznagulov, https://arxiv.org/abs/2609.14623. See especially the discussion of exact renewal laws; this note makes no claim of priority.
