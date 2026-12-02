# Near-shot-noise recovery from a guaranteed zero with no regularity margin

In the ideal model r(k)=B+G φ(k)^2 for even apertures in [-1,1], over a fixed calibrated band [0,K], assume only that some amplitude zero lies in the band, a gain guard 0<g_-≤G≤g_+, and uniformly bounded count rates. No zero order, location, derivative margin, curvature or separation is required. There is a nonadaptive design and estimator with worst-case gain and inverse-gain RMS O_K(sqrt(log N/N)), without a moment monitor. This is a uniform upper bound, not a proof of the unpenalized shot-noise rate.

Use the m+1 Chebyshev–Lobatto nodes x_i=K²(1−cos(π i/m))/2 in x=k², with equal exposures of order N/(m+1). Take m=ceil(log N/(2 log log N)); separately use a fixed exposure fraction to read r(0). For arbitrary z∈[-1,1], the degree-m cardinal weights at nodes z_i=cos(π i/m) satisfy Σ_i L_i(z)^2≤2. To see it let w_i=1/2 at endpoints and 1 otherwise. The discrete Chebyshev orthogonality has norms h_0=h_m=m and h_j=m/2 for 1≤j<m, from the finite cosine sums. Thus
  L_i(z)=w_i Σ_(j=0)^m T_j(z_i) T_j(z)/h_j,
  Σ_i L_i(z)^2/w_i=Σ_j T_j(z)^2/h_j≤2.
After rescaling, the same bound holds on [0,K²].

The noise polynomial P obtained by interpolating centered Poisson rate estimates thus has, at a fixed point, Bernstein variance proxy O(m/N) and maximal jump scale O(m/N): each |L_i|≤sqrt(2), exposures are equal and count rates bounded. On a deterministic mesh with O(m²) points on [-1,1] and spacing at most 1/(4m²), Markov's polynomial inequality ||P'||∞≤m²||P||∞ implies ||P||∞≤2 max_mesh |P|. A union bound over the mesh and integration of the Bernstein tail give E||P||∞²=O(m log(m+1)/N + [m log(m+1)/N]^2). This controls the random maximization bias; a pointwise error bound by itself would not suffice.

The degree-m Taylor polynomial of r as a function of x has uniform remainder at most g_+(2K)^(2m+2)/(2m+2)!, as in the [growing-menu proof](pass475-chebyshev-growing-menu.md). The interpolant amplifies this deterministic residual by at most sqrt(2(m+1)) from the cardinal bound, so the deterministic interpolation error is negligible. Hence the interpolated rate curve has uniform RMS O_K(sqrt(log N/N)), since m log(m+1)=O(log N). The true minimum is B by guaranteed zero and nonnegativity. The minimum of the fitted polynomial differs from B by no more than its supremum error. Subtract that minimum from the separate r(0) reading, clip to the gain guard, and invert. No inference about a measured detector is made.

