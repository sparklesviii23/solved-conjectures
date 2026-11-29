# Closed-form minimum for three-state hidden dissipation

This completes the optimization in 07-THREE-STATE-HIDDEN-DISSIPATION.md. All six transition rates are strictly positive, observation distinguishes 0 from the merged pair {1,2}, and stationarity is assumed. Let a be the observed rate of leaving state 0. Write the nonexponential hidden dwell transform as (ms+D)/(s²+Ts+D), with T=l+h, D=lh and 0<l<h. If m>=l, or if the dwell is exponential, the minimum is zero by the equilibrium construction in the companion note.

For the dissipative case 0<m<l, define
    beta=D/(T-m),  d=sqrt(1-m/beta),  g=(T-2beta)/(2beta),
    J=1/(1/a+1/beta).
Then 0<d<1 and g>d. Indeed m<beta<l, with beta-m=(l-m)(h-m)/(T-m)>0, and g²-d²=(h-l)²/(4beta²)>0. The **exact minimum entropy production rate** (k_B=1) is
    sigma_min = J [ 4d atanh(d) + 2d atanh(d/g) ].
It is attained, up to swapping labels of the two hidden states, by the unique minimizer
    0->1: a(1-d)/2         0->2: a(1+d)/2
    1->0: beta(1+d)        2->0: beta(1-d)
    1->2: beta(g-d)        2->1: beta(g+d).
All these rates are strictly positive. This concerns exactly this three-state architecture, not arbitrary extra hidden states or noisy observations.

## 1. Reparameterizing any realization without losing constraints

As in the companion note use u,v for the hidden exits and b,c for the internal 1->2 and 2->1 rates. Relabel so u>v. Let q and 1-q denote the hidden stationary proportions conditional on being hidden. The expected times spent in 1,2 per excursion are q/beta and (1-q)/beta, by the known mean hidden waiting time and renewal-reward formula. Let K be the killed row generator on these states, and conjugate -K by diag(sqrt(q),sqrt(1-q)), putting it in an ordinary real orthonormal space. In that space represent the conjugate in the orthonormal basis
    e=(sqrt(q),sqrt(1-q)),   f=(sqrt(1-q),-sqrt(q)).
Call the resulting matrix B. Its (1,1) entry is beta: the mean exit rate weighted by the conditional occupancy is one exit per mean hidden dwell. Trace and determinant then force
    B/beta = [[1, z-k],[z+k, T/beta-1]],   k²=d²+z².
To see the off-diagonal product, det(B)/beta²=D/beta² and T/beta-1 is already fixed, giving z²-k²=m/beta-1. The first-column off-diagonal is positive since it is proportional to u-v; hence k>0. Let y=2q-1, w=sqrt(1-y²)=2 sqrt(q(1-q)). Matrix multiplication in the physical hidden-state basis gives the two normalized internal stationary fluxes (flux per unit excursion rate J); their sum and absolute difference are
    S = g w²+z y w,     j=k w.
For example the off-diagonal entries of the physical conjugate, divided by beta, are -g w-z y+k and -g w-z y-k; multiply their negatives by w/2 to get the fluxes. Thus S>j>0. The two visible edges have oriented entry and exit probability distributions A=(alpha,1-alpha) and E=(qu/beta,(1-q)v/beta), with each summing to one.

## 2. The visible edges attain their cheapest value at symmetry

The observable initial hazard gives m/beta = sum_i A_i E_i/q_i, where (q_1,q_2)=(q,1-q). By Cauchy--Schwarz their affinity C=sum_i sqrt(A_i E_i) is at most sqrt(m/beta)=sqrt(1-d²). The visible contribution per excursion is the sum of the two Kullback--Leibler divergences, written as sum_i(A_i-E_i)log(A_i/E_i).

For arbitrary positive probability vectors of this form, set weights p_i=(A_i+E_i)/2, contrasts r_i=|A_i-E_i|/(A_i+E_i), and t_i=sqrt(1-r_i²). Then C=sum_i p_i t_i and the above divergence is 4 sum_i p_i F(t_i), where F(t)=sqrt(1-t²) atanh(sqrt(1-t²)). This F is decreasing and strictly convex. With r=sqrt(1-t²), differentiation gives
    F'(t)=-(t/r)atanh(r)-1/t,
    F''(t)=-atanh(r)/r³+1/r²+1/t²>0 for 0<r<1,
because atanh(r)<r/(1-r²); limits handle r=0. Jensen and C<=sqrt(1-d²) give a visible cost at least 4d atanh(d). At y=z=0 the two distributions are reversed copies with contrasts d hitting this bound.

## 3. Sharp internal-edge bound

The internal cost per excursion is 2j atanh(j/S). If j>=d, use
    S/j=(g w+z y)/k <= sqrt(g²+z²)/k <= g/d.
This yields cost at least 2d atanh(d/g), with equality possible in this range only if j=d and z=0, since g>d.

Now let r=j/d in (0,1) and G=g/d>1. Using w=j/k and k²=d²+z², set x=d²/k² in (0,1]. Then
    S/j <= G r x+sqrt((1-x)(1-r²x)).
The right side is concave in x (geometric mean of nonnegative affine functions plus a linear term). It starts at 1 when x=0. Its derivative there is G r-(1+r²)/2, so feasibility S/j>1 requires r>G-sqrt(G²-1). In that case it has an interior maximum; writing eta=arcosh(G), solving the one-variable derivative gives that maximum as
    [G(1+r²)-sqrt(G²-1)(1-r²)]/(2r)=cosh(eta+log r).
For a direct algebra check, put q0=(1+r²)/(2r²), c0=(1-r²)/(2r); the square root equals sqrt(r²(q0-x)²-c0²). The stationary condition gives q0-x=G c0/(r sqrt(G²-1)); substituting gives the displayed maximum, with x in (0,1). Consequently the cost is at least 2d r log(coth((eta+log r)/2)). For 0<s<=eta, the function e^s log(coth(s/2)) is strictly decreasing: the logarithm is integral_s^infinity dt/sinh(t), which is strictly smaller than 1/sinh(s) by sinh(s+t)>e^t sinh(s) for t>0. With s=eta+log r, it follows that the cost is strictly greater than 2d log(coth(eta/2))=2d atanh(d/g) for every r<1.

Combining the two ranges proves the internal bound and its unique equality condition y=z=0 (k=d, w=1). At that point both independent lower bounds attain equality. The rates in the theorem follow from the displayed conjugation and visible flows; substituting recovers the observed m,D,T and the visible rate a. Multiplying the per-excursion dissipation by J proves the claimed exact minimum.

## Scope and reproducibility
The companion note proves the exhaustive positive-rate parameterization, the observed-data criterion and the renewal reduction. This proof uses only those invariants and elementary inequalities. Run verify_07.py for exact rational invariant checks and verify_07_optimum.py for numerical formula/inequality checks; the checks are not the proof. Related fixed-architecture entropy inference: Aznagulov, https://arxiv.org/abs/2609.14623. No novelty claim.
