# The central-only lattice bandwidth cost is sharp for arbitrary bounded diffuse background

Consider the restricted central-only spatial family b delta_0+f(z) dz supported on [-a,a], with unknown positive guarded atom b and nonnegative reflection-symmetric density f bounded above but otherwise free. Suppose the only data are the exact Fourier values at k omega for |k|<=m, where 0<omega a<pi. Then the diffuse mass and b have an unavoidable error order at least 1/(m+1); the peak-filter upper attains that order. This does not claim a matching bound for the full receiver, for a structured autocorrelation density, or for nonlattice observations.

On the positive half of the aperture put
    v(z)=(2 cos(omega z)−1−c)/(1−c), c=cos(omega a).
Then v runs from +1 to -1. Let w(v)=sqrt((1+v)/(1−v)). The polynomials
    V_j(cos theta)=cos((j+1/2)theta)/cos(theta/2)
have degree j by their three-term cosine recurrence, and V_j(1)=1. Under w(v)dv and v=cos theta they are orthogonal with squared norm pi, since w(v)|dv|=2 cos²(theta/2)dtheta. Hence the reproducing polynomial
    K_m(v)=pi^(-1) Σ_{j=0}^m V_j(v)
satisfies integral K_m(v) p(v) w(v) dv = p(1) for every polynomial through degree m.

Define an even signed density q_m(z)=K_m(v(|z|)) w(v(|z|)) |v'(|z|)|/2 on [-a,a]. Its integral is one and its Fourier values on the entire observed lattice menu equal those of delta_0: the sine terms vanish by evenness and cos(k omega z) is a polynomial of degree |k| in v(z). Moreover ||q_m||_infinity<=C(m+1). The bound follows termwise since |V_j(cos theta)|≤1/cos(theta/2) and w(v)|v'|/cos(theta/2)=sqrt(2)|v'|/sqrt(1−v) stays bounded on this aperture (near zero both numerator and denominator vanish linearly). Endpoint values, when needed, are limits and do not affect the integral.

Start at interior constant positive f_0 and b_0 on their guards and change (b,f) to (b_0+delta,f_0−delta q_m) with delta=c_0/(m+1), choosing c_0 small enough to retain positive bounded density and positive atom. Every observed lattice value is exactly identical, so even adaptive choices within that same menu cannot distinguish those two experiments. The atom and diffuse mass each change by delta in opposite directions. The peak-filter upper on the central spatial family is direct, since P_m(0)=1, its integral has order m^-1 and the diffuse density is bounded. The construction permits signed differences of nonnegative densities; it does not assert that the two densities are themselves aperture autocorrelations.
