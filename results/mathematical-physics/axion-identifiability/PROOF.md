# Two offset plasma profiles and axion-mass identifiability

**Status:** an exact theorem and counterexample for a specified leading-order observation model. I did not find these exact statements in the targeted literature search, but do not claim priority. This is neither an experimental result nor a proof that axions exist.

## Observation model

Let the known longitudinal coordinate lie in [0,L]. Two runs have the same real but otherwise unknown transverse field profile B(z), with known relative intensity calibration, and known squared plasma-frequency profiles u(z) and u(z)+δ, where δ>0. Write s=m² for the unknown mass squared. Assume nonresonance s>max(u)+δ and a single observed polarization in the relativistic, weak-mixing (Born) model, without absorption. After absorbing a nonzero common coupling and gain into B, the exact data in that model are

    P_j(k) = | integral B(z) exp(i k φ_j(z)) dz |²,
    φ'_j(z) = s-u(z)-jδ,   j=0,1,   k=1/(2E).

Additive constants in φ_j have no effect. This is the [Fourier forward model of Marsh et al.](https://doi.org/10.1103/PhysRevD.105.016013). It is not asserted to describe stronger mixing, uncertainty in u or different unknown B profiles between runs.

Let [a,b] be the convex hull of B's essential support, with ℓ=b−a>0 and unknown a,b. B may have gaps or change sign inside. For the positive theorem require B integrable and bounded away from its possible edge singularities, and assume finite order of equal exponent r≥0 at both support endpoints:

    B(a+x)=A x^r + o(x^r),     B(b-x)=D x^r + o(x^r),     A D ≠ 0.

The two constants can have either sign. No value for r, the overall field amplitude, or the field shape is required. Taking r=0 includes a windowed field with jumps. Taking r>0 allows continuous turn-on of finite order; flat-to-all-orders profiles and unequal orders are not covered. With r≥0 this class has B in L².

## Theorem: curvature separates the mass from the unknown field

Suppose u is continuously differentiable, strictly increasing, and strictly convex on [0,L], and its derivative u' is convex. Then the two intensity spectra determine the mass and the interval [a,b] uniquely. Each spectrum need only be given exactly on a nonempty open k-interval. The theorem does not claim recovery of B.

**Proof.** Set q_j(z)=s-u(z)-jδ>0 and use the monotone variable x=φ_j(z). In x the amplitude is the Fourier transform of F_j(x)=B(z(x))/q_j(z(x)), extended by zero. Thus P_j is the Fourier transform of the autocorrelation C_j(w)=∫F_j(x)F_j(x+w)dx, with the sign convention immaterial because C_j is even. Both F_j and C_j have compact support. The intensity on the real axis is the restriction of the entire function given by Fourier-transforming C_j. Exact data on an open interval determine that function, hence C_j.

Write W_j=φ_j(b)-φ_j(a). The outer edge of C_j is precisely W_j: for small h>0, its only overlap at lag W_j−h is between x within h of φ_j(a) and x+w within h of φ_j(b). Expanding at those endpoints yields

    C_j(W_j−h) = K_j h^(2r+1) + o(h^(2r+1)),
    K_j = A D Beta(r+1,r+1) / [q_j(a) q_j(b)]^(r+1).

Indeed after substituting x=φ_j(a)+hv, v∈[0,1], the two leading factors are proportional to h^r v^r and h^r(1−v)^r. Their prefactors acquire q_j^{−(r+1)} from change of coordinate and density. The asymptotic hypotheses with nonzero coefficients give a dominated limit; K_j ≠ 0 proves the support edge even for signed fields. The power exponent determines r.

The widths give

    ℓ=(W_0−W_1)/δ,    M=W_0/ℓ,    s=M+μ(a),
    μ(x)=(1/ℓ)∫[x,x+ℓ] u(z) dz.

It remains to locate a on [0,L−ℓ]. For a trial left endpoint x define A_q(x)=M+μ(x)−u(x), D_q(x)=M+μ(x)−u(x+ℓ). On the nonresonant admissible x interval we have A_q>D_q>δ. The two coefficients give one scalar datum:

    (K_1/K_0)^(1/(r+1)) = A_q D_q / [(A_q−δ)(D_q−δ)].

The prefactor A D, which can be negative, cancels; the quotient is positive. Let H(q)=log(q/(q−δ)); then H'(q)=−δ/[q(q−δ)] and the magnitude is strictly decreasing in q for q>δ. Strict convexity of u gives A_q' = μ'−u'(x)>0 and D_q' = μ'−u'(x+ℓ)<0, where μ' is the interval mean of u'. Convexity of u' gives μ' ≤ [u'(x)+u'(x+ℓ)]/2 by integrating its chord, hence |D_q'|≥A_q'. Because D_q<A_q, the positive derivative H'(D_q)D_q' strictly exceeds the absolute value of the negative derivative H'(A_q)A_q'. Consequently the logarithm of the right-hand side is strictly increasing. There is at most one admissible x; existence follows from the data-generating model. The admissible domain is an interval since s=M+μ(x) increases. Thus a, b=a+ℓ and s are unique. □

The derivative-convex assumption is sufficient, not claimed necessary. Increasing quadratic profiles and increasing strictly convex profiles with nondecreasing curvature are examples. No claim is made for resonant crossings, arbitrary field smoothness, approximate spectra, or real instruments.

## Structural counterexample: affine profiles

If u(z)=c+d z with d≠0, let B be supported strictly inside [0,L]. For a small nonzero h that stays inside and preserves nonresonance, set B_h(z)=B(z−h) and s_h=s+d h. Then for every constant offset jδ, or any other additive offset, q_{j,h}(z+h)=q_j(z). Under the substitution z→z+h the phase changes only by an additive constant (which can differ by setting), and the amplitude is multiplied by a unit phase for real k. Thus **all intensities are exactly identical for distinct masses**, even with any number of offsets and unchanged Lᵖ norms of the field. Relative calibration and known total field strength do not remove this translation symmetry.

For just one known nonresonant profile with neither B nor its support interval fixed, there is also a broader phase-coordinate ambiguity. Take s' close to s and pull the old amplitude density F back under φ_{s'} (up to an arbitrary phase-coordinate shift so its support fits inside the new φ image). Define B'(z)=q_{s'}(z) F(φ_{s'}(z)−constant). It has the same spectral intensity and retains the matched finite-order endpoint class. Thus the second environment matters for this formulation. Known fixed support endpoints can remove this particular single-spectrum ambiguity, since width already gives s.

## No uniform finite-band stability over the unrestricted field class

For any two distinct admissible masses, choose the same field in both worlds supported in an interval of length η around an interior point. The phase variation on that interval is O(η), uniformly on a bounded k-band by a uniform bound on q, even when its absolute phase differs. Choose positive profiles of fixed small integral A (finite equal endpoint orders), for which the amplitude is A times a unit phase plus O(η). The two intensity pairs approach the same constant A² uniformly as η→0, while the masses stay separated. This rules out uniformly stable mass recovery in a fixed finite band over the unrestricted class. This specific construction allows field peaks to grow, as the stated model imposes no uniform pointwise amplitude bound. It does not rule out stability on narrower field classes with a minimum illuminated interval, bounded field, signal floor, and calibrated spectral errors.

## Exact check

Take u(z)=1+z+z² on [0,1], a=1/4, b=3/4, s=5, δ=1. Then ℓ=1/2, μ=85/48, and q_0(a)=59/16, q_0(b)=43/16. The two edges are W_0=155/96 and W_1=107/96. For r=0 the observed edge-coefficient ratio is 59/27. The audit checks these rational identities, exact affine phase translation, and strict monotonicity on a rational mesh as a diagnostic (not as proof).

## Prior-art check and boundary

See SEARCH.md for searches and exact overlap with known work. The forward formula, Fourier-modulus autocorrelation, and ordinary phase ambiguity are known. The claimed mathematical derivation here is the scalar monotonicity criterion for identifying mass with an unknown shared field, together with the affine obstruction under the same paired-profile design. No claim of historical first proof is made.
