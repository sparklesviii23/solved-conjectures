# Optimal fixed-window calibration of axion conversion profiles

## Model and result

Let J be a bounded one-dimensional aperture. For a longitudinal complex profile B, the calibrated science intensity at detuning x and quadratic phase control y is

```math
I_B(x,y)=\left|\int_J B(z)e^{i(xz+yz^2)}\,dz\right|^2.
```

Compare two profiles B and R by their distance in L² modulo a constant phase. Assume that their zero extensions are uniformly bounded in W^{1,∞}, with a known positive lower bound m on each L² norm. The control window contains an open rectangle of fixed positive side lengths. The positive-taper subclass on [-1,1] used below is normalized by its integral; assume the uniform envelope contains those tapers.

**Deterministic theorem.** In the small-discrepancy regime, if the supremum intensity error on this fixed rectangle is ε, the phase-invariant profile distance is at most C log log(1/ε) / log(1/ε). This order cannot be improved uniformly on the positive-taper subclass.

**Statistical theorem.** Suppose runs use independent Poisson readouts at commanded controls, with known bounded backgrounds and calibrated gains bounded above and away from zero. At fixed confidence, there is an honest upper confidence bound on profile distance that, under exact profile agreement, is of order log log T / log T. No uniformly honest bound can shrink faster under that null, even when controls and exposure allocations are chosen predictably using preceding readouts. Constants may depend on the window, taper envelopes, calibration and confidence level. This is a null-certification result, not a claim about typical error or a particular detector.

## 1. The lag map and a fixed off-diagonal cutoff

