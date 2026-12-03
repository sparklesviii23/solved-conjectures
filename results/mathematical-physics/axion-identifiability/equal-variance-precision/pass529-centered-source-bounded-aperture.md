# Bounded apertures: moving the Bezout source to the center gives an m^-2 dense alias

For the weaker bounded-aperture class (no positive Holder order required), the same central-only problem has a genuinely positive exact alias of size c(m+1)^(-2) on every dense lattice through order m. The outer support is fixed, the baseline and both perturbed apertures are bounded and nonnegative, and the diffuse/background coefficients remain in compact positive guards. For this class the high-shell upper is O(m^-1) by Parseval. This is not a matched result and does not apply under a positive smoothness guard.

Let 0<ell<pi/2 so [-ell,ell] lies in the permitted aperture after translation. Put tau=exp(-lambda ell) and start from h_box(x)=exp(-lambda x) 1_[0,ell](x). Define h to be a fixed positive multiple of
    [h_box(x)+tau h_box(x+ell)]/(1-tau²).
The baseline has a positive interior lower bound on both sides of zero (one-sided values suffice). Its transform, up to scale C, is
    h_hat(k)= C (1-tau z^(-1))(1+tau z) / [(1-tau²)(lambda+ik)], z=exp(ik ell).
The real part of (lambda+ik)h_hat(k)/C is exactly one because the numerator is 1-tau²+tau(z-z^(-1)). Thus the compensating distribution D=C^(-1)(lambda-derivative)delta_0 is now centered strictly inside the aperture, not at the endpoints.

Let Q_m be the even finite Fourier reproducer of delta_0 from the tapered Chebyshev construction of Pass521 on the smaller interval [-ell/2,ell/2]. Choose a fixed taper of order at least three. That proof gives ||Q_m||∞=O(m+1), ||Q'_m||∞=O((m+1)^2), and zero values at the smaller interval's endpoints. Therefore q_m=C^(-1)(lambda Q_m-Q'_m) is bounded by O((m+1)^2), is supported where h has a fixed positive lower bound, and matches D's Fourier values on |k|<=m by integration by parts. Put rho_±=h±c(m+1)^(-2) q_m with sufficiently small c, guaranteeing both are bounded, nonnegative, and have positive mass. Normalize them and set the diffuse scale to the square of their respective masses as in Pass528. Their squared Fourier magnitudes differ by a fixed constant 4c(m+1)^(-2) at every measured k, canceled by an opposing shift of the free baseline. This realizes the declared bandwidth ambiguity.

The jump of h at zero and the fixed outer edges is allowed in this bounded class. A smooth aperture cannot be inferred by smoothing h after the fact because that would change the exact polynomial identity. The geometric question whether an interior-source construction can be made with arbitrary finite smoothness remains open.
