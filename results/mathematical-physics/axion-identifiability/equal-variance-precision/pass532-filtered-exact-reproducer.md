# A uniformly integrable compact exact Fourier reproducer

Fix a proper symmetric inner aperture [−a,a] with 0<omega a<pi. For every fixed finite derivative order J there are even real signed densities K_m supported there with
    Fourier(K_m)(k omega)=1 for |k|<=m,
    ||K_m||_1<=C,   ||K_m^(j)||_infty<=C_j (m+1)^(j+1) for 0<=j<=J.
They extend by zero in C^J if the taper is fixed sufficiently high. This is stronger than the unaveraged exact reproducer for purposes of smoothing a jump without losing a logarithm. No positivity is asserted for K_m.

Use the tapered Chebyshev reproducer q_n from Pass521 with a fixed taper exponent P sufficient for order J, and kernel degree n+P. Every q_n reproduces delta_0 exactly through order n and has the displayed derivative bounds with n in place of m. Average q_n over n=m,...,2m−1 (use a fixed small case at m=1). In the coordinate theta(z)=2arcsin(sin(omega z/2)/sin(omega a/2)), its explicit expression is a uniformly bounded smooth-prefactor-in-the-interior times
    [m^(-1) sum_{n=m}^{2m−1} sin((n+1)theta)]/[2 sin(theta/2)].
The endpoint taper is included in the prefactor, which stays uniformly bounded throughout. A finite geometric sum bounds the numerator by min(1,C/[m|sin(theta/2)|]); combining this with the termwise low-angle bound O(m) gives absolute kernel value ≤C min(m,1/[m theta²]) on −pi<=theta<=pi (taking the center limit). The mapping |theta(z)|>=c|z| near zero, and |theta| is bounded below away from zero outside a fixed inner interval. The bound integrates to O(1). The individual derivative estimates persist under averaging; fractional Holder estimates follow from combining consecutive derivative orders. This proves the claimed exact localized smoothing kernel.