Write D=I_B−I_R and K(z,z')=B(z)conj(B(z'))−R(z)conj(R(z')). Then D is the Fourier transform (positive-exponential convention) of the lag pushforward of K by

```math
d=z-z',\qquad w=z^2-z'^2.
```

For d≠0 the map is one-to-one, with z=(w/d+d)/2 and z'=(w/d−d)/2, and Jacobian of absolute value 2|d|. The diagonal is Lebesgue-null. Exact zero intensity difference on an open rectangle therefore implies exact equality up to phase: continue analytically, use Fourier uniqueness, and invert the lag map to obtain equality of the two rank-one kernels.

For stability, align the phase of R so its inner product with B is real nonnegative. Put δ=||B−R||₂. If a=||B||₂, b=||R||₂ and c is their normalized inner product, the two squared norms are δ²=(a−b)²+2ab(1−c) and ||K||²=(a²−b²)²+2a²b²(1−c²). Thus δ≤||K||/m. Here and below the kernel norm is Hilbert–Schmidt.

If |B|,|R|≤M, the factorization of K as the sum of two products, each containing B−R in one coordinate, gives

```math
\iint_{|z-z'|\le s}|K(z,z')|^2\,dz\,dz'\le 8sM^2\delta^2.
```

Choose a **fixed** h>0 sufficiently small that the portion |d|≤2h accounts for at most half of ||K||². Let φ(d) be smooth, zero on |d|≤h and one on |d|≥2h. Define V(d,w)=φ(d)sgn(d)K(z,z')/2 in lag coordinates, extended by zero. Then

```math
\|V\|_2^2=\tfrac12\iint\phi(z-z')^2|z-z'|\,|K(z,z')|^2\,dz\,dz'\ge (h/2)\|K\|^2.
```

The fixed cutoff excludes the singular inverse coordinate map, so V is compactly supported and has uniformly bounded H¹ norm under the stated zero-extension assumption. Consequently its Fourier L² tail outside a square of radius L is O(1/L).

The Fourier transform of V is obtained from D by an x-convolution whose multiplier is dφ(d) times a compact smooth function equal to one on all physical lags. Its kernel is Schwartz. If |D|≤η on the square of radius 2L, the convolved response on the square of radius L is O(η+L⁻³), using global boundedness of D for the exterior kernel tail. Its interior L² norm is O(Lη+L⁻²). Combining with the H¹ tail gives

```math
\delta\le C(L\eta+L^{-1}).
```

## 2. Fixed-window upper bound by radial interpolation

After a common fixed modulation of both profiles, take the window to contain a square centered at zero. Restrict D to any unit radial direction v as f(t)=D(tv). The compact lag support gives ||f^(j)||∞≤C A^j on the real axis, uniformly in v. Interpolate at N+1 equally spaced nodes of a fixed interval [-r,r] inside the known window.

On |t|≤C₀L, the interpolation noise-amplification factor is at most (C₁L)^N: each Lagrange numerator has size at most (C₀L+r)^N and the sum of the denominator reciprocals for step g=2r/N is (2/g)^N/N!. The interpolation remainder is at most C[A(C₀L+r)]^(N+1)/(N+1)! by the real derivative remainder formula. With N a sufficiently large fixed multiple of L, this is O(exp(−cL)). The expanded square therefore has sup discrepancy at most ε exp(C₂ L log L)+C exp(−cL).

Take L a sufficiently small multiple of log(1/ε)/log log(1/ε). The expanded-window contribution Lη is exponentially small in L, and the preceding bound gives the stated deterministic rate.

## 3. Fixed-window lower bound

On [-1,1], let A be proportional to (1−z²)^(3/2), normalized to integral one and zero extended, and let

```math
B_N=A(1+\theta T_N/N),\qquad T_N(\cos t)=\cos Nt,\quad 0<\theta<1.
```

These are positive on the aperture interior and uniformly W^{1,∞}; the factor A compensates for the endpoint derivative bound |T_N'|≤N/sqrt(1−z²). The perturbation annihilates every polynomial of degree <N−4 because A is proportional to (1−z²)^2 times the Chebyshev weight (1−z²)^(-1/2), and Chebyshev orthogonality follows from z=cos t. In particular, both profiles have integral one. Their phase-invariant separation is bounded below by c/N: zero phase is optimal for these real positive profiles, and the squared norm of A T_N is uniformly bounded below by integrating sin^7(t)cos²(Nt) over [π/3,2π/3].

On a fixed control window the Taylor series of exp(i(xz+yz²)) through degree k in its phase has z-degree ≤2k. Take 2k<N−4 and k proportional to N. All polynomial terms integrate to zero against B_N−A. The factorial remainder on that window yields an intensity separation bounded above by C N⁻¹ exp(−cN log N). Choosing N proportional to log(1/ε)/log log(1/ε) establishes the deterministic lower bound.

## 4. Poisson certification and the adaptive lower bound

For the upper bound use a regular grid of mesh T^(-1/8) in the fixed control window (O(T^(1/4)) settings), and give both profiles equal exposure at each setting. Bounded rates, a positive calibration-gain floor and the Poisson concentration inequality give a uniform intensity-estimation error smaller than O(T^(-1/8)) at fixed confidence (indeed its stochastic part is O(T^(-3/8)sqrt(log T))). The same O(T^(-1/8)) error covers off-grid interpolation using uniform control-derivative bounds. Apply the deterministic modulus to the resulting honest upper bound on sup difference. Under the null that sup bound is O(T^(-1/8)) with the stated confidence.

For the lower bound compare the null (A,A) against (B_N,A). Couple both predictable experiments at the same controls for as long as their observed histories agree. At any such time, share their minimum-rate Poisson events. The remaining events that can first separate the histories have intensity bounded by a constant times N⁻¹ exp(−cN log N), even for fully adaptive setting and time allocation and with the unchanged reference stream. The experiment total variation is therefore at most C T N⁻¹ exp(−cN log N). With N a sufficiently large fixed multiple of log T/log log T this tends to zero, though the true profile separation is at least c log log T/log T. An honest confidence bound that usually advertised a smaller value under the null would violate its coverage at this alternative by total variation (for any fixed confidence exceeding 1/2). This proves optimality in order.
